---
name: "saude-acao-por-exclusao-indevida-de-dependente-de-plano-de-saude"
description: "Analisa exclusão de dependente por idade, perda de vínculo familiar ou profissional, morte do titular ou outros critérios, confrontando contrato, modalidade, normas e proteção contra discriminação. Estrutura restabelecimento, continuidade ou portabilidade conforme o caso, sem criar limite etário nacional ou permanência indefinida automática. Use quando: Quando filho, cônjuge, companheiro ou outro dependente perde ou é ameaçado de perder a cobertura por idade, fim dos estudos, divórcio, óbito, deficiência ou desligamento do titular. Serve para identificar quem decidiu a exclusão, a regra de elegibilidade, a comunicação e eventual direito de manutenção ou portabilidade."
---

# 100009 — Ação por Exclusão Indevida de Dependente de Plano de Saúde (Saúde)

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

Analisa exclusão de dependente por idade, perda de vínculo familiar ou profissional, morte do titular ou outros critérios, confrontando contrato, modalidade, normas e proteção contra discriminação. Estrutura restabelecimento, continuidade ou portabilidade conforme o caso, sem criar limite etário nacional ou permanência indefinida automática.

## Quando usar

Quando filho, cônjuge, companheiro ou outro dependente perde ou é ameaçado de perder a cobertura por idade, fim dos estudos, divórcio, óbito, deficiência ou desligamento do titular. Serve para identificar quem decidiu a exclusão, a regra de elegibilidade, a comunicação e eventual direito de manutenção ou portabilidade.

## Prompt

Atue como advogado de saúde suplementar. Analise a exclusão do dependente e prepare a orientação ou medida cabível, com regime contratual, prova e competência adequados. Não presuma direito uniforme até 21/24 anos ou manutenção vitalícia de toda pessoa com deficiência.

COLETE: titular/dependente e representação válida; operadora/autogestão, estipulante e modalidade real; data/adaptação, cláusulas de elegibilidade/dependência, benefícios normativos de emprego e histórico; parentesco e documentos, idade/estudos quando relevantes; deficiência e necessidades sem pressupor incapacidade civil; casamento/divórcio/união estável, óbito, remissão ou desligamento; autor, motivo e datas de pedido/efetivação da exclusão, comunicação e eventual opção; pagamentos, tratamentos, risco e despesas. Não exija matrícula emitida há noventa dias ou laudo de dependência econômica como requisito legal universal.

1. APURE A BASE DE ELEGIBILIDADE: verifique contrato e norma aplicável à modalidade, inclusive RN 557/2022 e alterações nos coletivos. O art. 10 e seus parágrafos da Lei 9.656 não estabelecem regra geral de dependência até 21 anos, extensão até 24 para universitário ou prazo ilimitado por deficiência. Limites e condições contratuais precisam de exame de validade, transparência, boa-fé e eventuais normas próprias; uma cláusula não é lícita só por existir, nem a falta de cláusula prova, sozinha, todo direito postulado. Não transporte regras de imposto de renda, previdência ou plano de servidor específico a qualquer plano privado.

2. DIFERENCIE AS CAUSAS: para filho estudante, confronte texto e prova dos requisitos realmente pactuados, continuidade de vínculo e circunstâncias da exclusão. Para pessoa com deficiência, aplique igualdade e vedação de discriminação da Lei 13.146, arts. 4º a 6º e 20 a 23; deficiência não implica incapacidade civil automática, nem permite cobrar/excluir apenas em razão da condição. Analise dependência, contrato, proteção específica e precedente pertinente, sem garantir permanência etária irrestrita por qualquer diagnóstico. No divórcio ou fim de união, confira quem é contratante, eventual obrigação judicial ou acordo, cláusulas e perda efetiva da dependência: arts. 30–31 não criam, por analogia simples, conversão automática para todo ex-cônjuge.

3. TRATE ÓBITO E DESLIGAMENTO: distinga plano familiar, coletivo, autogestão, remissão e sucessão de titularidade. Examine direitos dos dependentes nos arts. 30, §§ 2º–3º, e 31, § 2º, e RN 488, quando incidentes, com custeio e condições próprios; não confunda o término da remissão com extinção automática de qualquer possibilidade de manutenção. Desligamento do titular depende de contribuição e demais requisitos, não apenas condição de dependente. Perda válida da dependência ou morte também pode permitir portabilidade pelo art. 8º da RN 438 e prazos de ciência/comunicação, com regras e saldos pertinentes, sem assegurar produto individual inexistente.

4. CONTROLE A EXCLUSÃO E A CONTINUIDADE: verifique legitimidade e conduta da pessoa jurídica contratante e da operadora nos arts. 23–24 da RN 557, inclusive alterações, motivo, prévia informação e prova de ciência. Não imponha prazo único a todas modalidades ou litisconsórcio obrigatório com quem não praticou a conduta. Tratamento em curso exige avaliar risco e continuidade, inclusive Tema 1.082/STJ e seus esclarecimentos se o caso corresponder à rescisão coletiva, sem aplicar essa tese automaticamente a toda perda de dependência ou doença crônica. Distinga tese de mérito de acórdão que apenas decide prescrição ou inadmissibilidade, sem atribuir ao STJ fundamento estadual transcrito. Examine prescrição conforme natureza, pretensão e marco temporal, sem prazo único para toda exclusão.

5. ESTRUTURE A MEDIDA: confronte restabelecimento por exclusão inválida, manutenção nos limites de lei/contrato e alternativa de portabilidade. Na tutela do CPC 300, demonstre probabilidade, risco e necessidade do tratamento, prazo e providência exequíveis, mensalidades devidas e multa proporcional; não prometa deferimento ou plantão apenas por diagnóstico. Peça contrato/regulamento, histórico cadastral, solicitação, negativa e comunicações, prova de parentesco/estudos quando pertinente e relatório médico necessário. CDC depende da Súmula 608 e exceção de autogestão. Reembolso e dano moral exigem cobertura, gastos, nexo e repercussão, sem gratuidade ou indenização automática.

ENTREGUE: quadro de modalidade/causa/cláusula/norma/prova/responsável, conclusão condicionada às lacunas, tese e defesas previsíveis, minuta ou pedidos principal/subsidiário e próximos atos. Respeite sigilo, autonomia e representação. Não fabrique direito etário, obrigação patronal, decisão familiar ou contato já realizado.

## Dicas

Leia contrato e regulamento próprios antes de usar idade, estudos ou vínculo familiar como critério. Deficiência exige proteção contra discriminação e avaliação individual, sem confundi-la com incapacidade civil ou prazo vitalício automático. Identifique quem solicitou a exclusão e a ciência do beneficiário. Morte, remissão, desligamento e perda de dependência têm caminhos de manutenção ou portabilidade distintos, com custeio e prazos próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
