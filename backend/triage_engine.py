import os
import json
import re
import requests
from typing import Dict, Any

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    "gemini-2.5-flash:generateContent"
)

RESPONSE_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "risco_nivel": {
            "type": "STRING",
            "enum": ["VERMELHO", "LARANJA", "AMARELO", "VERDE"],
            "description": "Classificação de risco clínico segundo protocolos de regulação do SUS."
        },
        "score_gravidade": {
            "type": "INTEGER",
            "description": "Pontuação numérica de gravidade clínica de 0 a 100."
        },
        "cid_sugerido": {
            "type": "STRING",
            "description": "Código CID-10 mais provável e descrição curta."
        },
        "red_flags": {
            "type": "ARRAY",
            "items": {"type": "STRING"},
            "description": "Lista de sinais de alarme clínico extraídos do texto."
        },
        "justificativa_clinica": {
            "type": "STRING",
            "description": "Parecer técnico objetivo de até 2 frases explicando a prioridade."
        }
    },
    "required": ["risco_nivel", "score_gravidade", "cid_sugerido", "red_flags", "justificativa_clinica"]
}


def _fallback_deterministic_triage(texto: str, idade: int, especialidade: str) -> Dict[str, Any]:
    """
    Motor determinístico baseado em dicionário de sinais de alarme (Red Flags)
    dos Protocolos de Regulação do Ministério da Saúde. Garante resiliência 24/7
    caso a API externa oscile ou atinja limite de cota.
    """
    t = texto.lower()
    score = 25
    red_flags = []

    critical_rules = [
        (r"dor precordial|dor tor[áa]cica|angina|infarto|dispneia parox", "Dor torácica / Sinais coronarianos", 45),
        (r"perda ponderal|emagrecimento|neoplasia|n[óo]dulo|massa|sangramento|melena|hemat[êe]mese", "Sinais de alarme oncológico / sangramento", 40),
        (r"disfagia|hemiparesia|disartria|ait|avc|s[íi]ncope|convuls", "Déficit neurológico ou obstrução progressiva", 42),
        (r"anemia|hb\s*[5-9][,\.]|insufici[êe]ncia card[íi]aca|ic descompensada", "Descompensação sistêmica / Anemia relevante", 25),
        (r"hba1c\s*(9|1[0-9])|descompensad|úlcer|necrose|isquemia|albumin[úu]ria", "Complicação crônica / Lesão de órgão-alvo", 22),
        (r"dor intensa|limita[çc][ãa]o funcional|parestesia|irradia[çc][ãa]o", "Sintoma limitante ou neuropático", 15),
    ]

    for pattern, label, weight in critical_rules:
        if re.search(pattern, t):
            score += weight
            red_flags.append(label)

    if idade >= 65:
        score += 10
        red_flags.append("Paciente idoso (>= 65 anos)")

    score = min(max(score, 15), 98)

    if score >= 85:
        nivel = "VERMELHO"
    elif score >= 70:
        nivel = "LARANJA"
    elif score >= 45:
        nivel = "AMARELO"
    else:
        nivel = "VERDE"

    justificativa = (
        f"Triagem automatizada identificou {len(red_flags)} indicador(es) de alerta para "
        f"{especialidade}. Recomenda-se {'regulação prioritária imediata' if score >= 70 else 'avaliação conforme estratificação de risco'}."
    )

    return {
        "risco_nivel": nivel,
        "score_gravidade": score,
        "cid_sugerido": "R69 - Avaliação diagnóstica especializada",
        "red_flags": red_flags if red_flags else ["Sem bandeiras vermelhas agudas identificadas"],
        "justificativa_clinica": justificativa,
        "motor_utilizado": "Motor Determinístico Clínico (Fallback Resiliente)"
    }


def analyze_referral(texto: str, idade: int, sexo: str, especialidade: str) -> Dict[str, Any]:
    if not GEMINI_API_KEY:
        return _fallback_deterministic_triage(texto, idade, especialidade)

    prompt = (
        "Você é um médico regulador sênior do Sistema Único de Saúde (SUS) do Brasil, "
        "especialista nos Protocolos de Encaminhamento da Atenção Básica para a Atenção Especializada "
        "(Ministério da Saúde / TelessaúdeRS). Analise o encaminhamento clínico abaixo e classifique "
        "o risco de agravamento na fila de espera.\n\n"
        f"Paciente: {idade} anos, sexo {sexo}\n"
        f"Especialidade solicitada: {especialidade}\n"
        f"Texto do encaminhamento: {texto}"
    )

    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.1,
            "responseMimeType": "application/json",
            "responseSchema": RESPONSE_SCHEMA
        }
    }

    try:
        response = requests.post(
            f"{GEMINI_URL}?key={GEMINI_API_KEY}",
            json=payload,
            timeout=15
        )
        response.raise_for_status()
        data = response.json()
        raw_text = data["candidates"][0]["content"]["parts"][0]["text"]
        parsed = json.loads(raw_text)
        parsed["score_gravidade"] = min(max(int(parsed["score_gravidade"]), 1), 100)
        parsed["motor_utilizado"] = "Gemini 2.5 Flash (Structured Output)"
        return parsed
    except Exception:
        return _fallback_deterministic_triage(texto, idade, especialidade)