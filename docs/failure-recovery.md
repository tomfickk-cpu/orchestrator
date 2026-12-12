# Recuperação de falha — a fila retoma depois da queda

Evidência real do mecanismo de resiliência, com dados do ledger
(`exec:stats`, `/v1/exec/stats`) — 12/dez/2026.

## O que acontece quando o processo morre no meio de um run

```
run executando → processo uvicorn morre (restart, reload, crash)
        ↓
_resume_sweep marca verdict=interrupted (resume_tries++)
        ↓
re-enfileira "resume:<run_id>" em exec:goals (fila durável, Redis)
        ↓
goal_worker pega → o run CONTINUA de onde parou (memória intacta)
        ↓
veredito final: pass / fail / blocked / lost (chain cap = 5 retomadas)
```

## Evidência ao vivo

Run real `c5fbaacd7c0c` (meta: *"responda apenas o numero 42"*):

- **12/dez 22:3x** — uvicorn reload matou o processo no meio do run
- `_resume_sweep` marcou `verdict: interrupted`, `resume_tries: 1` e
  re-enfileirou `resume:c5fbaacd7c0c` — sem intervenção humana
- O ledger (`exec:stats:recent`) mostra o padrão em produção:
  entradas `resume|info` e `resume|incomplete` são retomadas reais
  executando neste momento

## Números (12/dez/2026, `/v1/exec/stats`)

| Origem | Runs | Pass rate | Leitura |
|--------|------|-----------|---------|
| `goal` | 146 | **71,9%** | metas de usuário |
| `resume` | 37 | **30,0%** | runs mortos que voltam e completam |
| `retry` | 5 | 60,0% | retry econômico |
| `interrupted` (causa) | 11 | — | mortes por restart/reload |

**30% dos runs mortos no meio voltam e passam** — o restante morre de
verdade (limite de cadeia, recurso ausente) e é classificado `lost`
com causa, nunca zumbi na fila.

## Proteções (rodadas 71–74)

- **Slot drain no shutdown** — lifespan deleta `exec:agent:slot:*`, o
  sweep não espera o TTL de 600s pra re-enfileirar
- **Chain cap por goal** — `exec:chain:<sha(goal)>` limita a 5 retomadas
  acumuladas em 7d (resume de resume de resume vira `lost`)
- **Dedup global** — comandos já executados na família entram no seed do
  planner (`mnemo:cmds:*` — o retomado não repete o que já saiu)
- **Host offline → blocked** — job pendurado com PC sem agente vira
  `blocked` (retry econômico), não `host_timeout`

## Como reproduzir

```bash
# 1. enfileira uma meta que leva alguns passos
curl -X POST http://localhost:8020/v1/exec/agent/v2 \
  -H "x-vault-key: $VAULT_GATEWAY_KEY" -H "Content-Type: application/json" \
  -d '{"goal":"liste os 5 maiores arquivos de C:\\ e salve em C:\\tmp\\big.txt","async_":true}'
# -> {"run_id":"<rid>"}

# 2. derruba o processo no meio do run
docker restart meuagent-orchestrator        # ou: edite um arquivo (uvicorn --reload)

# 3. observa a retomada
curl http://localhost:8020/v1/exec/agent/<rid> -H "x-vault-key: $VAULT_GATEWAY_KEY"
# -> verdict "interrupted" -> re-enfileirado -> veredito final
```
