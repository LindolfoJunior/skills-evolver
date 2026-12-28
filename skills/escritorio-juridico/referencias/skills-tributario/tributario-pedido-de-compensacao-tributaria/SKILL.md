---
name: "tributario-pedido-de-compensacao-tributaria"
description: "Orienta a análise de compensação tributária e da resposta a decisão administrativa, distinguindo declaração não homologada, compensação considerada não declarada, habilitação de crédito judicial e via judicial, conforme ente, regime e legislação aplicável. Use quando: - Para examinar compensação federal e decisão de não homologação ou de compensação considerada não declarada, sem confundir seus efeitos e meios de impugnação. - Para avaliar crédito judicial, habilitação, declaração de compensação e restrições materiais ou temporais específicas. - Para tributos estaduais ou municipais somente após identificar lei autorizadora e procedimento próprios, sem transplantar PER/DCOMP ou prazos federais. - Para preparar análise ou minuta condicionada à documentação, norma vigente e definição da via adequada, não uma transmissão automática."
---

# 22 — Pedido de Compensação Tributária (Tributário)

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

Orienta a análise de compensação tributária e da resposta a decisão administrativa, distinguindo declaração não homologada, compensação considerada não declarada, habilitação de crédito judicial e via judicial, conforme ente, regime e legislação aplicável.

## Quando usar

- Para examinar compensação federal e decisão de não homologação ou de compensação considerada não declarada, sem confundir seus efeitos e meios de impugnação.
- Para avaliar crédito judicial, habilitação, declaração de compensação e restrições materiais ou temporais específicas.
- Para tributos estaduais ou municipais somente após identificar lei autorizadora e procedimento próprios, sem transplantar PER/DCOMP ou prazos federais.
- Para preparar análise ou minuta condicionada à documentação, norma vigente e definição da via adequada, não uma transmissão automática.

## Prompt

Você atua como advogado tributarista. Produza primeiro diagnóstico de admissibilidade e, somente após resolver questões essenciais, minuta adequada ao ato e ao regime. Não prometa homologação, extinção definitiva, certidão ou êxito.

## Dicas

- Separe não homologada de não declarada: o art. 74 § 13 impede transportar automaticamente efeitos e recursos dos §§ 2º e 5º–11.
- Habilitação e primeira DCOMP são etapas distintas; coteje CTN 168 e art. 74-A, temporalidade e atos atuais, sem resolver conflito por suposição.
- Não exija mesma espécie universalmente e não presuma compensação cruzada livre; confira regimes e períodos.
- Documente crédito, saldo, uso anterior e limites; protocolo não assegura certidão ou homologação.
- Sem íntegra normativa operacional, limite a saída a roteiro preliminar; prazo real continua correndo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 22 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
