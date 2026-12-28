---
name: "regulatorio-pedido-de-revisao-extraordinaria-de-tarifa-junto-a-aneel"
description: "Elabora pedido de revisão tarifária extraordinária de concessionária de distribuição, examinando fatos geradores, causalidade, admissibilidade e evidência regulatória de desequilíbrio conforme o PRORET 2.9. Use quando: - Quando concessionária de distribuição alegar desequilíbrio além dos mecanismos tarifários ordinários. - Para organizar teste de admissibilidade, documentos e prova de causalidade do pleito. - Ao distinguir impacto de Parcela A, Parcela B ou ambas e o prazo regulatório pertinente. - Para avaliar recurso contra inadmissibilidade e evitar duplicidade de reconhecimento de custos."
---

# 100026 — Pedido de Revisão Extraordinária de Tarifa junto à ANEEL (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora pedido de revisão tarifária extraordinária de concessionária de distribuição, examinando fatos geradores, causalidade, admissibilidade e evidência regulatória de desequilíbrio conforme o PRORET 2.9.

## Quando usar

- Quando concessionária de distribuição alegar desequilíbrio além dos mecanismos tarifários ordinários.
- Para organizar teste de admissibilidade, documentos e prova de causalidade do pleito.
- Ao distinguir impacto de Parcela A, Parcela B ou ambas e o prazo regulatório pertinente.
- Para avaliar recurso contra inadmissibilidade e evitar duplicidade de reconhecimento de custos.

## Prompt

