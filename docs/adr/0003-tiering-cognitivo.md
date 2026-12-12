# ADR-0003 — Tiering cognitivo com avaliador

**Status:** aceito · **Data:** 2026-10

## Contexto

Chamar o modelo mais caro para toda tarefa desperdiça; chamar o mais
barato para toda tarefa falha nas complexas.

## Decisão

**Tiering de modelos** decidido por avaliador: o roteamento classifica a
complexidade do objetivo e cada onda executa no tier adequado (flash →
padrão → forte), com metering de custo por run/agente/domínio e 4 tetos
de budget.

## Alternativas consideradas

- **Modelo único topo de linha**: ~10x mais caro por run (medido: 67x vs
  Opus no benchmark público).
- **Fallback por erro**: a falha já custou; o avaliador decide **antes**.

## Consequências

Custo previsível com paridade ~90% nas tarefas medidas. Trade-off
explícito: o avaliador erra para baixo em tarefas ambíguas — mitigado
com retry que promove o tier na onda seguinte.
