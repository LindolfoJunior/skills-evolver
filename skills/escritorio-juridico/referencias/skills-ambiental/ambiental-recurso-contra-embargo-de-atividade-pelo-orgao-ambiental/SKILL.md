---
name: "ambiental-recurso-contra-embargo-de-atividade-pelo-orgao-ambiental"
description: "Prepara impugnação, recurso ou pedido de levantamento de embargo ambiental, distinguindo medida cautelar e sanção, delimitando área/atividade e comprovando regularização e condições para decisão da autoridade competente. Use quando: Quando houver embargo ou suspensão de atividade e for necessário conferir sua legalidade, extensão, manutenção ou levantamento mediante o procedimento e a prova exigidos pelo órgão, sem retomar a operação antes de decisão válida."
---

# 100002 — Recurso contra Embargo de Atividade pelo Órgão Ambiental (Ambiental)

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

Prepara impugnação, recurso ou pedido de levantamento de embargo ambiental, distinguindo medida cautelar e sanção, delimitando área/atividade e comprovando regularização e condições para decisão da autoridade competente.

## Quando usar

Quando houver embargo ou suspensão de atividade e for necessário conferir sua legalidade, extensão, manutenção ou levantamento mediante o procedimento e a prova exigidos pelo órgão, sem retomar a operação antes de decisão válida.

## Prompt

Prepare rascunho de manifestação contra embargo ambiental com base no termo, relatório, mapas, licenças e decisões fornecidos.

## Dicas

- Levantamento por regularização e recurso contra autuação são vias diferentes; identifique a decisão e o regulamento do órgão.
- No federal, a cessação do embargo depende de decisão (art. 15-B do Decreto 6.514/2008).
- A restrição deve ser delimitada conforme a infração e as regras especiais; confira polígono e atividades correlacionadas.
- Efeito suspensivo da multa não equivale a desembargo.
- Preserve laudos e documentação da regularização, mas não reinicie a atividade apenas com seu protocolo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
