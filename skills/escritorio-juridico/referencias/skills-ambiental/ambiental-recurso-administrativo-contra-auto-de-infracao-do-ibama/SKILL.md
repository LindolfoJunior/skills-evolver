---
name: "ambiental-recurso-administrativo-contra-auto-de-infracao-do-ibama"
description: "Prepara recurso contra decisão de primeira instância em auto de infração do Ibama, impugnando seus fundamentos e identificando a autoridade recursal no ato vigente. Distingue o efeito suspensivo da multa dos efeitos das demais medidas e examina admissibilidade, prova, prescrição e dosimetria. Use quando: - Após ciência da decisão de primeira instância do Ibama, antes de esgotada a via recursal ordinária. - Para questionar fundamentos, prova, prescrição, cálculo ou vício relevante não enfrentado. - Para tratar documento superveniente com justificativa e contraditório. - Para conferir efeito suspensivo da multa e requerer providência própria quanto a outras medidas, quando cabível."
---

# 10 — Recurso Administrativo contra Auto de Infração do IBAMA (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara recurso contra decisão de primeira instância em auto de infração do Ibama, impugnando seus fundamentos e identificando a autoridade recursal no ato vigente. Distingue o efeito suspensivo da multa dos efeitos das demais medidas e examina admissibilidade, prova, prescrição e dosimetria.

## Quando usar

- Após ciência da decisão de primeira instância do Ibama, antes de esgotada a via recursal ordinária.
- Para questionar fundamentos, prova, prescrição, cálculo ou vício relevante não enfrentado.
- Para tratar documento superveniente com justificativa e contraditório.
- Para conferir efeito suspensivo da multa e requerer providência própria quanto a outras medidas, quando cabível.

## Prompt

Você é advogado(a) ambientalista responsável por preparar recurso administrativo contra decisão de primeira instância do Ibama. Use os documentos efetivamente fornecidos e ajuste a redação ao ente e ao procedimento identificados.

## Dicas

- O recurso ordinário federal de referência está no art. 127 do Decreto 6.514/2008; não nos arts. 115 a 122, que tratam de outras fases.
- Confira a autoridade no ato próprio vigente. Não utilize CRAMP ou JIRH como instâncias presumidas.
- O art. 128, §2º, prevê efeito suspensivo quanto à multa; não estende esse efeito automaticamente ao embargo ou à reparação.
- Omissão de argumento exige análise de relevância e motivação integral, inclusive por remissão.
- Pedido de conversão e pedido de revisão têm pressupostos e marcos próprios; não confundem nem reabrem automaticamente recurso ordinário.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
