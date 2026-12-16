INITIAL_CASES = [
    {
        "protocolo": "SUS-2026-0841",
        "paciente_iniciais": "M.C.S.",
        "idade": 68,
        "sexo": "F",
        "municipio": "São Paulo - SP",
        "especialidade": "Cardiologia",
        "data_solicitacao": "2026-11-18",
        "dias_espera": 28,
        "encaminhamento_texto": (
            "Paciente hipertensa e diabética há 15 anos. Refere dor precordial em aperto aos médios "
            "esforços há 2 semanas, com irradiação para membro superior esquerdo e dispneia paroxística "
            "noturna. ECG da UBS com alteração inespecífica de repolarização ventricular."
        ),
        "risco_nivel": "VERMELHO",
        "score_gravidade": 94,
        "cid_sugerido": "I20.0 - Angina instável",
        "red_flags": ["Dor precordial com irradiação", "Dispneia paroxística noturna", "Alteração em ECG"],
        "justificativa_clinica": (
            "Sinais clássicos de síndrome coronariana aguda / angina instável em paciente com alto risco "
            "cardiovascular. Risco elevado de infarto agudo do miocárdio se mantida em fila cronológica."
        ),
        "motor_utilizado": "Gemini 2.5 Flash (Protocolo Regulação)"
    },
    {
        "protocolo": "SUS-2026-0712",
        "paciente_iniciais": "J.R.O.",
        "idade": 34,
        "sexo": "M",
        "municipio": "Guarulhos - SP",
        "especialidade": "Ortopedia",
        "data_solicitacao": "2026-09-02",
        "dias_espera": 105,
        "encaminhamento_texto": (
            "Dor lombar mecânica intermitente há 6 meses após esforço físico no trabalho. Sem irradiação "
            "para membros inferiores, sem perda de força motora, sem alterações esfincterianas. "
            "Boa resposta a analgésicos comuns e alongamento."
        ),
        "risco_nivel": "VERDE",
        "score_gravidade": 22,
        "cid_sugerido": "M54.5 - Dor lombar baixa",
        "red_flags": [],
        "justificativa_clinica": (
            "Lombalgia mecânica crônica sem sinais de alarme neurológico (bandeiras vermelhas ausentes). "
            "Pode aguardar agendamento eletivo regular com manejo conservador na Atenção Primária."
        ),
        "motor_utilizado": "Gemini 2.5 Flash (Protocolo Regulação)"
    },
    {
        "protocolo": "SUS-2026-0899",
        "paciente_iniciais": "A.L.F.",
        "idade": 59,
        "sexo": "M",
        "municipio": "Osasco - SP",
        "especialidade": "Oncologia / Cirurgia Geral",
        "data_solicitacao": "2026-12-05",
        "dias_espera": 11,
        "encaminhamento_texto": (
            "Tabagista 40 maços-ano. Disfagia progressiva para sólidos há 45 dias evoluindo para pastosos, "
            "associada a perda ponderal involuntária de 9 kg no período e anemia ferropriva (Hb 9,2 g/dL). "
            "Solicito endoscopia digestiva alta e avaliação oncológica prioritária."
        ),
        "risco_nivel": "VERMELHO",
        "score_gravidade": 91,
        "cid_sugerido": "C15.9 - Neoplasia maligna do esôfago (suspeita)",
        "red_flags": ["Disfagia progressiva", "Perda ponderal > 10%", "Anemia ferropriva em adulto"],
        "justificativa_clinica": (
            "Tríade clássica de alarme para neoplasia do trato digestivo superior. Sujeito à Lei dos 30/60 dias "
            "do SUS para diagnóstico e início de tratamento oncológico."
        ),
        "motor_utilizado": "Gemini 2.5 Flash (Protocolo Regulação)"
    },
    {
        "protocolo": "SUS-2026-0650",
        "paciente_iniciais": "R.M.P.",
        "idade": 47,
        "sexo": "F",
        "municipio": "Santo André - SP",
        "especialidade": "Endocrinologia",
        "data_solicitacao": "2026-08-14",
        "dias_espera": 124,
        "encaminhamento_texto": (
            "Hipotireoidismo primário em uso de Levotiroxina 75 mcg/dia. Assintomática no momento. "
            "TSH recente em 5,8 mUI/L e T4 livre normal. Encaminho para ajuste fino de dose e "
            "seguimento anual especializado."
        ),
        "risco_nivel": "VERDE",
        "score_gravidade": 28,
        "cid_sugerido": "E03.9 - Hipotireoidismo não especificado",
        "red_flags": [],
        "justificativa_clinica": (
            "Quadro compensado clinicamente com discreta elevação de TSH subclínico. Sem risco agudo; "
            "elegível para matriciamento ou consulta eletiva sem prioridade."
        ),
        "motor_utilizado": "Gemini 2.5 Flash (Protocolo Regulação)"
    },
    {
        "protocolo": "SUS-2026-0875",
        "paciente_iniciais": "D.S.N.",
        "idade": 72,
        "sexo": "M",
        "municipio": "São Bernardo - SP",
        "especialidade": "Neurologia",
        "data_solicitacao": "2026-11-29",
        "dias_espera": 17,
        "encaminhamento_texto": (
            "Apresentou episódio súbito de hemiparesia direita e disartria há 5 dias com duração de "
            "40 minutos e recuperação espontânea (AIT). Histórico de fibrilação atrial sem anticoagulação "
            "plena. Necessita investigação vascular urgente."
        ),
        "risco_nivel": "LARANJA",
        "score_gravidade": 84,
        "cid_sugerido": "G45.9 - Ataque isquêmico transitório (AIT)",
        "red_flags": ["Déficit neurológico focal transitório", "Fibrilação atrial não anticoagulada", "Idade > 60 anos"],
        "justificativa_clinica": (
            "Escore ABCD2 elevado após Ataque Isquêmico Transitório recente. Altíssimo risco de AVC isquêmico "
            "maior nos próximos 7 a 30 dias; exige avaliação especializada imediata."
        ),
        "motor_utilizado": "Gemini 2.5 Flash (Protocolo Regulação)"
    },
    {
        "protocolo": "SUS-2026-0788",
        "paciente_iniciais": "C.A.B.",
        "idade": 52,
        "sexo": "F",
        "municipio": "São Paulo - SP",
        "especialidade": "Endocrinologia",
        "data_solicitacao": "2026-10-10",
        "dias_espera": 67,
        "encaminhamento_texto": (
            "Diabetes Mellitus tipo 2 descompensado (HbA1c 10,4%) mesmo em uso de Metformina e Gliclazida "
            "em dose máxima. Apresenta parestesia em pés e microalbuminúria positiva recente. "
            "Encaminho para insulinização e prevenção de nefropatia."
        ),
        "risco_nivel": "AMARELO",
        "score_gravidade": 65,
        "cid_sugerido": "E11.2 - Diabetes mellitus tipo 2 com complicações renais",
        "red_flags": ["HbA1c > 10%", "Nefropatia diabética incipiente", "Neuropatia periférica"],
        "justificativa_clinica": (
            "Descontrole glicêmico importante com lesão de órgão-alvo em progressão. Prioridade intermediária "
            "para evitar internação por cetoacidose ou evolução para doença renal crônica."
        ),
        "motor_utilizado": "Gemini 2.5 Flash (Protocolo Regulação)"
    }
]