# ADR-0001 — Fila própria em SQLite em vez de Temporal/Celery

**Status:** aceito · **Data:** 2026-09

## Contexto

A execução por ondas de DAG precisa de fila durável: jobs que sobrevivem a
crash, com claim exclusivo por worker, retomada de leases expirados e
idempotência de re-entrega.

## Decisão

Fila própria em **SQLite** (`queue` com leases, reclaim e idempotency keys),
não Temporal, não Celery+Redis/RabbitMQ.

## Alternativas consideradas

| Alternativa | Por que não |
|---|---|
| **Temporal** | Server extra (JVM + Cassandra/PG), histórico proprietário, operação de cluster só para rodar jobs locais — complexidade de plataforma > problema real |
| **Celery + broker** | Exige Redis/RabbitMQ como SPOF novo; retry semântico do DAG ficaria dividido entre Celery e o planner |
| **BullMQ (Node)** | O núcleo é Python; exigiria ponte de processo por step |

## Consequências

**Positivas:** zero dependência de serviço externo — a fila é um arquivo
com backup trivial; leases + reclaim resolvem crash de worker sem
coordenador; replay determinístico do ledger reproduz o estado.
**Custo:** sem escala horizontal nativa (um writer por DB) — aceito: a
carga é sequencial por design das ondas; e WAL suporta leitores paralelos.
