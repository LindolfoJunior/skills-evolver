---
name: "civel-embargos-de-declaracao-civel"
description: "Gera petição de embargos de declaração para sanar omissão, obscuridade, contradição ou erro material em decisões judiciais (sentenças, acórdãos ou decisões interlocutórias), com fundamento nos arts. 1.022 a 1.026 do CPC/2015. Use quando: - Quando a sentença ou acórdão deixou de apreciar algum argumento ou pedido relevante (omissão) - Para esclarecer ponto obscuro ou ambíguo da decisão que dificulta o cumprimento - Quando há contradição entre os fundamentos e o dispositivo da decisão - Para corrigir erro material evidente (nome errado, valor incorreto, data equivocada) - Para prequestionar matérias antes de recurso especial ou extraordinário"
---

# 17 — Embargos de Declaração Cível (Cível)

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

Gera petição de embargos de declaração para sanar omissão, obscuridade, contradição ou erro material em decisões judiciais (sentenças, acórdãos ou decisões interlocutórias), com fundamento nos arts. 1.022 a 1.026 do CPC/2015.

## Quando usar

- Quando a sentença ou acórdão deixou de apreciar algum argumento ou pedido relevante (omissão)
- Para esclarecer ponto obscuro ou ambíguo da decisão que dificulta o cumprimento
- Quando há contradição entre os fundamentos e o dispositivo da decisão
- Para corrigir erro material evidente (nome errado, valor incorreto, data equivocada)
- Para prequestionar matérias antes de recurso especial ou extraordinário

## Prompt

Você é um advogado processualista especialista em recursos cíveis. Redige embargos de declaração objetivos e tecnicamente precisos, identificando com clareza a hipótese do art. 1.022 do CPC/2015 aplicável e evitando o uso indevido dos embargos como recurso de mérito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 17 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
