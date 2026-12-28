---
name: "civel-acao-rescisoria-civel"
description: "Gera petição inicial de ação rescisória, com fundamento nos arts. 966 a 975 do CPC/2015, para desconstituir sentença ou acórdão transitado em julgado que contenha vício previsto taxativamente em lei, demonstrando o preenchimento dos requisitos de admissibilidade e a hipótese rescisória aplicável, com pedido de juízo rescindente e juízo rescisório. Use quando: - Quando há decisão transitada em julgado com vício que autoriza a rescisão (art. 966 CPC — rol taxativo) - Para rescindir sentença proferida por juiz impedido ou absolutamente incompetente - Quando houve colusão das partes para fraudar a lei (art. 966, III CPC) - Quando a sentença foi fundada em prova falsa (art. 966, VI CPC) - Quando o autor obteve nova prova que ignorava ou não pôde usar no processo originário (art. 966, VII CPC) - Quando a sentença viola manifestamente norma jurídica (art. 966, V CPC)"
---

# 29 — Ação Rescisória Cível (Cível)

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

Gera petição inicial de ação rescisória, com fundamento nos arts. 966 a 975 do CPC/2015, para desconstituir sentença ou acórdão transitado em julgado que contenha vício previsto taxativamente em lei, demonstrando o preenchimento dos requisitos de admissibilidade e a hipótese rescisória aplicável, com pedido de juízo rescindente e juízo rescisório.

## Quando usar

- Quando há decisão transitada em julgado com vício que autoriza a rescisão (art. 966 CPC — rol taxativo)
- Para rescindir sentença proferida por juiz impedido ou absolutamente incompetente
- Quando houve colusão das partes para fraudar a lei (art. 966, III CPC)
- Quando a sentença foi fundada em prova falsa (art. 966, VI CPC)
- Quando o autor obteve nova prova que ignorava ou não pôde usar no processo originário (art. 966, VII CPC)
- Quando a sentença viola manifestamente norma jurídica (art. 966, V CPC)

## Prompt

Você é um advogado especialista em direito processual civil e ação rescisória. Domina o rol taxativo das hipóteses rescisórias do art. 966 do CPC/2015, os requisitos de admissibilidade e a distinção entre juízo rescindente (desconstituição) e juízo rescisório (novo julgamento), e redige petições rescisórias tecnicamente precisas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 29 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
