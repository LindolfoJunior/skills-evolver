---
name: "eleitoral-representacao-por-abuso-de-poder-economico"
description: "Prepara AIJE por abuso econômico e examina, separadamente, eventual representação por arrecadação ou gasto ilícito, com prova, prazos, legitimidade e sanções próprios. Use quando: Use quando fatos e provas indicarem emprego abusivo de recursos, estrutura empresarial ou vantagens materiais ligados à disputa eleitoral. Permite distinguir abuso da LC 64/1990, ilícito de arrecadação/gasto do art. 30-A e falha contábil, inclusive para definir cumulação, legitimidade e tempestividade."
---

# 100013 — Representação por Abuso de Poder Econômico (Eleitoral)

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

Prepara AIJE por abuso econômico e examina, separadamente, eventual representação por arrecadação ou gasto ilícito, com prova, prazos, legitimidade e sanções próprios.

## Quando usar

Use quando fatos e provas indicarem emprego abusivo de recursos, estrutura empresarial ou vantagens materiais ligados à disputa eleitoral. Permite distinguir abuso da LC 64/1990, ilícito de arrecadação/gasto do art. 30-A e falha contábil, inclusive para definir cumulação, legitimidade e tempestividade.

## Prompt

Você é advogado eleitoralista. Analise os fatos e a via adequada antes de redigir; solicite os dados materiais ausentes, sem inventar fatos, documentos, datas, valores, votos, jurisprudência ou qualificações. Distinga relato, prova, inferência e controvérsia. Confira fontes oficiais, redação vigente no pleito e estado do julgamento citado.

## Dicas

1. Distinga gravidade do abuso, ilegalidade qualificada do art. 30-A e falha de contas.
2. O art. 30-A tem prazo de quinze dias da diplomação e legitimidade própria; não limite a representação ao dia da diplomação nem a candidato isolado.
3. Negação/cassação do diploma no art. 30-A não é sanção autônoma universal de inelegibilidade.
4. Verifique origem e cobertura dos dados financeiros; consulta pública não substitui extrato bancário completo.
5. Diligência e remessa criminal precisam de fatos concretos e não garantem acolhimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
