# 🏥 TriagemSaudeIA — Regulação Clínica Preditiva no SUS

> **Solução de Inteligência Artificial Aplicada à Saúde Pública Brasileira**  
> Substituindo a fila por ordem de chegada pela priorização clínica baseada em estratificação de risco.

[![Live Demo](https://img.shields.io/badge/Aplicação_em_Produção-triagemsaudeia.com.br-1351b4?style=for-the-badge)](https://triagemsaudeia.com.br)
[![API Docs](https://img.shields.io/badge/Swagger_API-Render_Cloud-0d9488?style=for-the-badge)](https://triagem-saude-ia.onrender.com/docs)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Gemini AI](https://img.shields.io/badge/Google_Gemini-2.5_Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)

---

## 📌 1. O Problema Real na Saúde Pública (SUS)

Embora o Sistema Único de Saúde (SUS) realize milhões de procedimentos anualmente, a **Atenção Especializada** enfrenta um gargalo estrutural crítico:

* **+1,3 milhão de pacientes** aguardam cirurgias e consultas especializadas eletivas no Brasil (Ministério da Saúde / LAI).
* **2 anos e 4 meses (28 meses)** é o tempo médio nacional de espera entre o encaminhamento na Unidade Básica de Saúde (UBS) e o atendimento especializado.
* **20% a 38% de absenteísmo** em consultas agendadas após longos períodos de espera sem monitoramento ativo (SciELO / COSEMS).
* **3,4x mais caro:** Pacientes graves que aguardam em filas ordenadas apenas cronologicamente evoluem para descompensações agudas, gerando internações de urgência e UTI evitáveis.

**Causa Raiz Técnica:** Nos fluxos tradicionais de regulação (como o SISREG), os encaminhamentos escritos em texto livre pelos médicos da Atenção Primária são frequentemente enfileirados por **data de solicitação (FIFO)**, fazendo com que pacientes com angina instável ou suspeita oncológica fiquem atrás de quadros eletivos estáveis.

---

## 💡 2. A Solução: TriagemSaudeIA

O **TriagemSaudeIA** atua como uma camada inteligente de apoio à decisão clínica (*Clinical Decision Support System*) para as Centrais de Regulação do SUS:

1. **Extração Semântica de Sinais de Alarme (*Red Flags*):** Lê o texto clínico não estruturado do encaminhamento da UBS utilizando **Google Gemini 2.5 Flash** com *Structured Outputs* (JSON Schema estrito).
2. **Estratificação de Risco Clínica (0 a 100):** Classifica cada solicitação segundo os protocolos de regulação do Ministério da Saúde (**Vermelho, Laranja, Amarelo e Verde**), sugerindo o CID-10 provável e gerando justificativa clínica auditável.
3. **Reordenação Dinâmica da Fila:** Prioriza automaticamente casos com risco de agravamento imediato ou sujeitos a prazos legais (ex.: Lei dos 30/60 dias da Oncologia).
4. **Governança *Human-in-the-Loop*:** A IA **não substitui o médico regulador** — fornece triagem explicável e exige validação humana com registro de parecer e trilha de auditoria.

---

## 🏗️ 3. Arquitetura e Decisões de Engenharia

Para atender aos requisitos de hospedagem em ambiente compartilhado (**HostGator**) mantendo processamento assíncrono e IA moderna em **Python**, o sistema foi projetado em arquitetura desacoplada:

```text
┌─────────────────────────────────────────────────────────────────┐
│  CAMADA DE APRESENTAÇÃO & INTERFACE (HostGator - HTTPS)         │
│  Domínio: [https://triagemsaudeia.com.br](https://triagemsaudeia.com.br)                         │
│  • Pitch Executivo, Dados Epidemiológicos (Chart.js)            │
│  • Simulador Interativo da Fila (Antes vs. Depois)              │
│  • Formulário de Encaminhamento & Modal de Auditoria Médica     │
└───────────────────────────────┬─────────────────────────────────┘
                                │ REST API / JSON (CORS)
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│  MICROSSERVIÇO DE REGULAÇÃO (Python 3.11 + FastAPI no Render)   │
│  Endpoint: [https://triagem-saude-ia.onrender.com](https://triagem-saude-ia.onrender.com)                │
│  • Validação de payloads via Pydantic                           │
│  • Motor Primário: Google Gemini 2.5 Flash (JSON Schema)        │
│  • Motor Resiliente: Fallback Determinístico de Red Flags       │
│  • Persistência SQLite + Trilha de Auditoria Clínica            │
└─────────────────────────────────────────────────────────────────┘
# 🏥 TriagemSaudeIA — Regulação Clínica Preditiva no SUS

> **Solução de Inteligência Artificial Aplicada à Saúde Pública Brasileira**  
> Substituindo a fila por ordem de chegada pela priorização clínica baseada em estratificação de risco.

[![Live Demo](https://img.shields.io/badge/Aplicação_em_Produção-triagemsaudeia.com.br-1351b4?style=for-the-badge)](https://triagemsaudeia.com.br)
[![API Docs](https://img.shields.io/badge/Swagger_API-Render_Cloud-0d9488?style=for-the-badge)](https://triagem-saude-ia.onrender.com/docs)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Gemini AI](https://img.shields.io/badge/Google_Gemini-2.5_Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)

---

## 📌 1. O Problema Real na Saúde Pública (SUS)

Embora o Sistema Único de Saúde (SUS) realize milhões de procedimentos anualmente, a **Atenção Especializada** enfrenta um gargalo estrutural crítico:

* **+1,3 milhão de pacientes** aguardam cirurgias e consultas especializadas eletivas no Brasil (Ministério da Saúde / LAI).
* **2 anos e 4 meses (28 meses)** é o tempo médio nacional de espera entre o encaminhamento na Unidade Básica de Saúde (UBS) e o atendimento especializado.
* **20% a 38% de absenteísmo** em consultas agendadas após longos períodos de espera sem monitoramento ativo (SciELO / COSEMS).
* **3,4x mais caro:** Pacientes graves que aguardam em filas ordenadas apenas cronologicamente evoluem para descompensações agudas, gerando internações de urgência e UTI evitáveis.

**Causa Raiz Técnica:** Nos fluxos tradicionais de regulação (como o SISREG), os encaminhamentos escritos em texto livre pelos médicos da Atenção Primária são frequentemente enfileirados por **data de solicitação (FIFO)**, fazendo com que pacientes com angina instável ou suspeita oncológica fiquem atrás de quadros eletivos estáveis.

---

## 💡 2. A Solução: TriagemSaudeIA

O **TriagemSaudeIA** atua como uma camada inteligente de apoio à decisão clínica (*Clinical Decision Support System*) para as Centrais de Regulação do SUS:

1. **Extração Semântica de Sinais de Alarme (*Red Flags*):** Lê o texto clínico não estruturado do encaminhamento da UBS utilizando **Google Gemini 2.5 Flash** com *Structured Outputs* (JSON Schema estrito).
2. **Estratificação de Risco Clínica (0 a 100):** Classifica cada solicitação segundo os protocolos de regulação do Ministério da Saúde (**Vermelho, Laranja, Amarelo e Verde**), sugerindo o CID-10 provável e gerando justificativa clínica auditável.
3. **Reordenação Dinâmica da Fila:** Prioriza automaticamente casos com risco de agravamento imediato ou sujeitos a prazos legais (ex.: Lei dos 30/60 dias da Oncologia).
4. **Governança *Human-in-the-Loop*:** A IA **não substitui o médico regulador** — fornece triagem explicável e exige validação humana com registro de parecer e trilha de auditoria.

---

## 🏗️ 3. Arquitetura e Decisões de Engenharia

Para atender aos requisitos de hospedagem em ambiente compartilhado (**HostGator**) mantendo processamento assíncrono e IA moderna em **Python**, o sistema foi projetado em arquitetura desacoplada:

```text
┌─────────────────────────────────────────────────────────────────┐
│  CAMADA DE APRESENTAÇÃO & INTERFACE (HostGator - HTTPS)         │
│  Domínio: [https://triagemsaudeia.com.br](https://triagemsaudeia.com.br)                         │
│  • Pitch Executivo, Dados Epidemiológicos (Chart.js)            │
│  • Simulador Interativo da Fila (Antes vs. Depois)              │
│  • Formulário de Encaminhamento & Modal de Auditoria Médica     │
└───────────────────────────────┬─────────────────────────────────┘
                                │ REST API / JSON (CORS)
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│  MICROSSERVIÇO DE REGULAÇÃO (Python 3.11 + FastAPI no Render)   │
│  Endpoint: [https://triagem-saude-ia.onrender.com](https://triagem-saude-ia.onrender.com)                │
│  • Validação de payloads via Pydantic                           │
│  • Motor Primário: Google Gemini 2.5 Flash (JSON Schema)        │
│  • Motor Resiliente: Fallback Determinístico de Red Flags       │
│  • Persistência SQLite + Trilha de Auditoria Clínica            │
└─────────────────────────────────────────────────────────────────┘
