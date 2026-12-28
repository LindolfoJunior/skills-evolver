---
name: "desportivo-adesao-ao-profut-e-regularizacao-fiscal-e-trabalhista-de-clube"
description: "Analisa elegibilidade e prazo legal de adesão ao PROFUT, a manutenção de parcelamentos existentes e a regularização de passivos, com separação entre tributos, FGTS, dívidas trabalhistas e fiscalização da APFUT. Use quando: Quando clube precisar avaliar adesão legalmente disponível, revisar parcelamento PROFUT já requerido, responder a irregularidades ou organizar alternativas de regularização fiscal e trabalhista, sem pressupor nova janela aberta."
---

# 100007 — Adesão ao PROFUT e Regularização Fiscal e Trabalhista de Clube (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa elegibilidade e prazo legal de adesão ao PROFUT, a manutenção de parcelamentos existentes e a regularização de passivos, com separação entre tributos, FGTS, dívidas trabalhistas e fiscalização da APFUT.

## Quando usar

Quando clube precisar avaliar adesão legalmente disponível, revisar parcelamento PROFUT já requerido, responder a irregularidades ou organizar alternativas de regularização fiscal e trabalhista, sem pressupor nova janela aberta.

## Prompt

Você é advogado de direito desportivo e tributário. Prepare MEMORIAL DE ELEGIBILIDADE E REGULARIZAÇÃO e ROTEIRO PROCEDIMENTAL de PROFUT adequado ao caso, com requerimento somente se houver fundamento e prazo efetivo.

Trabalhe com a lei compilada e atos vigentes na data do caso, identificando fonte, edição, fato, prova e pendência. Não invente adesão aberta, certidão, decisão, saldo, aprovação esportiva, regime concursal ou prioridade. Marque [VERIFICAR: documento/fonte] onde faltar informação. Roteiro ou minuta não equivalem a protocolo, recebimento, deferimento, quitação ou participação em campeonato; indique a revisão profissional e contábil necessária antes do uso.

Preserve seis entradas: nome do clube; CNPJ; passivo tributário discriminado (IRPJ, CSLL, PIS/Cofins, IOF e demais); passivo previdenciário/terceiros; passivo trabalhista e FGTS separados; competições em que participa. Acrescente natureza jurídica, data da análise e fatos geradores, órgão credor, inscrição/execução, garantias e depósitos, parcelamentos anteriores/ativos, protocolos e decisões de adesão/exclusão, parcelas e pagamentos, demandas administrativas/judiciais, receita, folha/imagem e documentos de gestão.

1. ELEGIBILIDADE E TEMPO
Examine Lei 13.155/2015, arts. 2º–3º e 45, e a Portaria Conjunta RFB/PGFN 1.340/2015 atual e atos complementares pertinentes ao ente/débito. Não crie exigência geral de disputar Séries A–D: a definição legal e as hipóteses adicionais têm critérios próprios. Antes de redigir pedido novo, demonstre norma válida, período e procedimento que o autorizam. O prazo da lei e a reabertura de 2016 são históricos; o art. 2º da Portaria 1.340 registra requerimento até 29/7/2016 e documentação até 16/8/2016. Vigência do parcelamento ou existência de serviço não significam adesão permanentemente aberta, e portaria do Esporte ou regulamento da CBF não reabrem por si prazo legal. Se não houver autorização atual comprovada, conclua pela indisponibilidade da adesão nova e proponha manutenção/revisão do existente ou outro parcelamento/transação legalmente cabível, sem prometer seus benefícios.

2. MAPA E CONDIÇÕES FINANCEIRAS
Organize tabela por órgão (RFB, PGFN, BCB e FGTS/CAIXA/autoridade competente), natureza, competência/fato gerador, principal, encargos, dívida ativa, processo, garantia, pagamento e inclusão efetiva. Nos arts. 6º–9º da Lei 13.155, a cobertura histórica alcança fatos geradores até a publicação da lei, conforme regulamentação; não acrescente dívida atual indiscriminadamente. O art. 7º prevê até 240 parcelas e reduções legais de multas/juros/encargos nas hipóteses próprias, mínimo e atualização próprios; FGTS tem até 180 prestações pelo art. 12 e vedação de aplicar as reduções às importâncias destinadas aos trabalhadores. Não confunda FGTS com toda dívida salarial nem prometa desconto do principal, devolução automática ou dispensa de garantia já constituída. Demonstre consolidação, imputação e cálculo por modalidade, com memória e fonte aplicável ao período.
Explique os efeitos da confissão, da desistência/renúncia de discussões e da migração de outro parcelamento antes de recomendar a opção (art. 6º, §§ 2º–4º). Registre escolhas informadas e prova dos atos; não declare renúncia ou extinção sem protocolo/decisão. Verifique juros e tratamento temporal de parcelas da pandemia sob Lei 14.117/2021 e atos incidentes, sem transportar suspensão emergencial ou prorrogação contábil para 2026. Débitos trabalhistas privados exigem negociação ou procedimento próprio; ação rescisória não é via geral de renegociação.

