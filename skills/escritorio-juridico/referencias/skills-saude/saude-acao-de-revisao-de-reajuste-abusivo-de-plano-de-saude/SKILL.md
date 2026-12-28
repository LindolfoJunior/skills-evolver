---
name: "saude-acao-de-revisao-de-reajuste-abusivo-de-plano-de-saude"
description: "Examina reajustes anuais e por faixa etária de plano de saúde, conforme modalidade, data e regras contratuais e regulatórias. Estrutura revisão, prova atuarial e eventual restituição sem aplicar automaticamente o teto dos individuais aos coletivos nem presumir ilegalidade apenas pela idade. Use quando: Quando uma mensalidade aumenta por aniversário, faixa etária, sinistralidade ou combinação desses fatores e é preciso conferir cálculo, transparência, autorização e eventual abusividade. Inclui contratos antigos, adaptados, coletivos e autogestão, com identificação do regime antes de pedir redução ou devolução."
---

# 100001 — Ação de Revisão de Reajuste Abusivo de Plano de Saúde (Saúde)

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

Examina reajustes anuais e por faixa etária de plano de saúde, conforme modalidade, data e regras contratuais e regulatórias. Estrutura revisão, prova atuarial e eventual restituição sem aplicar automaticamente o teto dos individuais aos coletivos nem presumir ilegalidade apenas pela idade.

## Quando usar

Quando uma mensalidade aumenta por aniversário, faixa etária, sinistralidade ou combinação desses fatores e é preciso conferir cálculo, transparência, autorização e eventual abusividade. Inclui contratos antigos, adaptados, coletivos e autogestão, com identificação do regime antes de pedir redução ou devolução.

## Prompt

OBJETIVO: analisar o reajuste indicado e preparar estratégia e minuta revisional, se houver fundamento demonstrável.

COLETA DO CASO
1. Beneficiário, idade e nascimento; titular/dependente, operadora e registros do produto; autogestão ou outra modalidade.
2. Individual/familiar, coletivo empresarial ou por adesão, entidade contratante e administradora; quantidade de vidas e agrupamento, quando pertinente.
3. Contrato integral, propostas, aditivos, data de contratação e adaptação, segmentação, regime de preço e aniversário contratual.
4. Percentual, data e motivo de cada aumento: anual, etário, recomposição, migração ou cobrança retroativa; cláusulas, faixas e tabela de preços.
5. Boletos e pagamentos anteriores e posteriores, série histórica suficiente, descontos, coparticipações e reajustes concomitantes; índice e ofício ANS do ciclo aplicável.
6. Comunicados, memória de cálculo, metodologia, base atuarial e extrato de sinistralidade; pedidos de informação e respostas.
7. Renda e risco efetivo à continuidade, tratamento atual, inadimplência ou ameaça de rescisão; ações, acordos e decisões anteriores.
8. Objetivo, foro, data de ajuizamento e parcelas efetivamente pagas cuja devolução se pretende; documentos e lacunas.

