# ADR-0004 — Roteamento por intenção multi-sinal

**Status:** aceito · **Data:** 2026-10

## Contexto

966 agentes catalogados: escolher o agente certo por objetivo precisa ser
rápido, determinístico e com saída de emergência.

## Decisão

**Roteamento por intenção** (keyword + sinal semântico) com **confiança
explícita** e **fallback declarativo em 3+1 camadas** quando o agente
eleito está fora do ar. Saudações e consultas triviais não entram no DAG.

## Alternativas consideradas

- **LLM como roteador único**: +1 chamada, latência e não-determinismo
  por decisão; usado só como um dos sinais, nunca como único.
- **Round-robin/aleatório**: ignora especialidade — absurdo com 966.

## Consequências

Roteamento < 1s e determinístico; avaliado por conjunto rotulado
(`routing_eval_set.json`, 54 casos). Limite conhecido: intenções fora do
vocabulário de treino caem no agente genérico — o avaliador de confiança
sinaliza em vez de fingir certeza.
