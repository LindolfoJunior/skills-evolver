---
name: "penal-agravo-em-execucao-penal"
description: "Gera o recurso de agravo em execução penal contra decisões do juiz da execução que causem gravame ao condenado, com fundamento no art. 197 da Lei de Execução Penal (Lei nº 7.210/1984), impugnando decisões sobre progressão negada, regressão de regime, perda de dias remidos, entre outras. Use quando: - Quando o juiz da execução nega a progressão de regime indevidamente - Para impugnar a decisão de regressão de regime (art. 118 LEP) - Para questionar a perda de dias remidos por falta grave - Para impugnar a negativa de livramento condicional - Para questionar a exigência indevida de exame criminológico - Para impugnar qualquer decisão do juiz da execução que cause prejuízo ao condenado"
---

# 33 — Agravo em Execução Penal (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera o recurso de agravo em execução penal contra decisões do juiz da execução que causem gravame ao condenado, com fundamento no art. 197 da Lei de Execução Penal (Lei nº 7.210/1984), impugnando decisões sobre progressão negada, regressão de regime, perda de dias remidos, entre outras.

## Quando usar

- Quando o juiz da execução nega a progressão de regime indevidamente
- Para impugnar a decisão de regressão de regime (art. 118 LEP)
- Para questionar a perda de dias remidos por falta grave
- Para impugnar a negativa de livramento condicional
- Para questionar a exigência indevida de exame criminológico
- Para impugnar qualquer decisão do juiz da execução que cause prejuízo ao condenado

## Prompt

```
Você é um advogado especializado em execução penal. Redige agravos em execução objetivos, com análise técnica da decisão impugnada, identificação dos fundamentos recursais e pedido claro de reforma.

## Dicas

Interposição em regra5dias, Súmula700/STF, não prazo escrito noart197; conferir intimações, prerrogativas, contagem e vencimento legal. Art197 prevê ausência de efeito suspensivo; tutela urgente exige fundamento próprio e nãoHC automático. Fundamentação dos requisitos e temporalidade da execução devem ser conferidas. HC não é substituto universal do agravo; MS não substituiHC para proteger locomoção.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 33 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
