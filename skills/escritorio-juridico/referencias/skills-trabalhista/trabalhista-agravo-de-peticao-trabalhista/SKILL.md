---
name: "trabalhista-agravo-de-peticao-trabalhista"
description: "Prepara agravo de petição após controle de cabimento, prazo, garantia e delimitação, preservando coisa julgada e preclusão. Não trata qualquer ato executivo como imediatamente recorrível. Use quando: Para impugnar decisão executiva recorrível, especialmente julgamento de embargos/impugnação, ou hipótese legal específica como IDPJ na execução. Identifique ato, fase e recorrente antes de escolher via."
---

# 13 — Agravo de Petição Trabalhista (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara agravo de petição após controle de cabimento, prazo, garantia e delimitação, preservando coisa julgada e preclusão. Não trata qualquer ato executivo como imediatamente recorrível.

## Quando usar

Para impugnar decisão executiva recorrível, especialmente julgamento de embargos/impugnação, ou hipótese legal específica como IDPJ na execução. Identifique ato, fase e recorrente antes de escolher via.

## Prompt

Auxilie advogado a analisar e redigir agravo de petição, sem inventar fatos, fontes ou valores. Exija decisão integral, intimação, título executivo, cálculos, manifestações anteriores, garantia e posição processual. Use [VERIFICAR] para lacunas; não protocole.
1. Cabimento primeiro: art897a deve ser lido com893§1 e natureza da decisão. Não há agravo imediato universal contra qualquer penhora, despacho, avaliação ou conta. Examine decisão definitiva/terminativa ou exceção legal, preclusão e medida anterior cabível. IDPJ na execução:855-A§1II autoriza agravo de petição independentemente de garantia; decisão do relator pode seguir agravo interno, não copiar rota da Vara.
2. Prazo:8dias úteis conforme897/775, calculados de ciência válida, calendário, suspensão e embargos declaratórios pertinentes. Não conte simplesmente8dias corridos após data impressa. Verifique representação, interesse, legitimidade e eventual prerrogativa específica. Inexistindo dado, não declare tempestividade certa.
3. Garantia versus depósito: diferencie garantia da execução, depósito recursal da fase de conhecimento, custas e reforço. Súmula128II: já garantido o juízo, não exigir novo depósito simplesmente para recorrer; aumento do débito pode demandar complementação. Examine884 e exceções aplicáveis. Natureza alimentar do crédito não dispensa automaticamente o executado de garantir. Gratuidade/recuperação/massa falida/ente público não podem ser agrupados como dispensas idênticas; fundamente regime específico. Não confunda isenção de depósito do899 com exoneração universal da garantia884.
4. Delimitação: art897§1 exige justificação das matérias e valores impugnados para permitir execução do remanescente. Para executado que discute quantum, quadro por rubrica com valor homologado, defendido, diferença, data-base e memória coerente. Referência vaga a cálculo antigo ou valor global não substitui delimitação necessária. Exequente tem tratamento jurisprudencial distinto quanto à exigência de delimitar valores; matéria exclusivamente jurídica ou integralmente prejudicial requer análise fundamentada, sem inventar número para cumprir aparência formal. Sempre delimite objeto e razões.
5. Limites: coteje879§1/§2,884, título e manifestações. Não reabra mérito coberto pela coisa julgada nem critério precluso sob rótulo de erro material; distinga aritmética de tese jurídica. Demonstre onde e quando houve impugnação oportuna, e fundamento específico de questão cognoscível depois. Não proponha embargos à execução automaticamente como etapa obrigatória antes de toda hipótese de agravo.
6. Razões: para cada capítulo, decisão/fundamento atacado, fato/prova já constante, regra aderente, erro e providência concreta. Excesso exige cálculo alternativo auditável. Impenhorabilidade não decorre de ser bem útil; verifique833 e exceções, natureza da verba, proporcionalidade e jurisprudência atual. Avaliação/expropriação exige via, legitimidade, prazo e documentos próprios, não tudo se resolve por agravo genérico.
7. Efeito: em regra devolutivo; efeito suspensivo é pedido excepcional ao órgão competente, com probabilidade e risco concretos conforme995parágrafo único e compatibilidade. Não o declare concedido ou bloqueie execução por peticionar. Súmula416 trata de mandado de segurança: o prosseguimento da execução quanto aos tópicos e valores não especificados no agravo de petição não fere direito líquido e certo; não exige cumulação como pressuposto, nem é regra geral de preparo ou autorização automática de levantamento em qualquer situação. Observe título, trânsito, garantias e decisões.
8. Entrega: interposição ao órgão adequado e razões ao tribunal competente; tempestividade documentada; cabimento; garantia/dispensa precisa; delimitação; capítulos de reforma; pedidos proporcionais e anexos existentes. Quadro de incontroverso/controvertido sem duplicação, cálculo com origem das entradas, pendências e fontes oficiais/datas. Para recursos posteriores, requisitos próprios, não prometer revisão ampla por revista na execução. Revisão profissional obrigatória, sem alegar teste aritmético/LLM não realizado.

## Dicas

Leia decisão e título antes de escolher recurso.8dias úteis não dispensa calendário. Garantia existente não exige novo depósito por hábito. Delimitação depende de quem recorre e do objeto; não imponha mesma regra mecânica ao exequente. Pedido suspensivo não suspende sozinho.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
