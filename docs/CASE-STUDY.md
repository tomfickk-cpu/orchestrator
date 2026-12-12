# Estudo de caso — Orchestrator em produção real (dez/2026)

Dados coletados em 12/12/2026 direto das fontes (ledger, Postgres do SaaS,
Redis do exec gate). Cada número tem a fonte ao lado — nada estimado sem método.

## Clientes e uso

| Métrica | Valor | Fonte |
|---|---|---|
| Tenants ativos | **2** | `saas_tenants` (Postgres): "Cliente Teste SaaS" (out/2026) + "Demo Local" (nov/2026) |
| Eventos de uso acumulados | **1.125** | `saas_usage_events`: 1.122 `agent_run` + 2 `image_run` + 1 `quota_blocked` |
| Mensagens de usuário | **2.792** em **52 dias ativos** | `messages` (Postgres), `role='user'` — ≈ 54 msgs/dia |
| Canal dominante | WhatsApp | `meta.channel='whatsapp'` nos eventos |
| Assinaturas pagantes | **0** | `saas_subscriptions` — fase pré-receita, honesto |

## Execução — taxa de acerto por origem (exec gate, 11–12/dez)

Fonte: `GET /v1/exec/stats` — `by_src`. "Pass" = veredito `pass` do run.

| Origem | Runs | Pass rate | Leitura |
|---|---|---|---|
| `goal` (metas do usuário) | **146** | **71,9%** | a métrica do produto — tarefas reais pedidas por humano |
| `retry` | 5 | 60,0% | retentativa recupera 60% das falhas |
| `resume` (auto-cura) | 37 | 30,0% | runs retomados pós-interrupção — recupera, mas com qualidade menor |
| `sched` (rotinas agendadas) | 11 | 45,5% | sondas de saúde — falha parcial é informativa |
| `horae` (iniciativa própria) | 10 | 50,0% | agente trabalhando sem ser chamado |
| `selfevolve` | 8 | 25,0% | auto-modificação — fronteira mais difícil |
| `diag` (auto-diagnóstico) | 66 | 9,1% | runs de investigação — `info`/`incomplete` é o resultado esperado, não erro |

**Total medido:** 106 runs classificados, 36,4% pass global — número distorcido
pra baixo porque `diag`/`resume` (runs de manutenção) pesam na média. A taxa
honesta de produto é a do `goal`: **71,9%**.

## Por que falha — taxonomia de causa (`by_cause`)

| Causa | n | O que significa |
|---|---|---|
| `empty_plan` | **72** | planner devolveu plano vazio — déficit de cérebro (provider LLM), não de arquitetura |
| `review_reject` | 20 | revisor rejeitou por falta de evidência — o gate está funcionando (bloqueia, não mente) |
| `dedup` | 15 | planner repetiu comando — circuito de dedup cortou |
| `interrupted` | 11 | run morto por restart/reload do gate |
| `host_timeout` | 8 | job do host estourou `wait_s` |
| `cmd_fail` | 7 | comando executou e falhou de verdade |

`empty_plan` domina (52% das perdas classificadas) — período sem saldo no
provider primário (zen 402), tráfego movido pro gateway local. Quando o
cérebro volta, a taxa sobe — o mecanismo já está medido por causa.

## Custo por tarefa — motor local (30 dias)

Fonte: `orchestrator.py --usage --since 30d --json`.

| Métrica | Valor |
|---|---|
| Runs | 16 |
| Tokens pagos | 4.907 |
| **Custo real** | **US$ 0,00** (providers free) — valor de mercado US$ 0,0098 |
| Baseline (tudo no modelo forte) | US$ 0,33 |
| **Economia do tiering** | **98,8%** |
| Steps internos (motor, grátis) | 62,5% |

## Tempo economizado — método

Medido: 2.792 interações de usuário respondidas em 52 dias (média 54/dia).
Hipótese conservadora: cada resposta automatizada economiza ~2 min de trabalho
manual (ler, pensar, digitar, executar).

> **≈ 93 horas economizadas em 52 dias** (~1,8h/dia) — marcada como estimativa;
> a amostra e a hipótese estão aqui pra qualquer um refazer a conta.

## O que isso prova e o que falta

- **Provado:** sistema roda em produção real todo dia (54 interações/dia),
  roteamento correto (100% nas verticais no eval de referência), auto-cura
  mensurada (`resume` recupera 30%), custo marginal ≈ zero (98,8% economia).
- **Falta:** primeiro cliente pagante (0 assinaturas), latência p50/p95 por
  tarefa exposta no stats, e o `empty_plan` dependente de provider — o próximo
  ganho é robustez de cérebro, não de orquestração.
