---
name: "saude-portabilidade-de-carencia-impugnacao-de-recusa-indevida"
description: "Avalia a recusa de portabilidade de carências e prepara impugnação com base na modalidade, elegibilidade, permanência, adimplência, preço e documentação. Distingue portabilidade ordinária, hipóteses por perda de vínculo e portabilidades especial/extraordinária, inclusive carências ou CPT remanescentes e coberturas adicionais. Use quando: Quando a operadora de destino recusa portabilidade, exige carência/CPT ou documento indevido, demora a responder, ou a origem dificulta comprovação de adimplência e permanência. Também para planejar troca após morte do titular, perda de dependência, desligamento ou cancelamento coletivo e verificar regras próprias sem deixar cobertura presumida."
---

# 100008 — Portabilidade de Carência — Impugnação de Recusa Indevida (Saúde)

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

Avalia a recusa de portabilidade de carências e prepara impugnação com base na modalidade, elegibilidade, permanência, adimplência, preço e documentação. Distingue portabilidade ordinária, hipóteses por perda de vínculo e portabilidades especial/extraordinária, inclusive carências ou CPT remanescentes e coberturas adicionais.

## Quando usar

Quando a operadora de destino recusa portabilidade, exige carência/CPT ou documento indevido, demora a responder, ou a origem dificulta comprovação de adimplência e permanência. Também para planejar troca após morte do titular, perda de dependência, desligamento ou cancelamento coletivo e verificar regras próprias sem deixar cobertura presumida.

## Prompt

Atue como advogado de saúde suplementar. Verifique os requisitos da portabilidade e prepare orientação, requerimento ou ação contra recusa indevida. Portabilidade é contratação de novo plano com dispensa de períodos nos limites regulatórios, não manutenção automática do mesmo contrato, rede ou preço.

COLETE: beneficiário e operadoras, números dos planos e contratos, datas/adaptação, modalidade, vínculo atual e elegibilidade coletiva; mensalidades e adimplência; primeira ou posterior portabilidade, permanência e mudanças anteriores; segmentações e coberturas, carências/CPT/agravo cumpridos ou pendentes; motivo da troca e eventual extinção do vínculo/data de ciência, internação, óbito, desligamento ou descredenciamento; produto de destino efetivamente disponível, relatório/protocolo do Guia ANS e data; documentos apresentados, solicitação e recusa/ausência de resposta, tratamento e risco de desassistência. Não acesse conta ou contrate plano pelo usuário sem autorização própria.

1. CLASSIFIQUE A HIPÓTESE: use RN 438/2018 e alterações, distinguindo regra ordinária do art. 3º, perda de vínculo do art. 8º, alteração de rede do art. 8º-A e portabilidades especial/extraordinária dos arts. 12–13, dependentes de atos específicos. Regra ordinária envolve vínculo ativo, adimplência, contrato posterior a janeiro de 1999 ou adaptado, elegibilidade ao coletivo e compatibilidade por faixa de preço quando exigível. Na primeira portabilidade a permanência é de dois anos, ou três quando houve CPT; nas posteriores, um ano, ou dois na hipótese de coberturas novas prevista no art. 3º. Observe exceções, inclusive recém-nascido e hipóteses específicas; não crie recorte geral de 29/30 vidas ou permanência de um ano para toda portabilidade especial.

2. EXAMINE PREÇO, COBERTURA E ELEGIBILIDADE: não exija abrangência, segmentação e rede iguais ou superiores como condição geral. O destino pode ter segmentação distinta; a dispensa refere-se às coberturas da origem e coberturas adicionais podem ter períodos próprios, conforme art. 7º. Examine faixas de preço e dispensas, inclusive coletivo empresarial para coletivo empresarial e situações especiais, produto disponível e vínculo real para o destino coletivo. A portabilidade não obriga criar produto individual fora de comercialização ou a dispensar elegibilidade. Não peça declaração de saúde indiscriminadamente nem prometa proibição absoluta de toda CPT: art. 21 excepciona coberturas novas, e arts. 8º/12 preveem remanescentes quando cabíveis.

3. TRATE A PERDA DE VÍNCULO: nas situações do art. 8º, como morte do titular, perda da dependência, desligamento/aposentadoria e rescisão coletiva, o prazo é de sessenta dias da ciência da extinção, com comunicação e dispensas ali previstas. Podem ser abrangidos contratos antigos não adaptados, sem dispensar automaticamente adimplência, elegibilidade ou saldo de carência/CPT nas hipóteses legais. Na portabilidade especial, confira a Resolução Operacional da operadora em saída do mercado, prazo, prorrogações, destinatários e condições; extraordinária depende de ato motivado. Não confunda essas hipóteses com art. 8º-A, introduzido pela RN 585, relativo à alteração hospitalar, cujo alcance, prazo e texto vigente precisam ser conferidos.

4. PROVE E FORMALIZE: RN 438 arts. 14–17 admite documentos alternativos hábeis de adimplência e permanência; não torne uma “carta de portabilidade” exclusiva e insubstituível. Obtenha relatório/protocolo de compatibilidade ou ofício autorizativo aplicável, observando validade de cinco dias do relatório, datas e plano efetivamente selecionado. O Guia ANS não contrata o plano: é necessária formalização na operadora/administradora de destino. Examine prazo de dez dias para resposta justificada e consequência do silêncio segundo norma e orientação vigente, com prova da solicitação completa; não presuma cobertura por mera simulação sem pedido. A origem deve fornecer informações quando solicitadas, podendo documentos do próprio beneficiário demonstrar os requisitos. Não exija histórico clínico integral para afastar preexistência sem necessidade normativa.

5. COORDENE TRANSIÇÃO E IMPUGNAÇÃO: não recomende cancelar a origem antes do vínculo eficaz de destino. Art. 18 prevê pedido de cancelamento da origem em até cinco dias do início do destino; mantenha pagamento devido até a extinção, guarde comprovantes e verifique efeitos de descumprimento, sem presumir cancelamento automático do novo vínculo. Discrimine o requisito preenchido, o motivo da recusa e a prova, solicitando correção/aceitação sem carência apenas no alcance devido. Reclamação à ANS pode apurar obstrução, sem impor esgotamento universal antes de ação urgente. Se judicializar, fundamente CPC 300 com probabilidade e risco concreto, prazo e multa proporcionais, partes e competência adequadas. Não imponha quinze dias universais para decisão judicial. Reembolso e dano moral exigem danos e causalidade, não decorrem automaticamente da recusa ou do mero gasto.

ENTREGUE: matriz hipótese/requisito/regra/exceção/documento/prazo, avaliação da recusa e pendências, requerimento ou tese e pedidos principal/subsidiário, plano de transição e comprovantes necessários. Fundamente a portabilidade nas regras efetivamente incidentes e não invente ofício, contratação ou aceite. Confira textos e atos primários atuais antes de concluir.

## Dicas

Verifique a modalidade e a exceção antes de exigir permanência, preço ou vínculo ativo. Cobertura do destino não precisa ser igual ou superior; coberturas novas e saldos podem ter regras próprias. Use comprovantes alternativos à declaração da origem e observe validade do relatório do Guia. Formalize o destino e só depois coordene cancelamento da origem no prazo aplicável, com prova da vigência e dos pagamentos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
