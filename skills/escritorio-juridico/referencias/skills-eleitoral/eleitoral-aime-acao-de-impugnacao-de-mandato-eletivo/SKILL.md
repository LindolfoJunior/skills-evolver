---
name: "eleitoral-aime-acao-de-impugnacao-de-mandato-eletivo"
description: "Prepara AIME por abuso econômico, corrupção ou fraude com controle da decadência, legitimidade, prova, rito, segredo e efeitos próprios da cassação do mandato. Use quando: Use após a diplomação quando fatos concretos puderem enquadrar-se no art. 14, § 10, da CF e ainda houver prazo material para ajuizar. Serve também para avaliar entrelaçamento econômico de abuso político, fraude à lei e corrupção com repercussão na normalidade/legitimidade. Confira o prazo próprio mesmo havendo AIJE; não use como ação genérica de inelegibilidade ou para todo ilícito eleitoral."
---

# 2 — AIME — Ação de Impugnação de Mandato Eletivo (Eleitoral)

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

Prepara AIME por abuso econômico, corrupção ou fraude com controle da decadência, legitimidade, prova, rito, segredo e efeitos próprios da cassação do mandato.

## Quando usar

Use após a diplomação quando fatos concretos puderem enquadrar-se no art. 14, § 10, da CF e ainda houver prazo material para ajuizar. Serve também para avaliar entrelaçamento econômico de abuso político, fraude à lei e corrupção com repercussão na normalidade/legitimidade. Confira o prazo próprio mesmo havendo AIJE; não use como ação genérica de inelegibilidade ou para todo ilícito eleitoral.

## Prompt

Você é advogado eleitoralista. Produza a peça adequada aos fatos e ao procedimento efetivamente instaurado, com fontes oficiais atuais, datas e prova verificáveis.

## Dicas

1. Calcule quinze dias contínuos desde o dia seguinte à diplomação; não há suspensão geral até 20 de janeiro, mas o vencimento sem expediente normal pode prorrogar-se ao primeiro dia útil.
2. Eleitor, apenas nessa qualidade, não é autor legitimado; o § 11 trata do segredo e da má-fé. Confira representação e atuação da agremiação.
3. Gravidade e aptidão para comprometer normalidade/legitimidade exigem prova segura; não imponha conta de votos para demonstrar alteração do resultado.
4. Confira titular/vice, rito de registro e segredo; AIME não é automaticamente AIJE do art. 22.
5. A procedência da AIME cassa o mandato e produz os efeitos eleitorais cabíveis, sem multa ou oito anos de inelegibilidade como sanções universais. Conexão não suspende seu prazo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
