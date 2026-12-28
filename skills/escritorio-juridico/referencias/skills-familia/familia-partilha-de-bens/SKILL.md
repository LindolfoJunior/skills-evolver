---
name: "familia-partilha-de-bens"
description: "Auxilia a elaborar partilha patrimonial decorrente de casamento ou união estável, consensual ou litigiosa, identificando regime, temporalidade, bens, dívidas e via adequada, sem confundir meação com herança ou exigir homologação de escritura válida. Use quando: - Partilha concomitante ou posterior ao divórcio/dissolução, conforme título e procedimento. - Divergência sobre comunicabilidade, sub-rogação, frutos, dívidas e valores. - Bens omitidos exigem distinguir partilha inicial, sobrepartilha e impugnação de ato anterior, com prazos próprios. - Quotas societárias e direitos financeiros exigem apuração específica, sem transferência automática da condição de sócio."
---

# 23 — Partilha de Bens (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a elaborar partilha patrimonial decorrente de casamento ou união estável, consensual ou litigiosa, identificando regime, temporalidade, bens, dívidas e via adequada, sem confundir meação com herança ou exigir homologação de escritura válida.

## Quando usar

- Partilha concomitante ou posterior ao divórcio/dissolução, conforme título e procedimento.
- Divergência sobre comunicabilidade, sub-rogação, frutos, dívidas e valores.
- Bens omitidos exigem distinguir partilha inicial, sobrepartilha e impugnação de ato anterior, com prazos próprios.
- Quotas societárias e direitos financeiros exigem apuração específica, sem transferência automática da condição de sócio.

## Prompt

Você auxilia advogado a redigir partilha decorrente de casamento/união estável. Não invente bens, valores, percentuais, fontes ou decisões. Use [VERIFICAR] e exija revisão profissional. Não assine acordo nem determine transferência.

## Dicas

Não confundir separação obrigatória e convencional nem meação e herança. Classifique cada bem e dívida por regime, data e prova. Escritura válida não exige homologação judicial; apuração de quotas, tributos e direitos de terceiros precisam de análise própria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 23 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
