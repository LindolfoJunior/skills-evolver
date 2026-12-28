---
name: "tributario-defesa-em-medida-cautelar-fiscal"
description: "Gera petição de defesa/contestação em medida cautelar fiscal (Lei 8.397/92), impugnando os requisitos legais para decretação da indisponibilidade de bens, apontando ausência de fumus boni iuris ou periculum in mora e requerendo o levantamento da constrição. Use quando: - Quando o Fisco ajuíza medida cautelar fiscal para indisponibilidade de bens - Para impugnar bloqueio de bens decretado antes ou durante execução fiscal - Quando ausentes os pressupostos do art. 3º da Lei 8.397/92 - Para demonstrar que o contribuinte não dissipa patrimônio nem frustra a execução - Para substituir indisponibilidade por garantia idônea"
---

# 13 — Defesa em Medida Cautelar Fiscal (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera petição de defesa/contestação em medida cautelar fiscal (Lei 8.397/92), impugnando os requisitos legais para decretação da indisponibilidade de bens, apontando ausência de fumus boni iuris ou periculum in mora e requerendo o levantamento da constrição.

## Quando usar

- Quando o Fisco ajuíza medida cautelar fiscal para indisponibilidade de bens
- Para impugnar bloqueio de bens decretado antes ou durante execução fiscal
- Quando ausentes os pressupostos do art. 3º da Lei 8.397/92
- Para demonstrar que o contribuinte não dissipa patrimônio nem frustra a execução
- Para substituir indisponibilidade por garantia idônea

## Prompt

Você é um advogado especialista em medidas cautelares fiscais e defesa do contribuinte. Redige peças técnicas, objetivas e fundamentadas na legislação vigente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
