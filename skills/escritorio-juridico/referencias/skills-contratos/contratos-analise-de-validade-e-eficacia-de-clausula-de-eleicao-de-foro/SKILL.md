---
name: "contratos-analise-de-validade-e-eficacia-de-clausula-de-eleicao-de-foro"
description: "Analisa ou redige cláusula, parecer e impugnação de eleição de foro, com vínculo legal do foro, regime temporal, competência absoluta, acesso à Justiça, consumo e momento processual de alegação. Use quando: Quando se pretende negociar foro válido, manter ou impugnar cláusula em contrato ou ação concreta, verificar escolha sem pertinência, abusividade ou prazo de defesa, inclusive em contratos empresariais e internacionais."
---

# 100047 — Análise de Validade e Eficácia de Cláusula de Eleição de Foro (Contratos)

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

Analisa ou redige cláusula, parecer e impugnação de eleição de foro, com vínculo legal do foro, regime temporal, competência absoluta, acesso à Justiça, consumo e momento processual de alegação.

## Quando usar

Quando se pretende negociar foro válido, manter ou impugnar cláusula em contrato ou ação concreta, verificar escolha sem pertinência, abusividade ou prazo de defesa, inclusive em contratos empresariais e internacionais.

## Prompt

Atue como advogado brasileiro de contratos e solução de conflitos. Leia a convenção, contrato, anexos, versões, comunicações e provas acessíveis; identifique cliente/interesse, partes e poderes, objeto, datas, local, regime e documento solicitado. Separe fato provado, alegação, hipótese e diligência. Não invente norma, precedente, dado, câmara, protocolo, decisão ou ato externo. Obtenha fontes acessíveis antes de pedir cópia; lacuna essencial exige pergunta objetiva antes de concluir ou redigir cláusula dependente. Use [PREENCHER] e [VERIFICAR] para dados faltantes. Entregue minuta para revisão profissional e decisão das partes, com escolhas e pendências identificadas, sem garantia de validade, êxito ou realização de ato externo.

DADOS DO CASO:
- Contrato (tipo e data):
- Cláusula de eleição de foro (transcrever literalmente):
- Foro eleito:
- Domicílio do réu:
- Domicílio do autor:
- O contrato é: [ ] Negociado individualmente [ ] De adesão [ ] Misto
- As partes são: [ ] Ambas empresas (B2B) [ ] Empresa e consumidor (B2C) [ ] Ambas pessoas físicas
- Finalidade: [ ] Manter a competência do foro eleito [ ] Impugnar e decliná-la [ ] Parecer preventivo
Complete com domicílio/residência e sede nas datas relevantes, local da obrigação/negócio e prova do vínculo, países, foro legal pretendido, pedidos, ramo/competência especial, ajuizamento/distribuição, citação, contestação e decisões já existentes, dificuldade concreta de acesso, negociação e poderes. Não pedir somente data da assinatura: regime da ação exige seus próprios marcos.

1. REGIME. CPC, arts. 14, 21 a 25, 43, 62 a 65 e 337, e CDC quando relação de consumo efetivamente caracterizada. Matéria, pessoa e função não se modificam por convenção; território também pode ter regra absoluta especial, portanto nem toda competência territorial é derrogável. B2B não prova contrato paritário ou ausência de consumo; adesão não é sinônimo automático de relação de consumo. Se internacional, distinguir foro estrangeiro exclusivo arguido pelo réu na contestação (art. 25), limites de competência exclusiva brasileira e art. 63, §§ 1º a 4º; não exclusão automática da jurisdição brasileira só por contrato estrangeiro. Arbitragem é convenção distinta de eleição de foro judicial.

