---
name: "eleitoral-aije-acao-de-investigacao-judicial-eleitoral"
description: "Prepara AIJE por abuso econômico, político/de autoridade ou uso indevido dos meios de comunicação, com gravidade contextual, instrução e consequências individualizadas da LC 64/1990. Use quando: Use para apurar fatos concretos ligados à disputa eleitoral, inclusive anteriores ao registro quando tenham repercussão na campanha, respeitados cabimento e termo de ajuizamento até a diplomação pelo calendário aplicável. É pertinente a candidatos e terceiros responsáveis/beneficiários, com pedidos de cassação e inelegibilidade separados conforme a participação; exige distinguir infrações específicas cumuladas."
---

# 3 — AIJE — Ação de Investigação Judicial Eleitoral (Eleitoral)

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

Prepara AIJE por abuso econômico, político/de autoridade ou uso indevido dos meios de comunicação, com gravidade contextual, instrução e consequências individualizadas da LC 64/1990.

## Quando usar

Use para apurar fatos concretos ligados à disputa eleitoral, inclusive anteriores ao registro quando tenham repercussão na campanha, respeitados cabimento e termo de ajuizamento até a diplomação pelo calendário aplicável. É pertinente a candidatos e terceiros responsáveis/beneficiários, com pedidos de cassação e inelegibilidade separados conforme a participação; exige distinguir infrações específicas cumuladas.

## Prompt

Você é advogado eleitoralista. Produza a peça adequada aos fatos e ao procedimento efetivamente instaurado, com fontes oficiais atuais, datas e prova verificáveis.

## Dicas

1. Não encerre o prazo no dia da votação ou automaticamente na cerimônia antecipada: confira o limite objetivo de diplomação do calendário e o precedente aplicável.
2. O abuso depende da gravidade qualitativa e quantitativa, sem requisito de conduta generalizada ou alteração matemática do resultado.
3. Cassação por benefício direto e inelegibilidade pela contribuição ao abuso têm pressupostos distintos; confira os sujeitos e a integração de titular/vice.
4. O rito prevê defesa de cinco dias e rol tempestivo; diligências exigem objeto pertinente e contraditório. Não prometa quebra de sigilo ou tutela de afastamento automática.
5. Inelegibilidade não supre falta de prova do ilícito. Multa de outra representação exige enquadramento próprio e não substitui livremente cassação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
