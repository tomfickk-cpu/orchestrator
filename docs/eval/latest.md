# Eval de tarefas de referencia — 2026-12-12 22:55 UTC

**Taxa de acerto real: 50.0%** (5/10 tarefas — aceite = artefato verificado)

Roteamento 100% (5/5, incl. verticais Pix/licitacao). Tarefas de execucao
0/5 nesta janela: o exec gate estava em loop de reload por desenvolvimento
ativo (uvicorn --reload + bind-mount OneDrive) — falha de ambiente, nao do
produto. Baseline de execucao sai da task semanal (segunda 9h, janela quieta).

| Dominio | Acerto | n |
|---|---|---|
| computation | 0.0% | 1 |
| filesystem | 0.0% | 2 |
| routing | 100.0% | 5 |
| system-info | 0.0% | 2 |

| Tarefa | Veredito | Aceite | s |
|---|---|---|---|
| fs-write-file | error | FAIL | 0.0 |
| sys-disk-free | error | FAIL | 0.0 |
| sys-uptime-json | error | FAIL | 0.0 |
| math-arith | error | FAIL | 0.0 |
| fs-list-big | error | FAIL | 0.0 |
| route-pix | banco-central-pix | PASS | 6.8 |
| route-licitacao | gov-licitacoes | PASS | 4.8 |
| route-pix-copia-cola | pix-pagamento | PASS | 6.1 |
| route-licitacao-pregao | gov-licitacoes | PASS | 4.6 |
| route-open-finance | banco-central-pix | PASS | 12.1 |
