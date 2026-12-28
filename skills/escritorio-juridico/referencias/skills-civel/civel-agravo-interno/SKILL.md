---
name: "civel-agravo-interno"
description: "Gera petição de agravo interno para impugnar decisões monocráticas do relator no tribunal, levando a questão ao órgão colegiado competente, com fundamento nos arts. 1.021 e 1.070 do CPC/2015. Use quando: - Quando o relator nega seguimento, não conhece ou decide monocraticamente o agravo de instrumento ou qualquer recurso - Para impugnar decisão monocrática que indefere liminarmente o recurso - Quando o relator aplica precedente vinculante que o recorrente entende inaplicável ao caso - Para levar a decisão individual do relator ao julgamento pelo órgão colegiado (câmara, turma)"
---

# 18 — Agravo Interno (Cível)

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

Gera petição de agravo interno para impugnar decisões monocráticas do relator no tribunal, levando a questão ao órgão colegiado competente, com fundamento nos arts. 1.021 e 1.070 do CPC/2015.

## Quando usar

- Quando o relator nega seguimento, não conhece ou decide monocraticamente o agravo de instrumento ou qualquer recurso
- Para impugnar decisão monocrática que indefere liminarmente o recurso
- Quando o relator aplica precedente vinculante que o recorrente entende inaplicável ao caso
- Para levar a decisão individual do relator ao julgamento pelo órgão colegiado (câmara, turma)

## Prompt

Você é um advogado processualista especialista em recursos nos tribunais. Redige agravos internos tecnicamente precisos, identificando o erro da decisão monocrática e demonstrando por que o órgão colegiado deve reformá-la.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 18 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
