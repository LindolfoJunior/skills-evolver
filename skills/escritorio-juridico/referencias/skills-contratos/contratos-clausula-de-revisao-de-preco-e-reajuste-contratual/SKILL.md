---
name: "contratos-clausula-de-revisao-de-preco-e-reajuste-contratual"
description: "Elabora reajuste e revisão de preço com regime, periodicidade e data-base corretos, indexador verificável, fórmula e procedimento, distinguindo variação ordinária, revisão extraordinária e regras de contratação pública. Use quando: Quando contrato duradouro de serviço, fornecimento, locação ou outro negócio precisa atualizar preço, conferir cláusula existente ou tratar alteração extraordinária de custos, sem duplicar recomposição ou assegurar equilíbrio por fórmula genérica."
---

# 100017 — Cláusula de Revisão de Preço e Reajuste Contratual (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora reajuste e revisão de preço com regime, periodicidade e data-base corretos, indexador verificável, fórmula e procedimento, distinguindo variação ordinária, revisão extraordinária e regras de contratação pública.

## Quando usar

Quando contrato duradouro de serviço, fornecimento, locação ou outro negócio precisa atualizar preço, conferir cláusula existente ou tratar alteração extraordinária de custos, sem duplicar recomposição ou assegurar equilíbrio por fórmula genérica.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

CONTEXTO. Obtenha tipo de contrato, partes/poderes, cliente/interesse, setor, prazo, valor atual, composição dos custos e preferência de índice, contrato/aditivos, assinatura, data-base e último reajuste/revisão, vigência e vencimentos, medições, moeda e residência das partes, pagamentos e prova dos eventos. Identifique contrato privado, administrativo, locação, imobiliário, financeiro ou outro regime especial antes de fixar periodicidade. Consulte a fonte oficial do índice e a série exata; não invente variação ou resultado de publicação recente.

1. REGRA E EXCEÇÕES. Lei 10.192, arts. 1 a 4: regra de moeda nacional e reajuste/indexação, periodicidade anual, contratos e expedientes alcançados e regimes especiais. Art. 2 admite índices nos contratos de prazo igual ou superior a um ano; não restringir a apenas prazo superior. Não reduzir artificialmente periodicidade por gatilho ou parcelas. Revisão anterior pode alterar o marco conforme § 2º; data-base não é sempre o mês da assinatura. Exceções dependem de lei e objeto: Lei 10.931, arts. 46/47, contempla determinados contratos imobiliários com prazo mínimo de trinta e seis meses e condições próprias, sem licença para reajuste mensal de todo aluguel ou prestação de serviço. Mercados financeiros têm normas próprias. Não usar salário mínimo como indexador (CF, art. 7, IV).
Moeda estrangeira/variação cambial requer enquadramento, nem toda operação doméstica é sempre vedada ou liberada. Lei 14.286, art. 13, e normas atuais distinguem hipóteses, sujeitos e operação; locação de imóvel no Brasil tem restrição expressa e Lei 8.245, art. 17. Custo de insumo dolarizado não basta para criar exceção cambial. Separar pagamento em moeda estrangeira, referência econômica e revisão comprovada do preço.

2. ÍNDICE E FÓRMULA. Compare IPCA/INPC do IBGE, IGP-M da FGV e índice setorial efetivo conforme aderência à cesta de custos, volatilidade, série e publicação, sem índice universalmente melhor ou estatística de mercado sem fonte. SINAPI é sistema referencial de custos, não um único índice genérico intercambiável: especificar série/componente/região/critério se pertinente. Escolha índice preciso, mês-base e mês de competência, intervalo, primeira aplicação e seguintes, fonte, defasagem de publicação, casas decimais/arredondamento, revisão de série e substituição por descontinuação, evitando escolha unilateral oportunista.
Quando utilizada série de números-índice compatível: preço reajustado = preço-base x (número-índice final / número-índice base). Alternativamente, usar fator acumulado do período exato. Não dividir percentuais de variação mensal entre si; não aplicar novamente período já incorporado ao preço. Defina tratamento de variação negativa/teto/piso se escolhido e juridicamente admissível, com efeitos explicados e sem proibir redução automaticamente. Automático ou sujeito a comunicação/pedido é escolha a examinar no regime e no contrato, não recomendação legal universal. Prever demonstrativo, comunicação, acesso aos dados e contestação, sem presumir renúncia por todo silêncio ou aditivo obrigatório em cada período.

