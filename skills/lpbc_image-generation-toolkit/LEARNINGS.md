# Learnings — lpbc_image-generation-toolkit
Nível: Júnior (0 regras promovidas) · Lições ativas: 1 · Última evolução: 2026-12-28

## Lições ativas

- id: L-001
  hits: 1
  last_seen: 2026-08-22
  revisada: 2026-12-28
  regra: "Sempre registre aprendizado cross-engine ou de análise de pacote externo sobre geração de imagem neste LEARNINGS.md, não no da skill vendorizada `lpbc_imagegen`, porque ela veio de um bundle externo e um resync pode sobrescrevê-la (já aconteceu quando morava em `skills/.system/`, e a lição do skill-creator se perdeu)."

## Arquivo

- id: L-001 (redação anterior, arquivada em 2026-12-28)
  motivo: "A premissa caducou: `skills/.system/` foi removida em 5cdf1ff e as skills vendorizadas passaram para a raiz de skills/, versionadas e com LEARNINGS.md próprio — registrar lição nelas deixou de ser proibido. O risco de sobrescrita por resync, que era o núcleo da lição, foi preservado na redação atual."
  regra: "Nunca registre LEARNINGS.md dentro de skills/.system/*: são espelhos vendorizados do Codex, sobrescritos a cada sync (já aconteceu com .system/skill-creator e a lição foi perdida). Qualquer aprendizado cross-engine ou de análise de pacote externo sobre geração de imagem vai para este LEARNINGS.md, não para o de .system/imagegen."
