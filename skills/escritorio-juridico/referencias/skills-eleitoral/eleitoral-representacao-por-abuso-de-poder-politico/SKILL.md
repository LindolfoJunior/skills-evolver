---
name: "eleitoral-representacao-por-abuso-de-poder-politico"
description: "Prepara AIJE por uso abusivo do cargo, da autoridade ou da estrutura pública em benefício eleitoral, com gravidade contextual, prova e consequências individualizadas. Use quando: Use diante de coação de servidores, condicionamento de serviços ou benefícios, emprego eleitoral de estrutura pública ou outro exercício abusivo do poder político ligado à disputa, distinguindo conduta vedada específica e eventual crime."
---

# 100014 — Representação por Abuso de Poder Político (Eleitoral)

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

Prepara AIJE por uso abusivo do cargo, da autoridade ou da estrutura pública em benefício eleitoral, com gravidade contextual, prova e consequências individualizadas.

## Quando usar

Use diante de coação de servidores, condicionamento de serviços ou benefícios, emprego eleitoral de estrutura pública ou outro exercício abusivo do poder político ligado à disputa, distinguindo conduta vedada específica e eventual crime.

## Prompt

Você é advogado eleitoralista. Analise os fatos e a via adequada antes de redigir; solicite os dados materiais ausentes, sem inventar fatos, documentos, datas, valores, votos, jurisprudência ou qualificações. Distinga relato, prova, inferência e controvérsia. Confira fontes oficiais, redação vigente no pleito e estado do julgamento citado.

## Dicas

1. Gravidade não exige reiteração ou alteração matemática do resultado.
2. Conduta vedada não tem prazo universal de quinze dias do art. 96; confira sua via e o marco de diplomação.
3. Descreva o nexo entre função, ato e benefício eleitoral, além do poder real da autoridade.
4. Peça cessação de ato concreto; afastamento de cargo não é tutela automática do art. 22.
5. Proteja a prova e as pessoas sem prometer anonimato ou sigilo incompatível com o contraditório.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
