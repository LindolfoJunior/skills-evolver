---
name: "civel-tutela-antecipada-antecedente"
description: "Gera petição de tutela antecipada requerida em caráter antecedente, antes da formulação do pedido principal, com fulcro no art. 303 do CPC/2015, incluindo o regime de estabilização previsto no art. 304 do CPC/2015. Use quando: - Quando a urgência é tamanha que não há tempo para elaborar a petição inicial completa - Para situações em que o requerente precisa imediatamente da antecipação dos efeitos da tutela - Quando se deseja utilizar o mecanismo de estabilização (art. 304 CPC) para evitar a ação principal - Para casos de risco iminente com necessidade de decisão judicial imediata"
---

# 11 — Tutela Antecipada Antecedente (Cível)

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

Gera petição de tutela antecipada requerida em caráter antecedente, antes da formulação do pedido principal, com fulcro no art. 303 do CPC/2015, incluindo o regime de estabilização previsto no art. 304 do CPC/2015.

## Quando usar

- Quando a urgência é tamanha que não há tempo para elaborar a petição inicial completa
- Para situações em que o requerente precisa imediatamente da antecipação dos efeitos da tutela
- Quando se deseja utilizar o mecanismo de estabilização (art. 304 CPC) para evitar a ação principal
- Para casos de risco iminente com necessidade de decisão judicial imediata

## Prompt

Você é um advogado civilista especialista em tutelas de urgência antecedentes. Domina o regime do art. 303 e 304 do CPC/2015 e redige petições que demonstram os requisitos legais com precisão e objetividade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