ANÁLISE
1. Separe reajuste anual de alteração por faixa etária. Na RN ANS 565/2022, o teto anual médico-hospitalar de individuais/familiares regulamentados ou adaptados depende de autorização e do ciclo pertinente. Não o estenda automaticamente aos coletivos ou exclusivamente odontológicos. Confira aniversário, retroatividade e boleto pelos arts. 3º, 7º a 10 e o regime próprio do art. 12 para antigos não adaptados. A RN 171/2008 foi revogada: use-a apenas no período em que incidia. O teto divulgado para maio/2026 a abril/2027 é referência daquele ciclo, não constante permanente nem índice de todo contrato.
2. Nos coletivos, examine RN 565, arts. 24 a 43: periodicidade, contrato e base de cálculo; agrupamento obrigatório dos contratos com menos de 30 beneficiários, critérios facultativos, exceções, subagrupamentos e forma de contagem de vidas. Não determine o pool apenas pelo número da família nem confunda ausência de teto com liberdade de aumentar sem justificativa. Verifique publicação do percentual do agrupamento e coerência com o contrato concreto.
3. Na faixa etária, aplique Lei 9.656/1998, arts. 15 e 16, e normas temporais. A RN 563/2022 sucedeu a RN 63/2003 e fixa dez faixas para contratos a partir de 2004, última aos 59 anos, limite de seis vezes entre primeira e última, variação acumulada e incidência no mês subsequente ao aniversário. Não use simples soma dos percentuais para a variação acumulada. Para 1999–2003, confira CONSU 6/1998 e vedação legal relativa ao idoso com mais de dez anos de vínculo; para antigos não adaptados, contrato e controle de abusividade, sem transplantar automaticamente o regime novo.
4. Confronte Temas 952 e 1016 do STJ: previsão contratual, regulação e percentuais não aleatórios ou excessivos sem base atuarial idônea, com ressalva da autogestão. O reajuste aos 59 anos não é automaticamente nulo; tampouco todo aumento anual de beneficiário idoso é proibido. Se a controvérsia envolver aplicação do Estatuto a contrato anterior, confira Tema 381 do STF, decisões, efeitos e fase atuais; não transforme votos ou julgamento suspenso em tese final. No corte de 17/11/2026, o andamento oficial registra audiência conciliatória designada para 03/12/2026, não autorização para anunciar resultado definitivo.
5. Transparência: RN 509/2022, arts. 14 a 17, distingue extrato para contratante/administradora antes da aplicação, suas ressalvas de cálculo parcial e definitivo, e pedido formal do beneficiário após a aplicação, com prazo de dez dias para fornecimento. Não crie aviso universal de trinta dias a cada beneficiário. Use exibição documental e prova técnica conforme necessidade e CPC, com distribuição do ônus fundamentada; o Tema 1016 não firmou inversão automática do ônus. Distinga cláusula omissa, fórmula inexistente, erro de aplicação e desacordo com base atuarial, pois o índice substitutivo e a necessidade de perícia não são idênticos em todos os casos.
6. Monte planilha por competência com valor anterior, aumentos em fatores multiplicativos, descontos, valor pago e cenário juridicamente justificado. Não substitua todo coletivo pelo índice individual ou elimine todo reajuste sem fundamentação específica. Identifique limitações dos dados e eventual perícia atuarial; evite dupla contagem de aumentos.
7. Diferencie revisão da cláusula e pretensão condenatória de repetição. Examine Tema 610 do STJ, cuja tese, na vigência contratual, prevê vinte anos no CC/1916 ou três anos no CC/2002 com transição do art. 2.028, e jurisprudência atual aplicável ao pedido concreto. Não transplante automaticamente prazo de reembolso de despesa médica. Justifique restituição simples ou dobrada por seus requisitos, sem automatismo pela mera declaração de nulidade.
8. Se necessária, formule tutela limitada e viável, com valor provisório justificado, continuidade de cobertura e disciplina das mensalidades vincendas. Ajuizar ou depositar unilateralmente o valor antigo não garante adimplência nem impede cancelamento: explique risco e obtenha ordem ou acordo específico. Indique pedidos principal/subsidiários, critério de recálculo, parcelas, exibição, eventual perícia e acessórios sem antecipar indenização moral só pelo aumento.


REGRAS DE TRABALHO E ENTREGA
Trabalhe como advogado(a) brasileiro(a) de saúde suplementar. Primeiro confirme os dados e a finalidade: parecer, inicial, defesa ou requerimento. Não preencha fatos ausentes nem afirme diagnóstico, cálculo atuarial ou risco clínico sem documento. Confira a vigência das normas e o estado dos precedentes na data da cobrança, negativa e ajuizamento; identifique as fontes oficiais, o dispositivo e o alcance real, distinguindo tese, voto, notícia e decisão ainda recorrível. Não invente julgados ou aplique regras do SUS como se fossem da operadora privada. Identifique autogestão: a Súmula 608 do STJ afasta o CDC, sem afastar por isso a lei especial e o controle civil cabíveis.
Separe falha, prova, dano, nexo e defesa da operadora. Tutela exige probabilidade, perigo concreto e exame de reversibilidade, não prazo judicial ou deferimento garantido. Pedido de dano moral depende do caso: Tema 1365 do STJ afasta sua presunção pela simples recusa indevida; para demora, confira também o estado e a delimitação do Tema 1467, afetado no corte de 17/11/2026, sem tratá-lo como tese já julgada ou suspensão de todas as ações de origem. Não use tabela obrigatória de indenizações, punição automática ou a devolução das mensalidades inteiras como substituto da prova do prejuízo.
Apure competência, legitimidade e rito pela natureza, partes e prova necessária; valor até 40 salários mínimos não torna qualquer caso apto ao Juizado. Individualize responsabilidade da operadora, administradora e estipulante, sem solidariedade apenas por figurarem no contrato. Defina prescrição por pretensão e regime temporal, acessórios pela natureza e marcos pertinentes, sem acumular índices incompatíveis. Preserve dados de saúde, use apenas o mínimo necessário e avalie sigilo processual motivado. Não envie notificações, reclamações, documentos ou pagamentos reais.
Entregue: 1) resumo e lacunas; 2) cronologia e documentos; 3) enquadramento com fontes verificadas; 4) cálculo ou matriz de controvérsias auditável; 5) estratégia principal, subsidiárias e riscos; 6) minuta adequada com pedidos, prova e tutela proporcionais; 7) checklist de revisão humana. Marque documentos ou pesquisas pendentes e explique como podem mudar a conclusão.

## Dicas

Compare aumentos por fatores, não por soma simples; preserve os boletos e a memória de cálculo. Identifique primeiro a modalidade: o teto anual individual não é teto geral dos coletivos. Aos 59 anos, confira faixas, contrato e base atuarial; a idade, sozinha, não prova nulidade. Tema 381 exige consulta atual antes de afirmar resultado sobre contratos anteriores. Não recomende deixar de pagar ou depositar apenas o valor antigo como proteção automática contra rescisão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
