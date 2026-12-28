---
name: "saude-acao-por-negativa-de-home-care-internacao-domiciliar"
description: "Estrutura a análise e a ação contra negativa, redução ou interrupção de internação domiciliar, com prova da necessidade clínica, substituição da internação hospitalar coberta, condições do domicílio e serviços efetivamente devidos. Distingue assistência domiciliar, cuidador, cobertura contratual e insumos, sem prometer custeio ou dano moral automáticos. Use quando: Quando a operadora nega ou interrompe internação domiciliar indicada como alternativa à hospitalar, limita equipe, horas, insumos ou equipamentos, ou há alta hospitalar sem transição segura. Também serve para diagnosticar se o pedido é de assistência ambulatorial em casa ou cuidador, cuja cobertura não decorre simplesmente do rótulo home care."
---

# 100004 — Ação por Negativa de Home Care / Internação Domiciliar (Saúde)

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

Estrutura a análise e a ação contra negativa, redução ou interrupção de internação domiciliar, com prova da necessidade clínica, substituição da internação hospitalar coberta, condições do domicílio e serviços efetivamente devidos. Distingue assistência domiciliar, cuidador, cobertura contratual e insumos, sem prometer custeio ou dano moral automáticos.

## Quando usar

Quando a operadora nega ou interrompe internação domiciliar indicada como alternativa à hospitalar, limita equipe, horas, insumos ou equipamentos, ou há alta hospitalar sem transição segura. Também serve para diagnosticar se o pedido é de assistência ambulatorial em casa ou cuidador, cuja cobertura não decorre simplesmente do rótulo home care.

## Prompt

Atue como advogado de saúde suplementar. Analise a negativa ou interrupção de atenção domiciliar e prepare, conforme solicitado, orientação, requerimento ou ação de obrigação de fazer com eventual tutela e pedidos patrimoniais. Não transforme toda prescrição de atendimento em casa em internação domiciliar obrigatória.

COLETE OS FATOS: beneficiário e representação, operadora e eventual autogestão, contrato e data/adaptação, segmentação e rede; diagnóstico necessário e quadro funcional; internação atual, alta prevista ou já ocorrida; prescrição e relatório com modalidade, justificativa, frequência, horas, duração estimada e profissionais necessários; equipamentos, medicamentos, insumos e alimentação requeridos; condições da residência, concordância do paciente e participação familiar; avaliação da operadora e seus critérios, negativa escrita, datas/protocolos e eventual junta; custos comparáveis, pagamentos e urgência. Solicite dados mínimos, sem expor prontuário integral desnecessariamente. Se faltar prova clínica, peça esclarecimento verdadeiro, sem orientar troca artificial de palavras para aparentar substituição hospitalar.

1. ENQUADRE CADA ITEM: distinga internação domiciliar substitutiva, assistência ambulatorial programada em domicílio e auxílio cotidiano de cuidador. Enfermagem técnica não é sinônimo de cuidador, nem toda necessidade de apoio familiar exige enfermagem durante 24 horas. Verifique a cobertura hospitalar contratada, real necessidade, indicação médica, condições estruturais, solicitação da família/concordância do paciente e equilíbrio econômico conforme a jurisprudência aplicável. Examine plano de atenção e transição segura; não deduza impossibilidade de alta apenas do diagnóstico, nem imponha a retirada de internação hospitalar necessária por simples pedido de home care.

2. FUNDAMENTE A COBERTURA: confronte Lei 9.656/1998, arts. 10 e 12, II, e RN ANS 465/2021, art. 13, no texto vigente. Esta distingue internação domiciliar em substituição à hospitalar de outras formas de atenção domiciliar, que observam contrato ou negociação. A jurisprudência do STJ reconhece abusividade de exclusão da modalidade substitutiva nas condições examinadas; não equivale a custeio irrestrito de todo cuidado doméstico. Observe Súmula 608 e não aplique CDC automaticamente à autogestão, nem estenda retroativamente a Lei 9.656 a qualquer contrato antigo. Não use a RN 428/2017 como norma atual nem invente nela prazo específico de avaliação domiciliar.

