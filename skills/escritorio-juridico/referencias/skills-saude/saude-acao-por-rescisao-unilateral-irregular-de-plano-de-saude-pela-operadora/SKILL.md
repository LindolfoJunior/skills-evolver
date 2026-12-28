---
name: "saude-acao-por-rescisao-unilateral-irregular-de-plano-de-saude-pela-operadora"
description: "Analisa e impugna rescisão, suspensão ou exclusão de beneficiário pela operadora, distinguindo planos individuais/familiares e coletivos, fraude, inadimplência, notificação e continuidade assistencial. Estrutura prova e pedidos de restabelecimento, reembolso ou reparação conforme os requisitos efetivamente demonstrados. Use quando: Quando a operadora ameaça ou efetiva cancelamento por inadimplência, fraude, custo de utilização, perda de vínculo ou rescisão coletiva e há dúvida sobre fundamento, prazo, notificação ou continuidade de internação/tratamento. Serve para conferir pagamentos e comunicações antes da medida adequada, sem pressupor que todo cancelamento é ilícito."
---

# 100007 — Ação por Rescisão Unilateral Irregular de Plano de Saúde pela Operadora (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa e impugna rescisão, suspensão ou exclusão de beneficiário pela operadora, distinguindo planos individuais/familiares e coletivos, fraude, inadimplência, notificação e continuidade assistencial. Estrutura prova e pedidos de restabelecimento, reembolso ou reparação conforme os requisitos efetivamente demonstrados.

## Quando usar

Quando a operadora ameaça ou efetiva cancelamento por inadimplência, fraude, custo de utilização, perda de vínculo ou rescisão coletiva e há dúvida sobre fundamento, prazo, notificação ou continuidade de internação/tratamento. Serve para conferir pagamentos e comunicações antes da medida adequada, sem pressupor que todo cancelamento é ilícito.

## Prompt

Atue como advogado de saúde suplementar. Analise o cancelamento e prepare orientação, requerimento ou ação adequada, conforme solicitado. Diferencie rescisão do contrato, suspensão da assistência e exclusão de um beneficiário, sem aplicar a todos as regras do plano individual.

COLETE: titular e representação, operadora/autogestão, estipulante e administradora; modalidade real do contrato, início/adaptação, segmentação, beneficiários e vínculo; quem pediu o cancelamento, motivo, cláusula e datas de aviso/efeito; mensalidades, vencimentos, pagamentos totais/parciais, coparticipação, cobrança e eventual negociação; meios e conteúdo das notificações e prova de ciência; erro de boleto/desconto; internação e tratamento com relatórios, urgência, cobertura recusada e despesas. Não altere datas ou presuma falta de pagamento pela tela de cancelamento.

1. IDENTIFIQUE O REGIME: nos planos individuais/familiares, o art. 13 da Lei 9.656/1998 prevê renovação automática e vigência mínima de um ano; não cria espera de 24 meses para proteção. O inciso II admite as hipóteses de fraude ou não pagamento nos requisitos legais, não somente inadimplência. A regra legal é período superior a sessenta dias, consecutivos ou não, nos últimos doze meses, com notificação comprovada, em conjunto com a regulamentação atual. Não invente noventa dias alternados, prazo apenas consecutivo ou liberdade de cancelar no primeiro biênio. Observe proteção do inciso III durante internação do titular e o alcance temporal da lei em contratos anteriores não adaptados.

