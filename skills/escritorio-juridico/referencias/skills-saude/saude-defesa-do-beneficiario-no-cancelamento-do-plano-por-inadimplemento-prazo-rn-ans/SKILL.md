---
name: "saude-defesa-do-beneficiario-no-cancelamento-do-plano-por-inadimplemento-prazo-rn-ans"
description: "Analisa suspensão, exclusão ou rescisão por inadimplência, conforme modalidade contratual, responsável pelo pagamento, datas, notificação e continuidade assistencial. Distingue os requisitos legais dos individuais/familiares das regras atuais de notificação e dos contratos coletivos. Use quando: Quando o beneficiário sofre ou recebe aviso de cancelamento por dívida e há dúvida sobre mensalidades, contagem, comunicação, quitação, falha de cobrança ou tratamento em curso. Abrange tanto defesa quanto ação de restabelecimento, sem confundir pedido voluntário de cancelamento com rescisão por inadimplência."
---

# 100040 — Defesa do Beneficiário no Cancelamento do Plano por Inadimplemento (Prazo RN ANS) (Saúde)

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

Analisa suspensão, exclusão ou rescisão por inadimplência, conforme modalidade contratual, responsável pelo pagamento, datas, notificação e continuidade assistencial. Distingue os requisitos legais dos individuais/familiares das regras atuais de notificação e dos contratos coletivos.

## Quando usar

Quando o beneficiário sofre ou recebe aviso de cancelamento por dívida e há dúvida sobre mensalidades, contagem, comunicação, quitação, falha de cobrança ou tratamento em curso. Abrange tanto defesa quanto ação de restabelecimento, sem confundir pedido voluntário de cancelamento com rescisão por inadimplência.

## Prompt

OBJETIVO: verificar a validade do cancelamento por inadimplência e preparar a providência adequada, com prioridade à continuidade clinicamente necessária.

COLETA DO CASO
1. Operadora, beneficiário, produto, data do contrato e adaptação; individual/familiar, coletivo empresarial, adesão ou empresário individual; autogestão.
2. Quem paga a quem: pessoa natural diretamente à operadora, administradora, associação, empresa ou folha; inadimplente é beneficiário, contratante ou intermediário?
3. Vencimentos, valores e competências, dias de atraso, pagamentos totais/parciais, acordos e comprovantes; encargos ou coparticipação cobrados separadamente.
4. Histórico dos últimos doze meses, data da suspensão/exclusão/rescisão, cláusula invocada e comunicações anteriores; não reduza tudo ao primeiro vencimento.
5. Forma e conteúdo da notificação, datas de envio, entrega e ciência, endereço/contato cadastrado, resposta de SMS, certificação eletrônica, AR e todas as tentativas documentadas.
6. Problema de emissão, desconto, débito automático ou cobrança; reajuste impugnado, falha da operadora e pagamentos recusados.
7. Internação, tratamento essencial ou cirurgia marcada, laudo de risco, possibilidade segura de transferência, alta clínica efetiva e interrupção já ocorrida.
8. Pedidos administrativos, protocolos, disponibilidade para pagar dívida não controvertida, urgência, foro e eventual decisão anterior.

