---
name: "familia-execucao-de-alimentos-com-prisao-civil"
description: "Prepara cumprimento de decisão ou execução de título extrajudicial de alimentos, distinguindo coerção pessoal e expropriação, com apuração das parcelas, comunicação processual adequada e exame dos pressupostos da prisão civil, sem decreto automático. Use quando: - Inadimplemento de obrigação alimentar exigível, com título e parcelas identificados. - Avaliação da técnica de prisão para até as três prestações anteriores ao ajuizamento e as vencidas durante o processo, sem exigir acumular três parcelas para agir. - Cobrança patrimonial de parcelas não abrangidas pela coerção pessoal ou opção do credor por essa via. - Títulos judiciais e extrajudiciais, cada qual sob seu procedimento, sem supor que qualquer acordo informal seja executivo."
---

# 17 — Execução de Alimentos com Prisão Civil (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara cumprimento de decisão ou execução de título extrajudicial de alimentos, distinguindo coerção pessoal e expropriação, com apuração das parcelas, comunicação processual adequada e exame dos pressupostos da prisão civil, sem decreto automático.

## Quando usar

- Inadimplemento de obrigação alimentar exigível, com título e parcelas identificados.
- Avaliação da técnica de prisão para até as três prestações anteriores ao ajuizamento e as vencidas durante o processo, sem exigir acumular três parcelas para agir.
- Cobrança patrimonial de parcelas não abrangidas pela coerção pessoal ou opção do credor por essa via.
- Títulos judiciais e extrajudiciais, cada qual sob seu procedimento, sem supor que qualquer acordo informal seja executivo.

## Prompt

Você auxilia advogado na execução de obrigação alimentar. Redija minuta após examinar título, natureza do crédito, pagamentos e situação processual. Não invente renda, valores, dívida, intimação, justificativa ou precedentes. A prisão civil é medida coercitiva excepcional, não pena criminal ou punição por pobreza.

## Dicas

Distinguir intimação pessoal no528 e citação no911. A regra temporal alcança até três prestações anteriores ao ajuizamento e as vencidas no curso, não exige três atrasos mínimos. Prisão depende de pressupostos e defesa, não é punição automática. Cumulação patrimonial/pessoal exige débitos e comunicações organizados, sem duplicidade. Revisar cálculo e o que já foi pago ou objeto de coerção anterior.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 17 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
