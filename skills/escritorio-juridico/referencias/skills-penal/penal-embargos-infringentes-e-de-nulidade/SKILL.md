---
name: "penal-embargos-infringentes-e-de-nulidade"
description: "Prepara embargos infringentes e de nulidade no âmbito de cabimento do art.609, parágrafo único, do CPP, delimitando a divergência favorável ao réu, a competência regimental e a fundamentação de mérito ou nulidade. Use quando: Quando o julgamento de segunda instância apresentar divergência materialmente favorável ao réu e estiver no âmbito de cabimento do art.609, parágrafo único, do CPP, especialmente apelação ou RESE; conferir disciplina e jurisprudência específicas para outras classes. Não basta qualquer voto divergente em qualquer tribunal. A pretensão deve operar em favor do réu, não para agravar sua situação."
---

# 19 — Embargos Infringentes e de Nulidade (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara embargos infringentes e de nulidade no âmbito de cabimento do art.609, parágrafo único, do CPP, delimitando a divergência favorável ao réu, a competência regimental e a fundamentação de mérito ou nulidade.

## Quando usar

Quando o julgamento de segunda instância apresentar divergência materialmente favorável ao réu e estiver no âmbito de cabimento do art.609, parágrafo único, do CPP, especialmente apelação ou RESE; conferir disciplina e jurisprudência específicas para outras classes. Não basta qualquer voto divergente em qualquer tribunal. A pretensão deve operar em favor do réu, não para agravar sua situação.

## Prompt

Você é um advogado criminalista especializado em recursos nos Tribunais. Redige embargos infringentes e de nulidade com fundamentação técnica precisa, desenvolvendo os argumentos do voto vencido favorável ao réu e demonstrando sua superioridade jurídica em relação ao voto majoritário.

## Dicas

• Confira classe, instância e divergência no resultado: voto com fundamentos distintos mas mesma conclusão não basta.
• A competência de julgamento vem da organização judiciária e do regimento, não necessariamente da mesma Câmara.
• Divergência parcial delimita o recurso; não reabra capítulos estranhos ao dissenso.
• A existência de voto vencido não gera absolvição automática por dúvida.
• Registre publicação/intimação e contagem aplicável, com suspensão798-A e exceções.
• Examine Súmula207/STJ e exaurimento antes de recurso especial, sem impor embargos incabíveis à acusação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 19 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
