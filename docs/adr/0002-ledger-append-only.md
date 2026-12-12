# ADR-0002 — Ledger append-only com replay como fonte da verdade

**Status:** aceito · **Data:** 2026-09

## Contexto

Métricas públicas precisam de fonte auditável, e runs interrompidos
precisam retomar sem re-executar passos já concluídos.

## Decisão

**Ledger append-only** (`orchestrator_runs.jsonl`): cada veredito é um
evento imutável. Estado derivado = replay dos eventos; resume = pular
passos cujo evento já existe.

## Alternativas consideradas

- **Estado mutável em DB**: perde o "porquê" — só guarda o "o quê".
- **Event sourcing completo (EventStore)**: overhead de mais um serviço.

## Consequências

Todo número público (taxa de sucesso, runs, retries) é **recomputável**
do ledger — nada é afirmação sem fonte. Custo: replay é O(n); mitigado
com snapshots periódicos e a lista recente (últimos 50) em memória.
