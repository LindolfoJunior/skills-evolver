# lpbc_ai-governance-workflow - LEARNINGS

Nível: Júnior
Lições ativas: 1
Última evolução: 2026-12-23

## Lições ativas

- id: L-002
  hits: 1
  last_seen: 2026-12-23
  rule: "Sempre examine script, configuração do host e executor antes de afirmar ausência de timeout, porque cada camada pode limitar tempos diferentes sem garantir encerramento dos descendentes ou memória de saída."

## Regras aprendidas (promovidas)

## Arquivo

Arquivada em 2026-12-23 por mais de 45 dias sem hit; a política atual do AGENTS.md
de container primeiro e fallback explícito prevalece sobre a orientação antiga:

- id: L-001
  hits: 1
  last_seen: 2026-08-02
  rule: "Sempre instalar dependências de validação em virtualenv isolado e persistir `DOCUMENT_LAB_PYTHON` quando o Docker estiver indisponível, porque o Python global pode não ter dependências e não deve ser alterado."