ANÁLISE
1. Classifique o ato e o regime. O art. 13, parágrafo único, II, da Lei 9.656/1998 exige, no seu âmbito individual/familiar, não pagamento por período superior a sessenta dias, consecutivos ou não, nos últimos doze meses de vigência e notificação comprovada até o quinquagésimo dia. Não diga sessenta dias necessariamente consecutivos. Separe fraude e exclusão individual de rescisão do contrato coletivo inteiro.
2. Examine RN 593/2023 na redação da RN 617/2024, vigência e transição aplicáveis. Seu alcance não é todo coletivo indistintamente: identifique a pessoa natural responsável pelo pagamento e a forma de cobrança previstas na norma. A exigência de ao menos duas mensalidades não pagas, consecutivas ou não, não elimina os requisitos legais adicionais do individual/familiar. Distinga a janela de doze meses onde exigida, a contagem da mensalidade vencida, o prazo para regularização após notificação e suas regras específicas. Não fundamente inadimplência na RN 412/2016, que tratava de solicitação de cancelamento pelo beneficiário, nem use a revogada RN 195 como norma atual dos coletivos.
3. Reconstrua a notificação: conteúdo mínimo, meios admitidos e comprovação conforme RN 593/617. Carta pode ter AR sem assinatura pessoal do beneficiário; meios eletrônicos têm requisitos próprios; SMS não equivale automaticamente a ciência sem a confirmação exigida. Analise a regra de tentativas por todos os meios disponíveis e seu eventual enquadramento, sem concluir nulidade apenas porque não houve carta em papel. Diferencie ciência comprovada, envio, tentativa frustrada e contato incorreto; não presuma que ausência de abertura do e-mail resolve todo caso.
4. Use a regra de prazo para quitação e sua aplicação concreta, sem impor dez dias como prazo legal uniforme de todo contrato coletivo. Confira FAQ e orientação atuais da ANS, a data da notificação em relação aos vencimentos e ao quinquagésimo dia quando cabível. Separe dívida anterior, pagamento parcial após aviso válido e nova inadimplência após acordo; cobrança inviabilizada por falha da operadora não se converte automaticamente em mora do beneficiário. Coparticipação isolada não é sempre mensalidade inadimplida; examine faturamento conjunto ou separado.
5. Para coletivos, examine RN 557/2022 atualizada, contrato e papel de cada pessoa. Inadimplência do estipulante não se confunde com a do beneficiário que pagou sua parte. Não aplique automaticamente o art. 13, II, ao contrato coletivo inteiro nem ignore dever de informação, boa-fé e regras específicas de exclusão. Se empresário individual, confira o regime próprio da RN 557. Identifique também eventual irregularidade de reajuste e art. 47 da RN 565, sem recomendar suspensão unilateral de todo pagamento pela simples impugnação.
6. Continuidade: confira art. 13, parágrafo único, III, RN 593/617 e Tema 1082 do STJ, seus pressupostos e alcance. Internação e tratamento indispensável à sobrevivência/incolumidade não se confundem com qualquer consulta futura ou doença crônica; alta administrativa não é necessariamente alta clínica. Na hipótese do repetitivo, examine pagamento integral da contraprestação e alta efetiva. Cirurgia apenas agendada exige risco e enquadramento, não veto universal a qualquer rescisão. Documente acesso e plano seguro de continuidade.
7. Confronte os argumentos da operadora, os comprovantes e a cadeia de cobrança. Se cabível, peça reativação/cobertura específica, declaração de invalidade do ato, emissão correta dos boletos e possibilidade real de regularização. Defina obrigações vincendas e valores incontroversos; pagamento ou oferta de purgação não asseguram sozinhos a liminar nem sanam todo cancelamento. Não trate restabelecimento e quitação da dívida como pedidos incompatíveis por natureza.
8. Danos materiais e morais exigem causa, prova e alcance; não afirme que todo cancelamento indevido gera dano moral automático. Para providências à ANS, indique o canal e documentação, distinguindo reclamação, NIP, fiscalização e tutela judicial, sem prometer sanção ou restabelecimento administrativo.


REGRAS DE TRABALHO E ENTREGA
Trabalhe como advogado(a) brasileiro(a) de saúde suplementar. Primeiro confirme os dados e a finalidade: parecer, inicial, defesa ou requerimento. Não preencha fatos ausentes nem afirme diagnóstico, cálculo atuarial ou risco clínico sem documento. Confira a vigência das normas e o estado dos precedentes na data da cobrança, negativa e ajuizamento; identifique as fontes oficiais, o dispositivo e o alcance real, distinguindo tese, voto, notícia e decisão ainda recorrível. Não invente julgados ou aplique regras do SUS como se fossem da operadora privada. Identifique autogestão: a Súmula 608 do STJ afasta o CDC, sem afastar por isso a lei especial e o controle civil cabíveis.
Separe falha, prova, dano, nexo e defesa da operadora. Tutela exige probabilidade, perigo concreto e exame de reversibilidade, não prazo judicial ou deferimento garantido. Pedido de dano moral depende do caso: Tema 1365 do STJ afasta sua presunção pela simples recusa indevida; para demora, confira também o estado e a delimitação do Tema 1467, afetado no corte de 17/11/2026, sem tratá-lo como tese já julgada ou suspensão de todas as ações de origem. Não use tabela obrigatória de indenizações, punição automática ou a devolução das mensalidades inteiras como substituto da prova do prejuízo.
Apure competência, legitimidade e rito pela natureza, partes e prova necessária; valor até 40 salários mínimos não torna qualquer caso apto ao Juizado. Individualize responsabilidade da operadora, administradora e estipulante, sem solidariedade apenas por figurarem no contrato. Defina prescrição por pretensão e regime temporal, acessórios pela natureza e marcos pertinentes, sem acumular índices incompatíveis. Preserve dados de saúde, use apenas o mínimo necessário e avalie sigilo processual motivado. Não envie notificações, reclamações, documentos ou pagamentos reais.
Entregue: 1) resumo e lacunas; 2) cronologia e documentos; 3) enquadramento com fontes verificadas; 4) cálculo ou matriz de controvérsias auditável; 5) estratégia principal, subsidiárias e riscos; 6) minuta adequada com pedidos, prova e tutela proporcionais; 7) checklist de revisão humana. Marque documentos ou pesquisas pendentes e explique como podem mudar a conclusão.

## Dicas

Monte uma linha do tempo de vencimentos, pagamentos, ciência e cancelamento. RN 593 deve ser lida com a RN 617 e o regime do contrato; duas mensalidades em aberto não substituem todas as condições do art. 13 nos individuais. Notificação não depende sempre de carta assinada pessoalmente: examine o meio e a prova exigidos. Documente falha de cobrança e pagamento ao intermediário. Internação, tratamento essencial e cirurgia futura exigem enquadramentos próprios; regularização ou depósito não garantem, por si, a reativação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