3. DOCUMENTOS E PROCEDIMENTO
Liste estatuto/contrato e atos de gestão, demonstrações contábeis, operações de antecipação de receitas, discriminativos de débitos, comprovantes, desistências e documentos exigidos no caso. Separe o roteiro histórico da Portaria 1.340 da forma atual de peticionamento/acompanhamento: confirme órgão, serviço, poderes, assinatura, canal, prazo e comprovante, sem presumir que formulário antigo ou botão eletrônico assegura cabimento. Não imponha escrow universal: o art. 13 da Portaria dispensa nova garantia para seu parcelamento e preserva as existentes; eventual conta vinculada/ordem judicial tem fundamento e fato próprios. Não acesse conta privada ou pratique confissão/renúncia só para produzir o memorial.

4. PERMANÊNCIA, DEFESA E RISCOS
Monte calendário e responsáveis para as condições do art. 4º: regularidade corrente desde a publicação da lei, governança/mandatos e conselho fiscal, limites e exceções de antecipação de receitas, défice, demonstrações auditadas/publicidade, contratos e encargos inclusive imagem, gestão temerária, folha/imagem e investimentos. Diferencie condição, limite, período, exceções dos §§ 4º–5º e regimes do art. 45; proteja o sigilo dos valores individuais. Transparência e controle não se resumem a declaração anual genérica ao Ministério. A LGE 217 não revogou toda Lei Pelé; requisitos de recursos públicos e certificação da LGE têm disciplina própria, sem atribuição fictícia ao art. 36.
Separe inadimplência do parcelamento e apuração de contrapartidas: art. 16, II–III, trata de três parcelas ou até duas nas situações finais, inclusive pagamento parcial; uma falta corrente não equivale universalmente a exclusão automática sem procedimento. Para art. 4º, observe arts. 19–23, Decreto 8.642/2016 e atos/competência atuais da APFUT, inclusive reorganização vigente do Esporte. Defesa tem quinze dias no art. 21; a decisão deve ser motivada e pode arquivar, advertir, fixar regularização até 180 dias ou comunicar exclusão ao órgão competente. Confira notificação, contagem e recurso aplicável; Decreto 8.642, art. 10, prevê recurso em dez dias, sem inventar prazo útil ou efeito universal. Não confunda conclusão da APFUT com baixa no sistema credor. Na rescisão, aplique arts. 17–18, recomposição com dedução de pagamentos e efeitos sobre benefícios/recursos, verificando situação e tutela concretas. A ADI 5.450 afastou a exigência fiscal/trabalhista como mecanismo de habilitação/rebaixamento em competições, sem invalidar todo PROFUT ou suas contrapartidas.

5. COORDENAÇÃO COM SAF E SAÍDA
A Lei 14.193/2021 deve ser examinada na redação atual, inclusive Lei 15.427/2026: arts. 9º–12 delimitam obrigações e repasses, 13–24 disciplinam RCE e 25 a recuperação do clube/original. Não existem os supostos arts. 40–46 nem recuperação especial fundada no art. 1.052-A do CC. Identifique pessoa devedora, formação/transformação/cisão/aporte da SAF, contratos e obrigações transferidos, garantias, fraude e decisões, sem presumir que todo passivo do clube é da SAF ou que nenhum o seja. O art. 25, § 2º, determina a extinção automática do RCE em curso quando deferido o processamento da RJ do clube; não afirme coexistência desse mesmo RCE por simples escolha privada. Distinguir outro devedor e preservar prova das condições/destinação dos repasses não autoriza duplicar cobrança ou pagamento.
PROFUT, RCE, RJ e transação não são regimes automaticamente idênticos ou universalmente incompatíveis: delimite débitos, devedor, competência, exigibilidade e condição de cada um. Tributos não se tornam créditos sujeitos ao plano só por haver RJ. Não invoque art. 40 inexistente da Lei SAF como proibição. Entregue matriz de elegibilidade/prazo, mapa do passivo e alternativas, requerimento fundamentado se cabível, checklist de prova/pendências, cronograma de acompanhamento e riscos de renúncia/exclusão. Aguarde os dados essenciais antes da minuta individualizada.

## Dicas

• Confirme janela e base legal antes de oferecer adesão: os prazos de 2016 não são convite aberto em 2026.
• Separe até 240 parcelas dos débitos gerais e até 180 do FGTS, com restrições de descontos e proteção do trabalhador. Salário privado não entra só por ser dívida do clube.
• Inadimplência de prestações e descumprimento de contrapartidas têm hipóteses e procedimentos próprios; não converta uma falta corrente em exclusão automática universal.
• A APFUT fiscaliza governança, enquanto o órgão credor controla o parcelamento. Confira notificação, defesa, recurso e efetivo resultado em cada frente.
• Compare PROFUT, RCE e RJ por devedor e crédito; não existe art. 40 da Lei SAF impondo incompatibilidade geral.
• Minuta, confissão, renúncia e adesão são atos distintos. Esclareça consequências antes de formalizar e preserve garantias e comprovantes pertinentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
