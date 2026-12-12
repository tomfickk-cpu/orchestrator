# Benchmarks do Orchestrator — 12/12/2026 05:56

Metodo e dados brutos em `bench-20261212.json` (mesmo diretorio). Reproduzivel: `python eval/bench.py` no repo privado `meu-agent-ia`.
Host: `PROJETOSDESOFTW`.

## Latencia de roteamento

| Caminho | n | min | p50 | p95 | max |
|---------|---|-----|-----|-----|-----|
| `route_goal()` in-process (algoritmo puro) | 300 | 14.17 ms | 23.09 ms | 33.237 ms | 73.058 ms |
| `orchestrator.py --json` (CLI end-to-end) | 6 | 1.09 s | 1.23 s | 3.87 s | 4.71 s |

## Taxa de sucesso (ledger-verified)

| Metrica | Valor |
|---------|-------|
| pass_rate global | 0.364 |
| recent_pass_rate (ultimos 50) | 0.375 |
| user_pass_rate (metas, cumulativo) | 0.719 |
| user_pass_rate_recent (metas, ultimos 50) | 0.0 |
| total de runs | 106 |

### Por origem

| origem | runs | pass_rate |
|--------|------|-----------|
| counted | 0 | None |
| diag | 66 | 0.091 |
| goal | 146 | 0.719 |
| horae | 10 | 0.5 |
| resume | 37 | 0.3 |
| retry | 5 | 0.6 |
| sched | 11 | 0.455 |
| selfevolve | 8 | 0.25 |

### Causas de perda (`_loss_cause`)

```json
{
  "empty_plan": 72,
  "review_reject": 20,
  "dedup": 15,
  "interrupted": 11,
  "host_timeout": 8,
  "cmd_fail": 7,
  "unknown": 4
}
```

## Custo por run

```
EXTRATO DE CONSUMO — todo o historico
  runs: 16 · passos executados: 24

  API EXTERNA (pago):
    passos que consumiram API: 9
    tokens pagos: 4,907
      · execucao das tarefas: 0 tokens (0 sessoes · mercado US$ 0.0000)
      · roteamento/autocriacao: 4,907 tokens (5 chamadas · mercado US$ 0.0098)
    custo real cobrado: US$ 0.0000
    valor de mercado desses tokens: US$ 0.0098

  MOTOR INTERNO (gratis):
    passos resolvidos internamente: 15 (62.5%)
    desses, cache sem custo novo: 1

  ECONOMIA vs tudo-em-strong:
    custo hipotetico: US$ 0.3255
    economizado: US$ 0.3215 (98.8%)

```

---
Gerado por `eval/bench.py` — reproduzivel com `python eval/bench.py`.