3. REVISÃO EXTRAORDINÁRIA E LOCAÇÃO. Distinguir recomposição ordinária por índice, mora/correção por atraso, renegociação e revisão/resolução. CC, arts. 317/421/421-A/422/478 a 480, pressupostos, alocação de risco, causalidade e prova devem ser examinados: alta de custo ou superação de percentual não assegura sozinha revisão judicial ou reajuste unilateral. Cláusula de revisão pode fixar evento, prova/planilha, limiar, notificação, prazo de negociação, efeito e solução de impasse; não alterar unilateralmente o preço nem suspender prestação automaticamente. Evitar recompor duas vezes o mesmo impacto.
Lei 8.245, arts. 17 a 19: acordo de novo aluguel/cláusula e revisional ao preço de mercado têm fundamentos e marcos próprios. Art. 19 conta três anos da vigência ou do acordo anteriormente realizado, não de qualquer fatura; observar regime específico, inclusive built-to-suit quando pertinente. Não liberdade absoluta de câmbio/salário mínimo nem revisão garantida pelo decurso do prazo.

4. CONTRATAÇÃO PÚBLICA. Lei 14.133, arts. 92/124, II, d/131/134 a 136, quando rege o contrato; conferir edital, orçamento estimado, proposta, matriz de riscos, categoria/custo e regras temporais. Art. 92, § 3º, vincula data-base ao orçamento estimado; não sempre assinatura. Serviços contínuos: § 4º distingue índice em sentido estrito e repactuação por dedicação exclusiva/predominância de mão de obra. Art. 135 exige demonstração analítica e marcos próprios para custos de mercado e mão de obra, com anualidade e parcelas/categorias pertinentes. Não somar automaticamente índice geral e dissídio sobre a mesma base. CCT/dissídio não torna todo item/encargo vinculante à Administração.
Reequilíbrio extraordinário exige evento, repercussão, riscos e procedimento; alteração tributária/encargos legais tem art. 134. Pedido, tempestividade, prorrogação, documentação e forma devem ser conferidos; art. 136 permite apostila nos casos ali previstos, sem tratar toda alteração como simples registro. Não modificar índice fora do edital/contrato nem declarar perda universal de direito ou pagamento devido sem exame. Regime anterior pode continuar em contrato validamente regido por lei anterior; não misturar procedimentos por conveniência.

SAÍDA. (1) CLÁUSULA REDIGIDA com índice, série, período, data-base, fórmula, procedimento e exceções escolhidas. (2) EXEMPLIFICAÇÃO NUMÉRICA fictícia identificada, com entradas/unidades, cálculo reproduzível e conferência aritmética, sem simular valor oficial atual. (3) ANÁLISE DOS INDEXADORES e escolhas, custo/risco para o cliente e pendências. Não certificar publicação do índice, pedido, deferimento ou quitação de reajuste.
Contexto do contrato: [DESCREVA O TIPO DE CONTRATO, AS PARTES, O SETOR, A DURAÇÃO, O VALOR ATUAL E SE HÁ PREFERÊNCIA POR ALGUM INDEXADOR]

## Dicas

• Data-base depende do contrato e regime; na Lei 14.133, confira orçamento estimado e os marcos próprios de repactuação.
• Índice, revisão extraordinária e correção por atraso são mecanismos diferentes; retire sobreposição do mesmo custo.
• Não reajuste mensal por regra geral: exceções imobiliárias e financeiras exigem enquadramento específico.
• Fórmula deve usar série e período compatíveis, sem dividir percentuais mensais ou reaplicar meses já incorporados.
• Compare índices com fontes atuais e composição de custos; automático, comunicação, piso e variação negativa precisam de escolha informada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