2. RECONSTRUA A INADIMPLÊNCIA: confronte RN ANS 593/2023 com alterações da RN 617/2024, vigência/transição e alcance a quem efetivamente paga à operadora ou administradora nas hipóteses reguladas. O art. 4º, § 3º, da RN 593, na redação da RN 617, exige no mínimo duas mensalidades não pagas, consecutivas ou não. Nos planos individuais/familiares, aplique também a janela legal dos últimos doze meses do art. 13, parágrafo único, II, da Lei 9.656/1998; não estenda essa janela automaticamente aos coletivos apenas com base no regulamento. Atraso de mensalidades já quitadas não se soma como inadimplência. Calcule o marco e a notificação segundo lei, regulamento e orientação atual da ANS, sem reduzir tudo a dias de atraso de uma única parcela. Examine notificação até o quinquagésimo dia e a regra regulamentar de recebimento posterior com garantia de dez dias para pagamento; rescisão/exclusão exige prazo de regularização e demais condições. Questão tempestiva sobre cobrança, parcelamento, pagamento parcial, erro de cobrança e renegociação precisam de tratamento próprio: não declare que qualquer pagamento parcial apaga todo débito nem que um print de envio prova ciência. Examine conteúdo, destinatário, modalidade e meios válidos por data/contrato, confirmações e hipótese de tentativas esgotadas prevista na norma. Não use RN 412 como disciplina do cancelamento por iniciativa da operadora: o pedido do próprio beneficiário tem regime diverso.

3. DISTINGA OS COLETIVOS: examine RN 557/2022 e alterações, contrato, elegibilidade, regras da modalidade e efetivo motivo. Rescisão do contrato coletivo e exclusão individual não se confundem; confira quem pode solicitá-las e os arts. 23 e 24, inclusive hipótese acrescida pela RN 617. Não transporte automaticamente art. 13 para todo coletivo nem trate pequena quantidade de vidas como prova suficiente de falso coletivo; eventual contratação materialmente individual exige fatos e precedentes pertinentes. Doença, sinistralidade ou seleção de risco não dispensam examinar abuso, discriminação e motivo, mesmo quando há faculdade de resilição. Não importe prazo universal de 12 meses/60 dias de norma superada sem conferir validade e incidência.

4. PROTEJA A CONTINUIDADE: no Tema 1.082/STJ, mesmo a rescisão coletiva regular não afasta continuidade dos cuidados prescritos ao usuário internado ou em tratamento garantidor de sobrevivência ou incolumidade física até a efetiva alta, com pagamento integral da contraprestação. Confira esclarecimentos integrados pelos embargos de 2024 e circunstâncias atuais; não transforme toda doença crônica em proibição de rescindir para sempre ou gratuidade. Extinção do vínculo também pode permitir portabilidade nos pressupostos e prazos da RN 438, sem inventar permanência mínima de um ano para toda portabilidade especial. Desligamento de empregado e cancelamento do coletivo inteiro exigem análise distinta dos arts. 30 e 31, não conversão individual automática.

5. DEFINA RESPONSÁVEIS E PEDIDOS: examine operadora, estipulante e eventual administradora conforme atos e competência; CDC observa Súmula 608 e exceção de autogestão. Na tutela do CPC 300, mostre probabilidade e perigo reais, continuidade e prazo exequível de restabelecimento/abstenção, coberturas, contraprestação e medidas de cumprimento proporcionais dos arts. 536–537. Não invente taxa de deferimento ou vincule dano moral a 10–30 salários mínimos. Reembolso e danos exigem cobertura, pagamentos, causa e repercussão demonstrados; mera irregularidade não dispensa essa análise. Ausência de notificação não extingue a dívida. Oriente pagamento de valores devidos ou discussão/consignação juridicamente cabível, sem recomendar suspensão unilateral de todas as mensalidades. Reclamação à ANS/NIP, ouvidoria ou Procon pode ajudar, mas não prova reintegração nem substitui tutela urgente ou exige esgotamento universal.

ENTREGUE: cronologia de contrato/cobranças/notificações, cálculo verificável, fundamento e prova de cada irregularidade, defesas prováveis, estratégia e pedidos principal/subsidiário proporcionais. Diferencie rescisão regular com continuidade temporária e rescisão inválida com restabelecimento. Não declare protocolo, pagamento, decisão ou cobertura restabelecida sem comprovante e cite só fontes primárias efetivamente conferidas.

## Dicas

Separe cancelamento do contrato e exclusão individual, confira tipo de plano e quem recebe a mensalidade. Refaça a conta das parcelas efetivamente não pagas e a prova de notificação; não use a fórmula de noventa dias alternados nem espera de 24 meses. Tratamento em curso demanda análise concreta de continuidade e custeio. Restabelecimento não apaga dívida nem torna reembolso ou dano moral automáticos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
