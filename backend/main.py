import sqlite3
import json
import random
from datetime import datetime
from typing import List, Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from seed_data import INITIAL_CASES
from triage_engine import analyze_referral

DB_PATH = "regulasus.db"

app = FastAPI(
    title="TriagemSaudeIA — API de Regulação Clínica Preditiva (SUS)",
    description="Motor de estratificação de risco clínico para filas da Atenção Especializada no SUS.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class NovoEncaminhamento(BaseModel):
    paciente_iniciais: str = Field(..., min_length=2, max_length=20, example="M.S.A.")
    idade: int = Field(..., ge=0, le=120, example=64)
    sexo: str = Field(..., pattern="^(M|F|O)$", example="F")
    municipio: str = Field(default="São Paulo - SP", max_length=60)
    especialidade: str = Field(..., min_length=3, max_length=60, example="Cardiologia")
    encaminhamento_texto: str = Field(..., min_length=15, max_length=2000)


class AuditoriaMedica(BaseModel):
    risco_nivel: str = Field(..., pattern="^(VERMELHO|LARANJA|AMARELO|VERDE)$")
    parecer_medico: str = Field(..., min_length=3, max_length=500)


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(force_reset: bool = False):
    conn = get_conn()
    cur = conn.cursor()
    if force_reset:
        cur.execute("DROP TABLE IF EXISTS encaminhamentos")

    cur.execute("""
        CREATE TABLE IF NOT EXISTS encaminhamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            protocolo TEXT UNIQUE NOT NULL,
            paciente_iniciais TEXT NOT NULL,
            idade INTEGER NOT NULL,
            sexo TEXT NOT NULL,
            municipio TEXT NOT NULL,
            especialidade TEXT NOT NULL,
            data_solicitacao TEXT NOT NULL,
            dias_espera INTEGER NOT NULL,
            encaminhamento_texto TEXT NOT NULL,
            risco_nivel TEXT NOT NULL,
            score_gravidade INTEGER NOT NULL,
            cid_sugerido TEXT NOT NULL,
            red_flags TEXT NOT NULL,
            justificativa_clinica TEXT NOT NULL,
            motor_utilizado TEXT NOT NULL,
            validado_medico INTEGER DEFAULT 0,
            parecer_medico TEXT
        )
    """)

    cur.execute("SELECT COUNT(*) as total FROM encaminhamentos")
    if cur.fetchone()["total"] == 0:
        for item in INITIAL_CASES:
            cur.execute("""
                INSERT INTO encaminhamentos (
                    protocolo, paciente_iniciais, idade, sexo, municipio, especialidade,
                    data_solicitacao, dias_espera, encaminhamento_texto, risco_nivel,
                    score_gravidade, cid_sugerido, red_flags, justificativa_clinica, motor_utilizado
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                item["protocolo"], item["paciente_iniciais"], item["idade"], item["sexo"],
                item["municipio"], item["especialidade"], item["data_solicitacao"],
                item["dias_espera"], item["encaminhamento_texto"], item["risco_nivel"],
                item["score_gravidade"], item["cid_sugerido"], json.dumps(item["red_flags"], ensure_ascii=False),
                item["justificativa_clinica"], item["motor_utilizado"]
            ))
    conn.commit()
    conn.close()


init_db()


def _serialize_row(row: sqlite3.Row) -> dict:
    d = dict(row)
    d["red_flags"] = json.loads(d["red_flags"])
    d["validado_medico"] = bool(d["validado_medico"])
    return d


@app.get("/health")
def health_check():
    return {"status": "online", "service": "TriagemSaudeIA API", "timestamp": datetime.utcnow().isoformat()}


@app.get("/api/fila")
def listar_fila(modo: str = "priorizada"):
    conn = get_conn()
    cur = conn.cursor()
    if modo == "cronologica":
        cur.execute("SELECT * FROM encaminhamentos ORDER BY dias_espera DESC, id ASC")
    else:
        cur.execute("SELECT * FROM encaminhamentos ORDER BY score_gravidade DESC, dias_espera DESC")
    rows = [_serialize_row(r) for r in cur.fetchall()]
    conn.close()

    total = len(rows)
    criticos = sum(1 for r in rows if r["risco_nivel"] in ("VERMELHO", "LARANJA"))
    media_espera_criticos = (
        round(sum(r["dias_espera"] for r in rows if r["risco_nivel"] in ("VERMELHO", "LARANJA")) / criticos, 1)
        if criticos else 0
    )

    return {
        "modo": modo,
        "metricas": {
            "total_pacientes": total,
            "casos_criticos": criticos,
            "media_espera_criticos_dias": media_espera_criticos,
            "economia_estimada_internacoes": f"R$ {criticos * 4850:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        },
        "pacientes": rows
    }


@app.post("/api/encaminhamentos")
def criar_encaminhamento(payload: NovoEncaminhamento):
    triagem = analyze_referral(
        texto=payload.encaminhamento_texto,
        idade=payload.idade,
        sexo=payload.sexo,
        especialidade=payload.especialidade
    )

    protocolo = f"SUS-2026-{random.randint(1000, 9999)}"
    hoje = datetime.now().strftime("%Y-%m-%d")

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO encaminhamentos (
            protocolo, paciente_iniciais, idade, sexo, municipio, especialidade,
            data_solicitacao, dias_espera, encaminhamento_texto, risco_nivel,
            score_gravidade, cid_sugerido, red_flags, justificativa_clinica, motor_utilizado
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        protocolo,
        payload.paciente_iniciais.upper(),
        payload.idade,
        payload.sexo,
        payload.municipio,
        payload.especialidade,
        hoje,
        0,
        payload.encaminhamento_texto,
        triagem["risco_nivel"],
        triagem["score_gravidade"],
        triagem["cid_sugerido"],
        json.dumps(triagem["red_flags"], ensure_ascii=False),
        triagem["justificativa_clinica"],
        triagem["motor_utilizado"]
    ))
    new_id = cur.lastrowid
    conn.commit()
    cur.execute("SELECT * FROM encaminhamentos WHERE id = ?", (new_id,))
    created = _serialize_row(cur.fetchone())
    conn.close()

    return {"message": "Encaminhamento triado com sucesso", "paciente": created}


@app.patch("/api/encaminhamentos/{item_id}/auditoria")
def auditar_encaminhamento(item_id: int, auditoria: AuditoriaMedica):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id FROM encaminhamentos WHERE id = ?", (item_id,))
    if not cur.fetchone():
        conn.close()
        raise HTTPException(status_code=404, detail="Encaminhamento não encontrado")

    score_map = {"VERMELHO": 95, "LARANJA": 80, "AMARELO": 55, "VERDE": 25}
    cur.execute("""
        UPDATE encaminhamentos
        SET risco_nivel = ?, score_gravidade = ?, validado_medico = 1, parecer_medico = ?
        WHERE id = ?
    """, (auditoria.risco_nivel, score_map[auditoria.risco_nivel], auditoria.parecer_medico, item_id))
    conn.commit()
    cur.execute("SELECT * FROM encaminhamentos WHERE id = ?", (item_id,))
    updated = _serialize_row(cur.fetchone())
    conn.close()

    return {"message": "Auditoria médica registrada", "paciente": updated}


@app.post("/api/reset")
def resetar_demonstracao():
    init_db(force_reset=True)
    return {"message": "Base de demonstração restaurada com sucesso"}