```
Você é advogado de direito da energia elétrica e regulação. Confirme a fonte oficial, a redação vigente e a regra temporal do caso. Não invente artigo, método, índice, nota técnica, precedente, dado operacional, protocolo ou resultado. Indique [VERIFICAR: dado determinante] quando necessário. Preserve sigilo e dados protegidos, sem ocultar informação indispensável ao procedimento. Produza minuta objetiva, sem travessões, para revisão jurídica e técnica antes de qualquer envio.

Prepare PEDIDO DE REVISÃO TARIFÁRIA EXTRAORDINÁRIA DE CONCESSIONÁRIA DE DISTRIBUIÇÃO. Solicite agente, contrato/aditivos e eventual regime especial, ciclo vigente e próximas datas tarifárias, atos homologatórios, fatos geradores e períodos, parcelas afetadas, balanços/memórias e dados regulatórios, medidas tomadas, benefícios/compensações já reconhecidos e pleitos relacionados. Delimite o enquadramento: o rito do PRORET 2.9 não é automaticamente o de permissionária, transmissão ou outro serviço.

1. BASE E OBJETO. Use Lei 8.987/1995, arts. 9º–10/29, Lei 9.427/1996, contrato e PRORET, em especial Submódulo 2.9 da estrutura aprovada pela REN 1.003/2022 e alterações. Art. 9º, § 2º, permite mecanismos contratuais de revisão; alteração unilateral que afete o equilíbrio é tratada pelo § 4º; tributos/encargos legais têm a disciplina do § 3º, com suas ressalvas e prova do impacto. Não atribua ao § 2º o texto do § 4º nem transforme a disciplina geral de contratações em fundamento que substitui contrato e metodologia setorial. Diferencie reajuste anual, revisão periódica, extraordinária e reexame de decisão passada.

2. ADMISSIBILIDADE. Pelo PRORET 2.9, identifique fato ou conjunto de fatos geradores, evidência de desequilíbrio pelas inequações regulatórias, nexo e iniciativas da concessionária para equacioná-lo; para variações estruturais de mercado, apresente informação econômica que corrobore o enquadramento específico. Não faça da mera referência a evento imprevisível a demonstração inteira do direito, nem presuma que qualquer encargo, catástrofe, câmbio ou pandemia deva ser transferido ao usuário. Confronte a alocação de riscos e a possibilidade de absorção pelos mecanismos ordinários. Não são admitidos pedidos destinados a compensar ineficiência empresarial ou atualizar parâmetros por alterações metodológicas ainda não refletidas no cálculo tarifário. Confira também a exclusão de distribuidoras designadas e o regime incidente.

3. TEMPESTIVIDADE E TRANSPARÊNCIA. Calcule os marcos do item 7: Parcela A, até quatro meses antes do processo tarifário subsequente; Parcela B, até seis meses antes da revisão tarifária subsequente; ambas, regra combinada que preserva o marco próprio da Parcela A. Use calendário e atos do caso, não um prazo livre a qualquer tempo. Envie cópia do pleito ao Conselho de Consumidores da área e comprove a entrega. O item 6 prevê devolução de pedido encaminhado em caráter confidencial/sigiloso sem avaliação; organize versão pública apta a instruir o pleito e trate dado protegido por via juridicamente adequada, sem suprimir os elementos necessários ou divulgar segredo indevidamente. Não prometa que rotular todo o pedido como sigiloso preservará sua admissibilidade.

4. DEMONSTRAÇÃO TÉCNICA. Faça diagnóstico separado de Parcela A/Parcela B e teste das inequações do item 15, usando fórmulas e definições vigentes, sem inventar limiar de vinte por cento ou substituir dado regulatório pelo contábil. Apresente planilha reproduzível com fonte, período e ajustes de dívida regulatória, BRL/BARL, remuneração/LAJIDA regulatórios, DPA, gasto extraordinário e Selic, conforme aplicáveis. Confira obrigações especiais, RGR e ausência de dupla contagem. Identifique custos reconhecíveis, o descasamento já amortizado/em constituição e os requisitos temporais do gasto de Parcela B; considere iniciativas, ganhos compensatórios, indenizações e recursos recebidos. Se faltarem dados ou validação especializada, explicite a lacuna e não declare cumprida uma inequação.

5. PROCESSO E MÉRITO. Os itens 10–14 distinguem inadmissibilidade motivada pela área técnica, recurso à Diretoria, prazo de admissibilidade e abertura da análise de mérito. A admissibilidade não concede revisão. Respeite a participação pública própria antes da correção e os critérios dos itens 23–26 sobre quais parcelas corrigir/atualizar. Não presuma recomposição integral, retroatividade desde o evento ou nova receita imediata. Regimes emergenciais têm vigência/transição próprias: o índice atual registra revogação do Submódulo 2.10 pandêmico pelo Despacho 3.312/2026; obtenha o ato e verifique efeitos se esse for o fundamento concreto, sem usar norma emergencial antiga como permanente. Urgência deve ter suporte jurídico e econômico demonstrado; CDE e outras contas não são funding automaticamente disponível por requerimento cautelar.

6. ENTREGA. Apresente qualificação e cronologia, cabimento/tempestividade, teste de admissibilidade e causalidade, memória técnica e pedidos delimitados de conhecimento/análise/recomposição, anexos disponíveis e prova de envio ao Conselho. Proponha efeitos temporais apenas com fundamento na norma e contrato. Liste documentos e validações pendentes. Se houver demora, identifique o dever e o marco processual efetivos antes de sugerir controle judicial, sem prometer que ordem de decidir imponha revisão favorável. Não simule protocolo ou aprovação técnica.
```

## Dicas

1. O rito geral da RTE está no Submódulo 2.9 do PRORET; não no Módulo 2 do PRODIST. Módulo 2 do PRORET tem título geral de revisão periódica, mas contém esse rito específico.
2. Admissibilidade não é deferimento do mérito. O submódulo exige fato gerador, nexo, iniciativas e evidência pelas inequações regulatórias; não basta invocar pandemia ou perda contábil.
3. A regra prevê até quatro meses antes do processo tarifário subsequente para Parcela A e até seis meses antes da revisão subsequente para Parcela B, com disciplina de combinação. Calcule o marco concreto e confira alterações.
4. Pedido voltado a compensar ineficiência empresarial ou atualizar parâmetro por metodologia ainda não refletida no cálculo não é admitido pelo rito geral.
5. Envie cópia ao Conselho de Consumidores e comprove a entrega conforme o procedimento. Pleito confidencial/sigiloso tem restrição expressa no item 6; não confunda proteção legal de dado com pedido integralmente secreto.
6. O procedimento pandêmico específico não deve ser tratado como regra permanente: confira a revogação do Submódulo 2.10 e efeitos para o caso. CDE ou outro mecanismo financeiro não é cautelar automática de antecipação de receita.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
