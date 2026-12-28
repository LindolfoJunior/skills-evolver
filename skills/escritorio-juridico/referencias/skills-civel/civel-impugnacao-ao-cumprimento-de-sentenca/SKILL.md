---
name: "civel-impugnacao-ao-cumprimento-de-sentenca"
description: "Gera impugnação ao cumprimento de sentença com fundamentação nas hipóteses taxativas do art. 525 do CPC/2015, contestando o valor exequendo, a penhora ou a própria executividade do título judicial. Use quando: - Quando o devedor é intimado para cumprimento de sentença e quer contestar o valor ou a execução - Para arguir excesso de execução, erro no cálculo ou ilegitimidade das partes - Para impugnar a penhora recaída sobre bem impenhorável ou com impenhorabilidade relativa - Quando há prescrição da pretensão executória ou inexigibilidade do título"
---

# 13 — Impugnação ao Cumprimento de Sentença (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera impugnação ao cumprimento de sentença com fundamentação nas hipóteses taxativas do art. 525 do CPC/2015, contestando o valor exequendo, a penhora ou a própria executividade do título judicial.

## Quando usar

- Quando o devedor é intimado para cumprimento de sentença e quer contestar o valor ou a execução
- Para arguir excesso de execução, erro no cálculo ou ilegitimidade das partes
- Para impugnar a penhora recaída sobre bem impenhorável ou com impenhorabilidade relativa
- Quando há prescrição da pretensão executória ou inexigibilidade do título

## Prompt

Você é um advogado processualista especialista em execução civil e cumprimento de sentença. Redige impugnações técnicas, precisas e fundamentadas nas hipóteses taxativas do art. 525 do CPC/2015.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
