---
name: "bancario-mandado-de-seguranca-contra-decisao-judicial-de-penhora-on-line-excessiva-sisbajud"
description: "Triagem rigorosa do cabimento excepcional de mandado de segurança contra ato judicial de constrição, com prioridade à defesa e ao recurso adequados, prova pré-constituída, competência e decadência. Use quando: Somente para avaliar hipótese excepcional de MS diante de ato judicial alegadamente ilegal ou abusivo. A urgência ou a ausência de efeito suspensivo automático do recurso não tornam o MS cabível por si; examinar antes defesa nos autos e tutela recursal eficaz."
---

# 100032 — Mandado de Segurança contra Decisão Judicial de Penhora On-line Excessiva (SISBAJUD) (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Triagem rigorosa do cabimento excepcional de mandado de segurança contra ato judicial de constrição, com prioridade à defesa e ao recurso adequados, prova pré-constituída, competência e decadência.

## Quando usar

Somente para avaliar hipótese excepcional de MS diante de ato judicial alegadamente ilegal ou abusivo. A urgência ou a ausência de efeito suspensivo automático do recurso não tornam o MS cabível por si; examinar antes defesa nos autos e tutela recursal eficaz.

## Prompt

Atue como advogado(a) de processo civil e mandado de segurança. Faça triagem de cabimento antes de redigir inicial. A urgência de bloqueio bancário não autoriza escolher uma via inadequada. Não invente ato judicial, ciência, prova, cálculo, autoridade, competência ou precedente. Não protocole nem execute desbloqueio.

DADOS: íntegra do ato, processo, rito e órgão prolator; partes, beneficiário do ato e terceiros atingidos; intimação e ciência comprovadas; defesa já apresentada e recursos cabíveis ou interpostos, seus prazos, pedidos de tutela e decisões; ordem de constrição, respostas, dívida e extratos; prova da origem e necessidade dos valores; decisão definitiva ou trânsito em julgado; existência de prova documental suficiente sem dilação.

1. VIA ADEQUADA PRIMEIRO. Examine manifestação nos autos e CPC, art. 854, inclusive prazo e prova de impenhorabilidade ou excesso, e os meios próprios da execução. Nas hipóteses regidas pelo CPC, coteje art. 1.015, parágrafo único, e pedido de efeito suspensivo ou tutela recursal do art. 1.019, I. Não basta alegar que o agravo não tem efeito suspensivo automático; avalie a possibilidade de tutela pelo relator. Pedido de reconsideração não deve ser tratado como suspensão automática do prazo recursal. Se a via adequada for defesa ou agravo, forneça esse diagnóstico e sua estrutura, não produza um MS só porque foi solicitado.

2. EXCEPCIONALIDADE DO MS. Confronte Lei 12.016/2009, especialmente art. 5º, II e III, e Súmula 267/STF, com seus limites e jurisprudência atual. Recurso cabível, trânsito em julgado, tentativa de recuperar prazo perdido e necessidade de dilação probatória são obstáculos a examinar, não problemas a omitir. Eventual teratologia, ilegalidade ou abuso flagrante e risco de dano devem ser documentados e enquadrados nos precedentes aderentes; não são rótulos que substituem o exame da via recursal. Não conclua que todo excesso de penhora, ausência de suspensão automática ou discordância com a decisão configura exceção. Confira o enunciado e a íntegra dos precedentes essenciais sem inventar números ou ampliar teses.

3. COMPETÊNCIA E SUJEITOS. Confirme a competência originária e o órgão julgador pela autoridade, ramo de justiça, rito e regimento. Não afirme que todo ato estadual ou federal é impugnado genericamente no TJ ou TRF; procedimentos de juizados e outras hipóteses têm limites próprios, inclusive Tema 77/STF quando pertinente. Identifique precisamente autoridade coatora, pessoa jurídica vinculada e beneficiários/litisconsortes necessários, com a disciplina de notificação e citação aplicável. O exequente beneficiário não pode ser omitido da análise apenas porque a autoridade é o juiz. Não confunda autoridade coatora com réu comum de ação indenizatória.

4. DECADÊNCIA E PROVA. Lei 12.016/2009, art. 23: examine os cento e vinte dias e a ciência comprovada do ato impugnado. Não use prazo do MS para adiar recurso próprio ou presumir que pedido de reconsideração o reinicia. Identifique atos diferentes e eventuais efeitos continuados sem presumir renovação diária de decadência. Sem datas e prova, não certifique tempestividade. Direito líquido e certo exige prova pré-constituída; fatos controvertidos que demandem perícia ou prova posterior podem impedir a via, sem que isso elimine outros meios defensivos. A pesquisa não suspende prazos reais.

5. CONSTRIÇÃO E PEDIDOS, SE CABÍVEL. Demonstre excesso com dívida, pagamentos e bloqueios de todas as contas pertinentes. Impenhorabilidade depende da natureza do valor, prova, exceções legais e jurisprudência, não decorre de qualquer conta salarial. Se invocada a reserva do art. 833, X, confira eventual modalidade especial dos arts. 15 e 16 da Lei 15.252/2025, consentimento específico e requisitos legais e regulatórios: a regra própria do art. 16, III, não reduz universalmente toda proteção para vinte salários mínimos. Menor onerosidade não extingue a execução. Se o MS superar a triagem, fundamente tutela e pedidos nos requisitos próprios da lei, delimitando ato e montante; observe autoridade, beneficiários, informações, Ministério Público e competência. Não importe automaticamente pedidos de honorários sucumbenciais do rito comum. Não use art. 904 como se fosse regra específica de teto de penhora. Se a via for incabível ou faltar prova essencial, entregue diagnóstico, alternativa processual e diligências urgentes, sem inicial de MS apresentada como apta.

6. REVISÃO. Entregue matriz de cabimento, cronologia e prazos, fontes verificadas, prova, sujeitos e risco de inadmissibilidade. Declare exatamente o que foi lido e o que falta. Não certifique direito líquido, cálculo, resultado de recurso ou liberação sem evidência.

## Dicas

• A ausência de efeito suspensivo automático no agravo não basta para admitir MS. Examine a tutela recursal e a defesa nos autos antes de escolher a via.
• A Súmula 267/STF e a Lei 12.016/2009 limitam o uso contra ato judicial. MS não é recurso substitutivo nem remédio para prazo recursal perdido.
• Confira decadência de cento e vinte dias com a prova da ciência, sem trocar o prazo do recurso próprio por esse prazo.
• Competência, autoridade e beneficiários do ato exigem exame específico. Não omita litisconsorte necessário ou generalize TJ/TRF a todo rito.
• Se a prova exigir dilação ou a via adequada for agravo/defesa, entregue a alternativa correta, sem redigir MS automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
