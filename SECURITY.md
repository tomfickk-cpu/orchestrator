# Política de Segurança

## Reportar vulnerabilidade

Abra um **GitHub Security Advisory** no repositório ou contate via LinkedIn
(link no perfil). Não abra issue pública para vulnerabilidade. Resposta em
até 72h.

## Escopo

Este repositório é a **vitrine técnica** do Orchestrator (código
proprietário). A superfície real em produção inclui: exec gate
autenticado (`x-vault-key`), nomos (blocklist/warnlist de comandos),
redação de segredos no ledger e isolamento por tenant.

## Práticas publicadas

- Auditoria OWASP executada contra o próprio código (120 ocorrências
  catalogadas e tratadas — ver `docs/`)
- Gate de execução: comandos em produção passam por veredito de política
- Sem segredos em commits — chaves via vault/`.env` fora do repo