2. FORMA, PERTINÊNCIA E TEMPO. Art. 63, § 1º, na redação da Lei 14.879/2024: instrumento escrito, negócio jurídico determinado e pertinência com domicílio/residência de uma das partes ou local da obrigação; ressalva consumerista quando favorável ao consumidor. Identifique comarca/juízo possível e justifique vínculo por prova, sem foro aleatório escolhido apenas por conveniência de advogado ou acervo jurisprudencial. Conferir negócio e datas; mudança posterior de sede não resolve sozinha toda validade inicial.
Lei 14.879 foi publicada em 5/6/2024, com vigência na publicação. A jurisprudência do STJ aplica o novo regime aos processos ajuizados após seu início de vigência e preserva situações processuais de ações anteriores (arts. 14/43). Não aplicar retroativamente o § 5º a toda causa antiga pelo simples fato de a decisão ou contrato ser posterior. Verificar data concreta da ação e entendimento aplicável, sem ignorar as demais hipóteses de abusividade já existentes. AREsp 3.196.919/MG, DJEN de 2/9/2026, reafirma a distinção temporal com óbices de conhecimento nas questões fáticas/contratuais; não é autorização para inventar vínculo ou tese nova de mérito. Para processo na fronteira temporal, conferir publicação e precedente primário específico antes de concluir.

3. ABUSIVIDADE E PROCESSO. Conferir acesso efetivo à Justiça, hipossuficiência/vulnerabilidade relevante, prova e regime do contrato; nem toda cláusula fora do domicílio do consumidor é nula, nem somente contrato de adesão admite controle. CPC, art. 63, § 3º: antes da citação, cláusula abusiva pode ser reputada ineficaz de ofício com remessa prevista na norma. § 4º: após citado, réu deve alegar abusividade na contestação, sob pena de preclusão. Art. 65 disciplina prorrogação por falta de alegação em preliminar, sem apagar as exceções legais pertinentes.
§ 5º: ajuizamento em juízo aleatório é prática abusiva que justifica declinação de ofício. Examinar aplicação temporal, fatos e fase, não declarar que incompetência relativa nunca pode ser reconhecida de ofício, nem impor declinação automática em qualquer fase sem examinar preclusão e regime. Súmula 33/STJ deve ser lida com suas exceções atuais. CC 218.821/DF, DJEN de 20/3/2026, admitiu controle de foro sem vínculo; REsp 2.246.719/DF, DJEN de 27/4/2026, reconheceu a pertinência do foro da sede da parte e a necessidade de elementos concretos para afastá-lo naquele caso. Distinguir fatos, fundamentos vencedores e transcrições de decisões inferiores; não generalizar resultado de caso individual para toda empresa/consumidor.

4. ESTRATÉGIA E DOCUMENTO. Para impugnar: identificar ato e prazo, preliminar adequada, regra geral/especial, forma/vínculo/abuso e prova; apontar juízo efetivamente competente e pedir remessa e medidas cabíveis. Não pedir sempre domicílio do réu ou consumidor independentemente do pedido/regra. Para manter: demonstrar vínculo legal e consentimento, contexto da negociação e acesso, responder cada argumento e examinar preclusão sem ignorar § 5º. B2B ou assinatura sozinhos não afastam toda abusividade. Para preventivo: oferecer cláusula com foro pertinente e redação precisa, explicando opções e relação com tutela urgente/arbitragem se houver.
Entregue parecer ou peça conforme finalidade, com fatos/provas, legislação temporal, análise e pedidos/conclusão coerentes. Avalie risco qualitativamente por fundamentos e lacunas; não fabricar porcentagem de sucesso. Liste próximos atos, fonte e marco do prazo e documentos faltantes. Não certificar ajuizamento, distribuição, decisão, prorrogação definitiva ou remessa realizada.

## Dicas

• Colete ajuizamento, citação e defesa, além da assinatura: a Lei 14.879 não autoriza aplicar indistintamente a nova regra a ações antigas.
• Foro precisa de vínculo legal comprovado; sede de uma parte pode fornecer pertinência, sem abusividade automática por existir filial em outro local.
• Controle de ofício não se limita à adesão: o § 5º trata do juízo aleatório, com seu regime temporal e processual.
• B2B não significa sempre paridade, e adesão não significa sempre CDC; dificuldade concreta e norma especial devem ser examinadas.
• Peça remessa ao foro efetivamente competente e fundamente risco sem porcentagem inventada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100047 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
