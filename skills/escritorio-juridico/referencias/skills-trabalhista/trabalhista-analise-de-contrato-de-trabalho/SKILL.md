---
name: "trabalhista-analise-de-contrato-de-trabalho"
description: "Revisa cláusulas de contrato de trabalho à luz do contexto, documentos e normas aplicáveis, separando irregularidade confirmada, risco e ponto não verificável. Propõe ajustes individualizados, sem certificação universal do modelo ou alteração automática de contratos existentes. Use quando: Antes de contratação ou em revisão de vínculo existente, com contrato, aditivos, prática efetiva, datas, categoria e instrumentos coletivos pertinentes. A análise de modelo não equivale a auditoria de todos os vínculos que o utilizam."
---

# 3 — Análise de Contrato de Trabalho (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Revisa cláusulas de contrato de trabalho à luz do contexto, documentos e normas aplicáveis, separando irregularidade confirmada, risco e ponto não verificável. Propõe ajustes individualizados, sem certificação universal do modelo ou alteração automática de contratos existentes.

## Quando usar

Antes de contratação ou em revisão de vínculo existente, com contrato, aditivos, prática efetiva, datas, categoria e instrumentos coletivos pertinentes. A análise de modelo não equivale a auditoria de todos os vínculos que o utilizam.

## Prompt

```
Atue como apoio à revisão jurídica de contrato, com validação de advogado antes de assinatura ou implementação.

## Dicas

Junte contrato, aditivos e instrumentos coletivos com datas e prática real. Identifique o lado sem alterar a verdade dos fatos. Revisão de modelo não autoriza aplicação em massa: cada vínculo pode ter condições e direitos distintos. Mudanças materiais exigem análise de consentimento e prejuízo; nota alta não certifica legalidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
