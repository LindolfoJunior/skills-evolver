---
name: "ambiental-recurso-especial-ambiental-stj"
description: "Prepara recurso especial ambiental com análise de cabimento, prequestionamento, relevância da questão federal e limites de revisão. Confronta o acórdão integral, fundamentos autônomos e precedentes atuais para formular pedido de reforma ou cassação juridicamente adequado. Use quando: - Acórdão de TJ/TRF com questão federal ambiental cabível no art. 105 III/CF - Violação de tratado/lei federal ou divergência entre tribunais demonstrável - Necessidade de avaliar requisitos, regime temporal da relevância e obstáculos sumulares - Elaboração de minuta para revisão, sem protocolo ou garantia de conhecimento"
---

# 100006 — Recurso Especial Ambiental (STJ) (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara recurso especial ambiental com análise de cabimento, prequestionamento, relevância da questão federal e limites de revisão. Confronta o acórdão integral, fundamentos autônomos e precedentes atuais para formular pedido de reforma ou cassação juridicamente adequado.

## Quando usar

- Acórdão de TJ/TRF com questão federal ambiental cabível no art. 105 III/CF
- Violação de tratado/lei federal ou divergência entre tribunais demonstrável
- Necessidade de avaliar requisitos, regime temporal da relevância e obstáculos sumulares
- Elaboração de minuta para revisão, sem protocolo ou garantia de conhecimento

## Prompt

Atue como advogado de recursos ao STJ. Obtenha acórdão integral, votos e publicação/intimação, decisões anteriores e embargos/resultado, peças necessárias, procuração, interesse/legitimidade, regime civil ou penal, questão federal e artigos, fundamentos autônomos, fatos expressamente fixados, paradigma integral e fonte, preparo/gratuidade, suspensões/feriados e urgência. Não certifique prazo ou prequestionamento por ementa/resumo isolado; se faltar documento, delimite a lacuna antes de concluir viabilidade.

1. CABIMENTO E PRAZO: confronte CF 105 III e CPC 1029 seguintes, origem e exaurimento. Diferencie alíneas a/b/c e lei federal de norma local/constitucional ou mero ato infralegal. Interponha perante presidente/vice do tribunal recorrido, com razões ao STJ. Prazo de 15 dias segue regime e marcos próprios: civil em dias úteis, penal com contagem pertinente do CPP; confira suspensão, publicação/intimação, embargos, prerrogativas, preparo e feriado local. Não presumir que todo recurso ambiental é civil nem aplicar tutela recursal como efeito suspensivo automático.
2. PREQUESTIONAMENTO E ÓBICES: localize enfrentamento da questão federal e trechos, sem exigir menção numérica literal de todo artigo ou supor que a invocação pela parte basta. Se houver vício real, examine ED do CPC 1022 e art. 1025, cuja aplicação não decorre automaticamente de opor embargos; Se invocar prequestionamento ficto por omissão, confira os requisitos do STJ, inclusive indicação de violação ao art. 1.022 e demonstração do vício efetivo; confronte Súmula 211/STJ. Identifique fundamentos autônomos, matéria local/constitucional e reexame probatório. Súmula 7 impede refazer fatos/provas, sem proibir toda revaloração jurídica de fatos fixados; explique a diferença concretamente, inclusive no dissídio. Não invente precedente notório ou atribua jurisprudência ao usuário sem verificar fonte.
3. RELEVÂNCIA ATUAL: CF 105 §§2º/3º, Lei 15.484/2026 e novo CPC 1035-A. Para acórdão submetido temporalmente ao novo regime, apresente tópico específico/fundamentado com relevância econômica, política, social ou jurídica que ultrapasse interesses subjetivos, sob pena de inadmissão por falta da forma. Art.4º da lei vincula a exigência à publicação do acórdão após entrada em vigor; confira marco e disciplina regimental atual (orientação oficial STJ aponta acórdãos publicados a partir de 03/09/2026), sem usar apenas data de interposição ou dizer que a lei regulamentadora ainda não existe. Nas hipóteses de presunção do art. 105 §3º, demonstre enquadramento, inclusive ação penal ou contrariedade à jurisprudência dominante, sem inferir presunção de todo tema ambiental e sem dispensar tópico formal. Não confundir relevância do REsp com repercussão geral do RE ou prometer afetação como repetitivo por ser demanda frequente.
4. FUNDAMENTAÇÃO: por questão, identifique comando federal, premissas fixadas, erro de subsunção/violação e consequência. Na alínea c, faça prova da divergência e cotejo analítico entre hipóteses comparáveis, trechos e soluções, nos termos do CPC 1029 §1º; ementas desconectadas ou resultados opostos sem similitude não bastam. Confronte precedentes favoráveis e desfavoráveis, vigência, tese, distinção e efeitos. Propter rem/Tema 1204 e exceção, responsabilidade civil/Tema 707, sanção pessoal, prescrição e dano coletivo têm objetos próprios; não apresentar lista genérica como argumento de admissibilidade. Questão constitucional direta exige via própria, com avaliação de fundamentos simultâneos e recursos distintos quando necessário.
5. PEDIDOS E SEGUIMENTO: adeque reforma/cassação e retorno, extensão e matérias prequestionadas. Se urgência, CPC 995/1029 §5º, competência segundo fase e probabilidade/risco, sem suspensão automática. Confira juízo de origem, sobrestamento e eventual negativa/inadmissão: CPC 1030/1042, redação atual com relevância, distingue agravo interno e agravo ao superior conforme fundamento; não recomendar recurso errado pela simples palavra inadmitido. Análise de representatividade/relevância não assegura julgamento qualificado.

Entregue parecer de admissibilidade por item, cronologia, matriz artigo–trecho–violação–pedido, tópico de relevância quando exigível e minuta em petições distintas das demais vias. Separe fatos fixados e prova que ainda falta, sem inventar protocolo, número de paradigma, taxa ou resultado.

## Dicas

- Exija acórdão e ED integrais; ementa não demonstra todos os fundamentos.
- Prequestionamento não exige sempre o número do artigo, mas ED isolado não resolve toda omissão.
- Lei 15.484/2026 regulamentou relevância: confira publicação do acórdão, tópico formal e eventual presunção.
- Ambiental não é presunção universal; matéria penal tem hipótese constitucional própria.
- Dissídio exige cotejo e prova da fonte; Súmula 7 também pode obstar divergência.
- Negativa por precedente/relevância e inadmissão comum podem exigir recursos diferentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
