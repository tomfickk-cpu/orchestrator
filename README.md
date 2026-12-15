<div align="center">

# ORCHESTRATOR

### Plataforma de Orquestração Neural Multiagente

**966 agentes de IA especializados · 2.241 testes automatizados · v4.70.0**

[![Agents](https://img.shields.io/badge/agentes-966-22d3ee)](.)
[![Tests](https://img.shields.io/badge/testes-2241%20|%20cobertura%20%3E%3D90%25-34d399)](.)
[![Release](https://img.shields.io/badge/release-v4.70.0-a855f7)](.)
[![License](https://img.shields.io/badge/código-proprietário-fbbf24)](.)

<img src="assets/cover.png" width="900" alt="Orchestrator — cover"/>

*O cérebro que coordena 966 agentes de IA para executar qualquer tarefa de software, engenharia e negócio — em segundos.*

</div>

---

## Demo — o motor rodando de verdade

Health check dos agentes, roteamento real de um pedido ("checkout Pix com webhook") para especialistas no DAG, fila durável e extrato de custo por execução:

<div align="center">
<img src="assets/demo-terminal.gif" width="900" alt="Orchestrator — demo do motor no terminal"/>
</div>

> **Produto:** o Orchestrator empacotado está no ar em [meupack.dev](https://meupack.dev)

---

## Visão geral

O **Orchestrator** é uma plataforma de orquestração multiagente de produção — não um protótipo, não um wrapper de LLM. Ele recebe um objetivo em linguagem natural, identifica a intenção, seleciona o especialista certo entre **966 agentes catalogados**, delega a execução em paralelo e audita cada decisão.

> **Por que é essencial:** o Orchestrator centraliza a inteligência e o controle da execução, funcionando como um **cérebro agnóstico à interface**. Ele transforma consumo bruto de tokens em **operação cirúrgica** — empresas usam planos básicos de plataformas caras e obtêm economia drástica sem perder performance. O diferencial é **economia drástica medida** — 98,8% de redução de custo por tiering no estudo de caso real — com autonomia total, resiliência local e custo previsível. A comparação controlada de qualidade vs. modelos frontier é publicada em benchmarks conforme os testes lado a lado amadurecem. É a camada definitiva de otimização de custos e soberania técnica para quem precisa de automação pesada.

O projeto demonstra, em código real e operação contínua:

- **Roteamento por intenção** — keyword matching com score de especificidade + resgate semântico, confiança explícita e fallback automático em 3+1 camadas
- **Orquestração multiagente** — planos decompostos em ondas de DAG, delegação paralela com `subagent_type` tipado e validado por registry
- **Tiering cognitivo de modelos** — o avaliador aprova ou reprova a saída do modelo econômico; reprovação escala automaticamente para o tier mais forte. Paga-se caro apenas quando necessário
- **Governança de custo** — 4 tetos de budget (US$/tokens por run, domínio e agente) com metering real e políticas abort/downgrade/notify
- **Resiliência** — fila durável SQLite com leases, retry com backoff, idempotência por step-key e resume de runs interrompidos
- **Auditabilidade** — ledger append-only (event sourcing leve) com replay completo de cada run
- **Observabilidade** — métricas Prometheus, dashboards Grafana provisionados, logs estruturados JSONL e health persistente por agente
- **Qualidade de release** — 2.241 testes automatizados coletados (`pytest --collect-only`), gate de cobertura ≥90%, catálogo validado por JSON Schema
- **MCP & Context Engineering** — integração via Model Context Protocol, regras anti-alucinação (PlayMode) com exploração automática de codebase
- **Engenharia real** — agentes verticais de BIM (FreeCAD→IFC), mecânica (OpenSCAD→STL), estrutural (CalculiX FEM), elétrica (KiCad→Gerbers) e verticais brasileiras (LGPD, eMAG, Pix/BACEN, licitações, reforma tributária)
- **Voz nativa** — comando de voz `00001` com respostas TTS em pt-BR

> O código-fonte é proprietário. Este repositório é uma vitrine técnica: arquitetura, métricas e evidências de produção.

---

## Arquitetura (visão de alto nível)

```mermaid
flowchart TD
    A[Objetivo do usuário] --> B{Saudação?}
    B -- sim --> R[Resposta direta]
    B -- não --> C[Roteamento por intenção<br/>keyword + semântico<br/>confiança explícita]
    C --> D{Agente saudável?}
    D -- não --> E[Fallback declarativo<br/>3+1 camadas]
    D -- sim --> F[Plano em ondas de DAG<br/>build_plan + gatilhos LGPD/eMAG]
    E --> F
    F --> G[Fila durável SQLite<br/>leases + reclaim]
    G --> H[Execução por ondas<br/>retry + backoff + idempotência<br/>tiering de modelos com avaliador]
    H --> I[Ledger append-only<br/>replay + resume]
    H --> J[Telemetria metered<br/>Prometheus + dashboards Grafana]
    I --> K[Resumo final auditável]
```

**Seis camadas do sistema:** Interface (voz/CLI/API) → Orquestração (roteamento, planner, DAG) → Execução (fila, retry, sandbox) → Inteligência (agentes, skills, avaliador) → Dados (ledger, métricas, catálogo schema-first) → Infraestrutura (Grafana, Prometheus, CI).

---

## Métricas reais de produção

Extraídas do ledger de execuções — não são estimativas de marketing:

| Métrica | Valor |
|---|---|
| Agentes especializados catalogados | **966** (schema-first, 0 referências quebradas) |
| Testes automatizados | **2.241** coletados — gate de cobertura ≥90% |
| Núcleo do orquestrador | **8.697 linhas** de pipeline auditável |
| Execuções registradas no ledger | **175 runs** (20-set → 8-dez-2026, 0 simuladas) |
| Taxa de sucesso | **89,7%** (157 ok de 175) — **42 runs só passaram após fallback automático** |
| Roteamento por objetivo | **< 1s**, determinístico |
| Avaliação de roteamento | **54 casos** rotulados · 100% no padrão (multi-signal) |
| Metering de custo | real por run, agente e domínio — 4 tetos de budget |
| Auditoria OWASP real | 120 ocorrências em 16 arquivos |
| Releases versionadas | **69** versões com changelog disciplinado |
| Painéis Grafana | provisionados (engenharia + watchdog) |

### Como medimos

Cada número da tabela vem de uma fonte verificável no código-fonte — não de estimativa:

| Métrica | Fonte |
|---|---|
| Agentes catalogados | `agents.json` validado por `agents.schema.json` |
| Testes / cobertura | `pytest --collect-only` + gate de cobertura do `pytest.ini` |
| Linhas do núcleo | `orchestrator.py` (pipeline principal) |
| Runs, sucesso, retries | ledger append-only de execuções (`orchestrator_runs.jsonl`) |
| Avaliação de roteamento | `routing_eval_set.json` — conjunto rotulado |
| Releases | entradas versionadas do `CHANGELOG.md` |

### Telemetria ao vivo

<img src="assets/telemetry-dashboard.png" width="900" alt="Dashboard de telemetria — gauges, execuções, custo por tier"/>

### Números do ledger

<img src="assets/real-metrics.png" width="900" alt="Números reais — taxa de sucesso, tokens por tier, esteira de qualidade"/>

### Arquitetura em seis camadas

<img src="assets/architecture.png" width="900" alt="Arquitetura — seis camadas do sistema"/>

### ROI

<img src="assets/roi.png" width="900" alt="ROI — equipe tradicional vs Orchestrator"/>

### Comparativo de mercado

<img src="assets/vs-giants.png" width="900" alt="Comparativo — 11 de 13 critérios vs. gigantes"/>

---

## Decisões de arquitetura (ADRs)

| ADR | Decisão |
|---|---|
| [0001](docs/adr/0001-fila-propria-sqlite.md) | Fila própria em SQLite — por que não Temporal/Celery |
| [0002](docs/adr/0002-ledger-append-only.md) | Ledger append-only + replay como fonte da verdade |
| [0003](docs/adr/0003-tiering-cognitivo.md) | Tiering cognitivo com avaliador (custo vs paridade) |
| [0004](docs/adr/0004-roteamento-por-intencao.md) | Roteamento por intenção multi-sinal, < 1s determinístico |

[Limites conhecidos](docs/limits.md) · [Segurança](SECURITY.md)

## Núcleo aberto e métricas verificáveis

| Recurso | Onde |
|---|---|
| **Núcleo open-source (MIT)** | [intent-router](https://github.com/tomfickk-cpu/intent-router) — roteamento por intenção com o mesmo contrato de produção + `agents.schema.json` + testes + CI [![ci](https://github.com/tomfickk-cpu/intent-router/actions/workflows/ci.yml/badge.svg)](https://github.com/tomfickk-cpu/intent-router/actions/workflows/ci.yml) |
| **Eval de acerto real** | [docs/eval/latest.md](docs/eval/latest.md) — tarefas de referência por domínio, aceite = artefato verificado (não só "run completou"), com data e amostra |
| **Estudo de caso SaaS** | [docs/CASE-STUDY.md](docs/CASE-STUDY.md) — 2 tenants, 1.125 eventos de uso, 2.792 interações em 52 dias, **71,9% pass em metas reais** (medida mais rigorosa que os 89,7% do ledger, que inclui runs internas) — tudo com fonte |
| **Benchmarks reproduzíveis** | [docs/benchmarks/latest.md](docs/benchmarks/latest.md) — latência de roteamento p50/p95 (in-process e CLI), taxa de sucesso por origem, causas de perda e custo por run, com método e dados brutos |
| **Recuperação de falha** | [docs/failure-recovery.md](docs/failure-recovery.md) — a fila retoma depois da queda: `interrupted` → resume sweep → veredito final, com run real e receita de reprodução |

---

## Stack e práticas de engenharia

- **Linguagens:** Python (núcleo), TypeScript/Node (integrações, bridge MCP), JavaScript (site)
- **Qualidade:** pytest com gate `--cov-fail-under`, JSON Schema como contrato, validação referencial de catálogo, suítes unitário/integração/E2E
- **Confiabilidade:** durable queue (SQLite + leases), event sourcing leve, saga-style resume, bounded parallelism por ondas
- **AI-native dev:** orquestração multiagente, MCP, context engineering, spec-first, subagents tipados — o projeto é ao mesmo tempo **produto** e **prova do método**
- **DevOps:** releases semânticas com changelog, CI, sandbox por run, métricas Prometheus
- **Conformidade:** gatilhos automáticos LGPD (ANPD/ROPA) e eMAG 3.1/WCAG 2.2 no planner

---

## Demonstração e evidências

| Recurso | Arquivo |
|---|---|
| 🎬 Vídeo — run E2E real (0:56, narrado): meta → roteamento por intenção → execução no host → verdict → ledger | [docs/VIDEO-DEMO-RUN-E2E.mp4](docs/VIDEO-DEMO-RUN-E2E.mp4) |
| 🎬 Vídeo — tour do site (2:31, narrado) | [docs/VIDEO-SITE-ORCHESTRATOR.mp4](docs/VIDEO-SITE-ORCHESTRATOR.mp4) |
| 🎬 Vídeo — apresentação em slides (7:17, narrado) | [docs/VIDEO-APRESENTACAO-SLIDES.mp4](docs/VIDEO-APRESENTACAO-SLIDES.mp4) — [▶ assistir no YouTube](https://youtu.be/XGYxpYEAnoc) |
| 📄 Comparativo de custos (ROI) | [docs/Orquestrador_Comparativo_Custos.pdf](docs/Orquestrador_Comparativo_Custos.pdf) |

https://github.com/user-attachments/assets/71f4bf31-e280-4c5e-9175-b60b57f81c3b

https://github.com/user-attachments/assets/67bda1e2-f13f-4da0-8dc4-4df7fcd7b4ff

### Artefatos reais gerados pelos agentes

Documentos técnicos produzidos de ponta a ponta pela plataforma — evidência, não mockup:

| Artefato | PDF |
|---|---|
| Relatório de auditoria OWASP (120 ocorrências / 16 arquivos) | [abrir](docs/artefatos-reais/relatorio-auditoria-seguranca-owasp.pdf) |
| Parecer de conformidade LGPD (ROPA, bases legais) | [abrir](docs/artefatos-reais/parecer-conformidade-lgpd.pdf) |
| Especificação de projeto BIM (FreeCAD→IFC4) | [abrir](docs/artefatos-reais/especificacao-projeto-bim.pdf) |
| Análise estrutural FEM (CalculiX, validação analítica) | [abrir](docs/artefatos-reais/relatorio-analise-estrutural-fem.pdf) |
| Projeto de PCB KiCad (placa IoT 2 camadas → Gerbers) | [abrir](docs/artefatos-reais/projeto-pcb-kicad.pdf) |
| Plano de arquitetura de software (966 agentes, gate 1.367) | [abrir](docs/artefatos-reais/plano-arquitetura-software.pdf) |

<img src="assets/site-hero.png" width="440" alt="Site — hero"/> <img src="assets/site-dashboards.png" width="440" alt="Site — dashboards"/>

---

## English summary

**Orchestrator** is a production-grade multi-agent orchestration platform: 966 cataloged AI agents, intent-based routing with explicit confidence and multi-layer fallback, DAG-wave parallel delegation, cognitive model tiering with automatic quality gating and escalation, durable SQLite queues with leases and idempotent resume, an append-only run ledger with full replay, real token/cost metering across 4 budget ceilings, Prometheus/Grafana observability, and a 2,241-test quality gate at ≥90% coverage. It also ships vertical engineering agents (BIM, mechanical, structural FEM, PCB) and Brazil-native compliance automation (LGPD, eMAG, Pix/BACEN). Built end-to-end using AI-native development: MCP, context engineering, spec-first and typed subagents.

---

<div align="center">

**Autor:** Wellington Carlos Fick
**Contato:** stayboard.tom@gmail.com

*Arquitetura própria, determinística e auditável — cada decisão explícita, testada e observável.*

</div>
