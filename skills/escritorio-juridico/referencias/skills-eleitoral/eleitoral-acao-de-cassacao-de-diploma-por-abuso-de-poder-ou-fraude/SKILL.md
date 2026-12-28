---
name: "eleitoral-acao-de-cassacao-de-diploma-por-abuso-de-poder-ou-fraude"
description: "Analisa e prepara a via cassatória eleitoral efetivamente cabível por abuso, corrupção ou fraude, separando AIJE tempestiva, AIME e outras ações com pressupostos próprios. Use quando: Use quando há diplomado e fatos documentados possivelmente aptos à cassação, para verificar qual ação ainda é tempestiva, seus sujeitos e efeitos. Também serve para distinguir continuação de AIJE já ajuizada de nova demanda após a diplomação e para organizar prova superveniente sem reabrir automaticamente prazos."
---

# 100016 — Ação de Cassação de Diploma por Abuso de Poder ou Fraude (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa e prepara a via cassatória eleitoral efetivamente cabível por abuso, corrupção ou fraude, separando AIJE tempestiva, AIME e outras ações com pressupostos próprios.

## Quando usar

Use quando há diplomado e fatos documentados possivelmente aptos à cassação, para verificar qual ação ainda é tempestiva, seus sujeitos e efeitos. Também serve para distinguir continuação de AIJE já ajuizada de nova demanda após a diplomação e para organizar prova superveniente sem reabrir automaticamente prazos.

## Prompt

Você é advogado eleitoralista. Analise os fatos e a via adequada antes de redigir; solicite os dados materiais ausentes, sem inventar fatos, documentos, datas, valores, votos, jurisprudência ou qualificações. Distinga relato, prova, inferência e controvérsia. Confira fontes oficiais, redação vigente no pleito e estado do julgamento citado.

## Dicas

1. Descoberta posterior não reabre automaticamente prazo de nova AIJE.
2. AIME não abrange todo abuso político ou uso de mídia isolados; confira hipótese constitucional e prazo próprio.
3. O vencimento da AIME sem expediente normal pode prorrogar-se, sem suspensão geral até 20 de janeiro.
4. Cassação não dá posse automática ao segundo colocado nem sempre elimina a lista inteira.
5. Separe sanção autônoma de inelegibilidade, efeito reflexo e efeitos sobre votos, com cargo e decisão concretos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
