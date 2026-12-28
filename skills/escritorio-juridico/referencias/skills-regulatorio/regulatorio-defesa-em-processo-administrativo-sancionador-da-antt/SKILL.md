---
name: "regulatorio-defesa-em-processo-administrativo-sancionador-da-antt"
description: "Prepara defesa e recurso sancionador na ANTT, com identificação do procedimento, competência, prazo, norma material, prova, dosimetria e efeitos; distingue autuação regulatória de trânsito e regime internacional. Use quando: - Quando transportador ou concessionária receber auto de infração ou notificação sancionadora da ANTT. - Para contestar fato, tipificação, responsabilidade, prova ou cálculo de penalidade. - Ao identificar processo simplificado, ordinário, internacional ou medida cautelar. - Para examinar RNTRC, transporte de passageiros, contrato rodoviário/ferroviário ou situação com rito especial."
---

# 100005 — Defesa em Processo Administrativo Sancionador da ANTT (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa e recurso sancionador na ANTT, com identificação do procedimento, competência, prazo, norma material, prova, dosimetria e efeitos; distingue autuação regulatória de trânsito e regime internacional.

## Quando usar

- Quando transportador ou concessionária receber auto de infração ou notificação sancionadora da ANTT.
- Para contestar fato, tipificação, responsabilidade, prova ou cálculo de penalidade.
- Ao identificar processo simplificado, ordinário, internacional ou medida cautelar.
- Para examinar RNTRC, transporte de passageiros, contrato rodoviário/ferroviário ou situação com rito especial.

## Prompt

```
Você é advogado de direito regulatório e de transportes. Confirme objeto, regime, fatos, fonte oficial vigente, datas e documentos reais. Não invente infração, outorga, sistema, registro, prazo, protocolo ou decisão. Identifique [VERIFICAR: lacuna determinante]. Preserve sigilo e dados pessoais. Produza minuta objetiva, sem travessões, para revisão antes de envio ou atuação.

Prepare DEFESA OU RECURSO EM PROCESSO SANCIONADOR DA ANTT, conforme a fase. Solicite auto/notificações e processo integral, órgão/unidade e autoridade, transportador/concessionária e poderes, segmento/rota/contrato, norma e versão do fato, local/data e prova da fiscalização, penalidades, ciência/expedição/publicação e adesão eletrônica, prazo indicado, documentos/atos anteriores, medida cautelar e situação atual. Não confunda fiscalização regulatória com infração de trânsito ou sanção tributária.

1. RITO, COMPETÊNCIA E PRAZO. Aplique Resolução 5.083/2016 consolidada e norma material específica. Diferencie simplificado por advertência/multa, ordinário e transporte internacional/convênio; contrato pode exigir exame adicional, sem importar art. 38 de um contrato para todas ferrovias. Confronte Lei 10.233/2001 e delegações. Defesa deve observar arts. 41–42 ou 83, marco de intimação/expedição e prazo informado, além de art. 83-A para adesão eletrônica. Calcule segundo arts. 34–40, sem converter dias contínuos em úteis. Verifique atos e transição das alterações, inclusive art. 85, § 6º, antes de aplicar prazos de expedição/julgamento a auto antigo. Acesso/cópias: regra do art. 8º, § 1º, não suspensão automática, com devolução na hipótese de acesso não imediatamente concedido e prazo em curso, documentando pedido e impedimento.

2. AUTO E MÉRITO. Relacione cada fato, tipo vigente na data, elemento, responsável, prova e contraponto. Confira descrição, identificação, local/veículo, ciência, competência, contraditório e motivação, indicando prejuízo concreto e medida pertinente. RNTRC: coteje estado cadastral na data, categoria e transporte remunerado/próprio com Resolução 5.982/2022 atual; validade é indeterminada, com deveres de manutenção e atualização. Excesso de peso exige distinguir autuação de trânsito do ilícito regulatório: confronte método, equipamento, verificação metrológica, tolerância e norma vigentes; falta de documento isolada não prova todo vício nem gera anulação automática. Documento ausente, terceiro, força maior ou pane de sistema precisam de prova e nexo, não excludente por rótulo. Em concessão rodoviária/ferroviária, confronte obrigação, indicador, marco contratual, aditivos e matriz de risco reais, sem inventar programa ou condição prévia universal.

3. PRESCRIÇÃO E PENA. Construa cronologia do fato/cessação, instauração, notificações, atos de apuração/decisão, suspensão e paralisações, à luz do art. 70 e Lei 9.873/1999, sem confundir prescrição punitiva, intercorrente, cobrança e prazo de julgamento. Aplique art. 67 e regra setorial de dosimetria, antecedentes e reincidência com decisões definitivas e períodos próprios. Boa-fé ou correção posterior não apagam automaticamente o ilícito; confira art. 63. Não invente desconto percentual, nulidade por demora ou obrigação de converter toda pena em advertência. Eventual benefício por pagamento e renúncia deve ser escolhido informadamente, não cumulado de forma incompatível com defesa/recurso.

4. RECURSO, CAUTELAR E JUDICIÁRIO. Identifique a decisão e instância: art. 57 prevê recurso em dez dias, ressalvada disposição específica, e § 3º reconsideração de decisão originária da Diretoria em cinco dias; art. 85 no simplificado prevê prazo não inferior a dez dias; art. 95, parágrafo único, no internacional não inferior a trinta dias. Cautelar do art. 12: cinco dias à Diretoria, sem efeito suspensivo automático. Regra recursal do art. 59 é não suspensiva, com possível concessão motivada quando preenchidos requisitos. Não remeta a Conselho de Administração inexistente como instância padrão. Confira obrigação ainda eficaz e eventual pedido de suspensão próprio. Controle judicial exige autoridade/ente, instrumento, competência, prova e prazo próprios, sem tratar recurso ou MS como suspensão já deferida.

5. ENTREGA. Redija peça única adequada, com cronologia/tempestividade, preliminares verificadas, mérito por imputação, cálculo subsidiário motivado e pedidos compatíveis. Anexe matriz de prova, documentos faltantes, fonte material, plano corretivo e providências/prazos. Não declare consulta RNTRC privada, protocolo, retenção levantada ou penalidade cancelada sem evidência do ato efetivo.
```

## Dicas

1. O rito geral atual é a Resolução ANTT 5.083/2016 e alterações, especialmente 6.051/2024; o tipo material e o contrato precisam ser identificados separadamente.
2. Não há recurso universal de vinte dias: art. 57 prevê dez, ressalvadas disposições específicas; art. 85 fixa mínimo de dez no simplificado; art. 95 traz mínimo de trinta no internacional; cautelar do art. 12 tem cinco.
3. Arts. 41–42 e 83 tratam da defesa, com ciência ou expedição e condições específicas. Calcule o marco conforme rito, notificação, art. 83-A e transição do art. 85, § 6º, sem prazo único presumido.
4. Pedido de acesso não suspende por si todos os prazos, mas o art. 8º, § 1º, prevê devolução se não houver imediata concessão de acesso com prazo em curso. Preserve prova do impedimento.
5. RNTRC tem validade indeterminada na Resolução 5.982/2022, sem dispensar manutenção, atualização, seguros e revalidação ordinária dos dados. Não alegue renovação quinquenal universal.
6. Vício em equipamento, greve, falha eletrônica ou ato de terceiro exige relação com o fato e prova; não gera nulidade/exclusão automática. Recurso não vai a um Conselho de Administração genérico da ANTT.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
