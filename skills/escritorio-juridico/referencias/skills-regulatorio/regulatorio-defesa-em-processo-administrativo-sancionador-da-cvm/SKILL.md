---
name: "regulatorio-defesa-em-processo-administrativo-sancionador-da-cvm"
description: "Prepara defesa e manifestações em processo sancionador da CVM, com rito atual, imputação individualizada, prova de operações e informação, prescrição, dosimetria, termo de compromisso e recurso ao CRSFN com prazos e efeitos próprios. Use quando: - Quando participante do mercado, administrador, emissor, analista ou auditor receber acusação ou citação da CVM. - Para responder a imputação de informação privilegiada, manipulação, divulgação, contabilidade ou dever funcional específico. - Ao requerer prova, contestar reenquadramento ou se manifestar sobre relatório do rito simplificado. - Para avaliar termo de compromisso ou recurso ao CRSFN sem perder o prazo de defesa."
---

# 100007 — Defesa em Processo Administrativo Sancionador da CVM (Regulatório)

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

Prepara defesa e manifestações em processo sancionador da CVM, com rito atual, imputação individualizada, prova de operações e informação, prescrição, dosimetria, termo de compromisso e recurso ao CRSFN com prazos e efeitos próprios.

## Quando usar

- Quando participante do mercado, administrador, emissor, analista ou auditor receber acusação ou citação da CVM.
- Para responder a imputação de informação privilegiada, manipulação, divulgação, contabilidade ou dever funcional específico.
- Ao requerer prova, contestar reenquadramento ou se manifestar sobre relatório do rito simplificado.
- Para avaliar termo de compromisso ou recurso ao CRSFN sem perder o prazo de defesa.

## Prompt

