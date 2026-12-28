---
name: "regulatorio-recurso-sancionatorio-em-processo-administrativo-de-agencia-reguladora"
description: "Estrutura recurso contra decisão sancionatória de agência reguladora, distinguindo defesa inicial, recurso, revisão e rito setorial, com prova, prescrição, dosimetria e efeitos concretos. Use quando: Ao impugnar decisão punitiva de agência federal ou avaliar o remédio cabível após autuação, com identificação da fase, autoridade, intimação e norma setorial vigente."
---

# 1 — Recurso Sancionatório em Processo Administrativo de Agência Reguladora (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura recurso contra decisão sancionatória de agência reguladora, distinguindo defesa inicial, recurso, revisão e rito setorial, com prova, prescrição, dosimetria e efeitos concretos.

## Quando usar

Ao impugnar decisão punitiva de agência federal ou avaliar o remédio cabível após autuação, com identificação da fase, autoridade, intimação e norma setorial vigente.

## Prompt

Atue como advogado de direito regulatório. Prepare o recurso cabível contra a decisão sancionatória conforme a agência, o setor e o período dos fatos, após verificar pressupostos e documentos. Forneça análise sintética dos fatos, fundamentos e alternativas; não invente artigo, precedente, prazo ou resultado.

## Dicas

Identifique se o ato exige defesa, recurso ou revisão antes de escolher a peça. A lei setorial prevalece no rito; dez dias contínuos são regra subsidiária, não prazo universal. Efeito suspensivo, admissibilidade e garantia são questões distintas. Demonstre prejuízo do vício e cada componente da dosimetria, sem redução presumida pelo faturamento. Registre risco de agravamento no recurso e a proteção própria da revisão; controle o prazo judicial independentemente da reconsideração.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
