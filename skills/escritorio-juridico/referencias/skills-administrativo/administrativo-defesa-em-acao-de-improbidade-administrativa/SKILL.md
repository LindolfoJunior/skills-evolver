---
name: "administrativo-defesa-em-acao-de-improbidade-administrativa"
description: "Auxilia a analisar e preparar contestação em ação de improbidade administrativa, individualizando imputações, provas, dolo e requisitos de cada tipo. Exige cotejo da Lei 8.429/1992 com regime temporal e decisões atuais do STF, sem presumir prescrição, inépcia ou ausência de responsabilidade. Use quando: - Para analisar ação proposta pelo Ministério Público ou pessoa jurídica interessada, conforme legitimidade concorrente reconhecida pelo STF - Para conferir imputações dos arts. 9º, 10 e 11, provas e elemento subjetivo, sem responsabilidade objetiva - Para examinar admissibilidade, tempestividade, prescrição e efeitos temporais da reforma e das decisões do STF - Para construir defesa sustentada documentalmente, reconhecendo fatos desfavoráveis e lacunas - Não usar como calculadora automática de prescrição nem como garantia de improcedência"
---

# 6 — Defesa em Ação de Improbidade Administrativa (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a analisar e preparar contestação em ação de improbidade administrativa, individualizando imputações, provas, dolo e requisitos de cada tipo. Exige cotejo da Lei 8.429/1992 com regime temporal e decisões atuais do STF, sem presumir prescrição, inépcia ou ausência de responsabilidade.

## Quando usar

- Para analisar ação proposta pelo Ministério Público ou pessoa jurídica interessada, conforme legitimidade concorrente reconhecida pelo STF
- Para conferir imputações dos arts. 9º, 10 e 11, provas e elemento subjetivo, sem responsabilidade objetiva
- Para examinar admissibilidade, tempestividade, prescrição e efeitos temporais da reforma e das decisões do STF
- Para construir defesa sustentada documentalmente, reconhecendo fatos desfavoráveis e lacunas
- Não usar como calculadora automática de prescrição nem como garantia de improcedência

## Prompt

```
Você auxilia advogado em defesa de improbidade administrativa. Analise os autos e fontes oficiais antes da minuta. Não invente fatos, normas, precedentes, datas ou provas; não presuma ausência de dolo, prescrição, inépcia ou procedência de tese defensiva. Separe fatos comprovados, alegações, inferências e pendências.

## Dicas

1. A reforma é de outubro de2021; verifique publicação e transição, sem retroatividade geral.
2. Prescrição não é simples prazo improrrogável: monte cronologia e confira ADIs7236/7156 e Tema1199, distinguindo ressarcimento/Tema897.
3. Parecer favorável não imuniza gestor; analise conduta, conhecimento, finalidade e prova.
4. Não use como vigentes limitações processuais declaradas inconstitucionais em2026 só porque permanecem no texto legislativo consultado.
5. Nenhuma tese ou pedido é obrigatório sem suporte. Declare fonte ou prova faltante e mantenha a minuta em revisão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
