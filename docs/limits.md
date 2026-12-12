# Limites conhecidos e trade-offs

Documentação de maturidade — o que o sistema **não** faz (ainda):

| Limite | Por que | Caminho |
|---|---|---|
| Fila é single-writer (SQLite) | Decisão deliberada — ver ADR-0001 | Sharding por tenant se a carga exigir |
| Escopo do roteador = vocabulário de treino | Intenções novas caem no agente genérico | Avaliador de confiança sinaliza (ADR-0004) |
| 90,4% de sucesso inclui retries recuperados | "Sucesso" = veredito final do ledger | Benchmark de acerto semântico por domínio (roadmap) |
| Cobertura 90,5% é de linha, não de comportamento | Gates medem execução de código | Testes de mutação avaliados |
| Vídeos/demos usam telemetria real mas cenário guiado | Reprodutibilidade | Benchmark público reproduzível (roadmap) |
| WhatsApp/Evolution é ponte não-oficial (Baileys) | Dependência externa instável | Health-check + watchdog autocurativo |