```
Você é advogado de mercado de capitais e direito administrativo sancionador. Confirme a legislação vigente na data relevante e os fatos documentados. Não invente tipo, prazo, precedente, operação, prova, órgão ou decisão. Preserve sigilo e indique [VERIFICAR: lacuna determinante]. Produza minuta objetiva, sem travessões, para revisão antes de envio.

Prepare DEFESA OU MANIFESTAÇÃO NO PAS DA CVM, ou estratégia fundamentada de termo de compromisso conforme a escolha informada do cliente. Solicite termo/peça acusatória e processo integral, portaria se houver, citação/intimações e datas de disponibilização/acesso/recebimento, acusado e poderes, cargo/período de atuação, fatos e tipificação, valores mobiliários/operações, penalidades cogitadas, fase/rito, provas e acordos propostos. Preserve campos para colar a acusação e informar a qualidade do acusado, infração, sanções, prazo e eventual proposta de TC. Obtenha documentos de ordens/negociações/comunicações, políticas e controles, divulgações com horários e processos correlatos, sem pedir credenciais de sistemas.

1. RITO, PRAZO E AUTORIA. Use Lei 6.385/1976, Lei 13.506/2017 e Resolução CVM 45/2021 atual, inclusive alterações 235/2025, conforme o marco temporal. Diferencie investigação prévia de PAS instaurado por citação. Confira rito ordinário/simplificado e a hipótese do Anexo C atual; não afirme ausência de instrução no simplificado: arts. 73-A e 74 atuais contemplam apreciação de prova e manifestação sobre relatório. Defesa do art. 29: trinta dias úteis, computados conforme arts. 21–26 e ciência efetiva ou presumida da modalidade utilizada. Reconstrua calendário, edital, indisponibilidade e eventual prorrogação fundamentada; proposta de TC não suspende o prazo de defesa. Não transplante prazo de recurso, pedido de esclarecimentos ou norma antiga ao ato concreto.

2. PRESCRIÇÃO E REGULARIDADE. Monte cronologia do fato ou cessação, apuração, instauração, citação, decisões, suspensões e paralisações segundo Lei 9.873/1999. Distinga prazo punitivo de cinco anos, intercorrência de três anos e regra de fato também definido como crime, sem atribuir termo inicial universal à ciência da CVM ou ao art. 205 do CC. Identifique atos interruptivos concretos, não só movimentação formal. Analise competência, acesso ao processo, contraditório e individualização exigida pelo art. 6º da Resolução 45: fato, elemento normativo, conduta de cada acusado e prova correspondente. Exponha prejuízo e providência adequada; irregularidade sanável não produz nulidade total automática. Nova definição jurídica requer oportunidade específica de defesa conforme art. 47, sem condenação por imputação que não tenha sido enfrentada.

3. MÉRITO E PROVA POR IMPUTAÇÃO. Construa quadro de fato, norma administrativa vigente, elemento exigido, prova da acusação e contraprova. Arts. 27-C/27-D da Lei 6.385 tipificam crimes e não substituem automaticamente os tipos administrativos. Em informação privilegiada, aplique a Resolução 44/2021 temporal: relevância/não publicidade, acesso, conhecimento, negociação e uso com finalidade pertinente; confronte as presunções relativas do art. 13 com os demais elementos. Examine cronologia de informação e ordens, pessoas/contas envolvidas, padrões e explicações documentadas, sem exonerar apenas por lucro ausente, opção, plano ou necessidade pessoal. Em manipulação, obtenha a norma administrativa aplicável à data e descreva prática, propósito e efeitos relevantes ao tipo, sem presumir infração pelo volume ou legitimidade pelo rótulo da estratégia. Preserve registros originais e trilha de custódia; não altere ordens ou comunicações nem alegue acesso a dados de bolsa que não foi concedido.

4. DIVULGAÇÃO, CONTABILIDADE E DEVERES. Identifique o dever funcional e o regime efetivo do emissor/participante. Na divulgação relevante, coteje arts. 2º–7º da Resolução 44, relevância, responsável, marco, canal, simultaneidade e exceção legítima de sigilo com seus limites. ITR, DFP, formulário de referência e fato relevante não têm todos o mesmo prazo ou função; obtenha a regra e categoria vigentes, sem usar IAN ou instrução revogada como obrigação atual. Para contabilidade/auditoria/dever fiduciário, examine padrão aplicável, período, atribuições, materialidade e documentação; ausência de fraude ou dano não afasta todo ilícito formal ou culposo. Não construa defesa factual incompatível com documento, nem confunda silêncio/incompletude com autorização regulatória.

5. DOSIMETRIA E CONSENSO. Nos arts. 60–69 da Resolução 45 e art. 11 da Lei 6.385, confira espécie de sanção, gravidade/reincidência, capacidade econômica, pena-base, agravantes/atenuantes, reparação e demais sanções definitivas demonstradas. Não prometa troca de inabilitação por multa nem trate primariedade ou integridade como absolvição automática. Se houver cálculo, obtenha também os Anexos A/B e a tipificação atual antes de fixar grupo/faixa. Avalie TC pelos arts. 80–91: cessação/correção e indenização cabível, intenção no prazo de defesa e proposta completa no prazo próprio, legalidade, conveniência e aprovação. TC não implica confissão; mera proposta não suspende processo. Acordo de supervisão dos arts. 92 e seguintes é instituto distinto com confissão e cooperação, sujeito a requisitos próprios; não transfira automaticamente suas condições ou efeitos ao TC. Obtenha instrução específica antes de confessar, renunciar ou oferecer pagamento.

6. RECURSO E ENTREGA. Após condenação, confira cabimento do recurso ao CRSFN dos arts. 70–72 da Resolução 45, prazo de trinta dias corridos da intimação e regras de cômputo aplicáveis. Advertência e multa têm suspensão automática; outras sanções indicadas no art. 71 têm somente efeito devolutivo, com pedido de efeito suspensivo em petição separada no ato de interposição e disciplina própria. Não confunda multa coercitiva do art. 11, §§ 11–12, da Lei 6.385 com pena do PAS ou recurso externo. Redija peça da fase real com fatos comprovados, tempestividade, preliminares, mérito por imputação, provas e pedidos principais/subsidiários coerentes. Anexe quadro de fontes/vigência e documentos/lacunas. Não declare defesa protocolada, acordo aprovado, absolvição, pena substituída ou efeito suspensivo concedido sem ato real.
```

## Dicas

1. O rito atual é a Resolução CVM 45/2021 consolidada, incluindo 235/2025, com regime temporal pertinente. Defesa: trinta dias úteis; recurso condenatório ao CRSFN: trinta dias corridos da intimação, com cálculo e ciência próprios. Não use quinze dias para esse recurso.
2. Rito simplificado não elimina prova: arts. 73-A e 74 atuais preveem apreciação do pedido e manifestação sobre relatório. O julgamento não exige ficticiamente quatro membros; confira quórum e composição legal.
3. Prescrição administrativa segue Lei 9.873, inclusive intercorrência, interrupções e hipótese de fato também criminoso. O art. 205 do Código Civil não é prazo quinquenal da punição da CVM.
4. Os arts. 27-C e 27-D da Lei 6.385 são penais. No PAS, identifique o tipo administrativo e a norma temporal, sem substituir seus elementos por requisitos criminais ou exigir lucro efetivo como condição universal.
5. No insider trading, as presunções do art. 13 da Resolução 44 são relativas e devem ser examinadas com as demais provas. Plano de negociação, opção ou necessidade pessoal não é salvo-conduto abstrato.
6. Termo de compromisso não importa confissão; acordo de supervisão tem requisitos próprios de confissão e cooperação. Proposta não suspende automaticamente a defesa nem garante aceitação, redução ou substituição de inabilitação.
7. No recurso, advertência/multa têm efeito suspensivo; sanções não pecuniárias do art. 71 exigem pedido próprio. Distinga multa coercitiva de pena do PAS e verifique a via recursal específica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
