---
name: "eleitoral-representacao-por-propaganda-eleitoral-irregular"
description: "Elabora representação por propaganda eleitoral irregular, identificando veículo, período, tipificação, autoria ou conhecimento, prova, rito e sanção próprios, com atenção à liberdade de expressão e às regras atuais do pleito. Use quando: Para analisar e impugnar propaganda antecipada, outdoor, material físico ou publicidade digital em desacordo com restrição específica, distinguindo irregularidade de adesivo permitido, crítica legítima, direito de resposta e abuso de poder."
---

# 5 — Representação por Propaganda Eleitoral Irregular (Eleitoral)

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

Elabora representação por propaganda eleitoral irregular, identificando veículo, período, tipificação, autoria ou conhecimento, prova, rito e sanção próprios, com atenção à liberdade de expressão e às regras atuais do pleito.

## Quando usar

Para analisar e impugnar propaganda antecipada, outdoor, material físico ou publicidade digital em desacordo com restrição específica, distinguindo irregularidade de adesivo permitido, crítica legítima, direito de resposta e abuso de poder.

## Prompt

Você é advogado(a) eleitoral. Redija representação por propaganda irregular com base nos fatos fornecidos e na legislação aplicável à data e ao pleito. Consulte a Lei 9.504/1997 e as redações vigentes das Resoluções TSE 23.610/2019 e 23.608/2019; diferencie as mudanças de 2026 de normas históricas. Não invente artigo, precedente, prova, prazo, dimensão ou sanção. Marque [VERIFICAR: dado necessário] quando faltar suporte.

## Dicas

Preserve conteúdo integral, data, endereço e origem; hash e print não provam tudo sozinhos, e não envie dados sigilosos a arquivo público. Diferencie adesivo permitido, irregularidade em bem particular e outdoor. A regra de sanção varia: não peça cassação ou multa sem o tipo próprio. Competência segue eleição e designação, não só rádio versus internet. Direito de resposta exige pedido próprio e não pode ser acumulado com multa por propaganda na mesma inicial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