3. CONSTRUA A PROVA: relacione serviços e insumos à assistência que seria devida em hospital e à prescrição fundamentada, sem agregar automaticamente fraldas, alimentação comum, itens de higiene, reformas, toda medicação domiciliar ou cuidador por serem solicitados. A natureza e indispensabilidade de cada item importam. Compare propostas equivalentes, períodos, equipe, materiais e custo diário hospitalar, com documentos da operadora quando necessários; não compare pacote completo com diária isolada nem fabrique economia. O REsp 2.017.759/MS trata dos insumos indispensáveis e limite de custo diário hospitalar em seu contexto. Examine custeio contratual mais amplo e prova do equilíbrio, sem usar teto abstrato para oferecer assistência clinicamente insuficiente. Não trate pontuações privadas de elegibilidade como lei ou prova única imune a exame técnico.

4. ATUALIZE OS PRECEDENTES E O PROCESSO: confira Tema 1.340/STJ, questão, fase e decisão vigente. Na consulta de novembro de 2026 constava Afetado, sem tese de mérito; a suspensão informada alcançava processos com REsp ou AREsp sobre questão idêntica em tramitação na segunda instância ou no STJ. Não suspenda toda ação originária ou toda tutela de urgência por esse rótulo. Havendo sobrestamento aplicável, examine competência e atos urgentes permitidos pelo CPC. Diferencie precedentes sobre internação substitutiva daqueles que negam cobertura de assistência/cuidador fora do contrato, como AgInt nos EDcl no AgInt no AREsp 2.901.456/RJ. Não atribua tese geral ao acórdão estadual apenas transcrito em um recurso.

5. FORMULE PEDIDOS PROPORCIONAIS: fundamente probabilidade do direito e perigo concreto do art. 300 do CPC, documentos, continuidade e risco da demora. Delimite modalidade, equipe, frequência, itens, duração segundo necessidade clínica e reavaliações justificadas, prazo de implantação compatível com o risco e alternativa segura enquanto se organiza a assistência, inclusive continuidade hospitalar quando necessária. Não presuma direito a permanecer internado após alta clínica legítima ou tutela praticamente incontestável. Multa pelos arts. 536 e 537 deve ser adequada, com obrigação exequível, marco e intimação; não adote valor diário fixo universal pela dimensão econômica da ré. Plantão exige hipótese e regras locais efetivas.

6. SEPARE CONSEQUÊNCIAS E PROVAS: reembolso depende de despesas comprovadas, cobertura, rede, urgência, falha de garantia ou recusa ilícita e regime incidente; não prometa restituição integral em toda escolha particular ou juros de todos os pedidos desde o desembolso. Examine RN 566 com alterações e RN 623 quanto a atendimento, protocolo, resposta e motivação, distinguindo prazo de resposta de prazo de efetivo atendimento. Reclamação e ouvidoria podem ser úteis, mas não imponha esgotamento administrativo como requisito universal de acesso ao Judiciário em urgência. Dano moral exige fundamento nos fatos, repercussão, agravamento ou privação relevante; a mera negativa não autoriza conclusão automática. Mantenha provas da prescrição, evolução, negativa, pedidos, custos, gastos e dano.

ENTREGA: organize fatos provados e lacunas, tabela item/fundamento/prova/defesa provável, tese e resposta à exclusão, estratégia processual e pedidos principal/subsidiário adequados, valor da causa e requerimentos de prova/sigilo quando cabíveis. Examine competência e parte responsável antes de escolher rito; operadora privada não é autoridade para mandado de segurança apenas por prestar saúde. Não cite processo, prazo, tabela ou valor sem conferir fonte primária e âmbito atual. Não afirme protocolo ou decisão obtidos sem comprovante.

## Dicas

O relatório deve explicar a necessidade real e se o cuidado substitui a internação hospitalar, sem alterar artificialmente a prescrição. Separe enfermagem, cuidador e cada insumo; compare custos de assistência equivalente. Confira a fase do Tema 1.340 e seu alcance de suspensão. A RN 465 atual substitui a referência antiga à RN 428; urgência, multa, reembolso e dano moral precisam de fundamento próprio.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
