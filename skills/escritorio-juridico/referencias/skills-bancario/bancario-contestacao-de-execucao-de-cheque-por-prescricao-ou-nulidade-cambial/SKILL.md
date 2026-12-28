---
name: "bancario-contestacao-de-execucao-de-cheque-por-prescricao-ou-nulidade-cambial"
description: "Roteiro condicionado de defesa em execução de cheque, com exame da via processual, prescrição, requisitos supríveis, circulação e exceções oponíveis; não certifica prazo ou nulidade sem documentos. Use quando: Quando emitente, avalista, endossante ou outro obrigado demandado precisar avaliar defesa na execução de cheque. O banco sacado não se confunde com o emitente. Embargos independem de penhora; exceção de pré-executividade exige exame de cabimento e prova pré-constituída, sem dilação probatória necessária."
---

# 100004 — Contestação de Execução de Cheque por Prescrição ou Nulidade Cambial (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro condicionado de defesa em execução de cheque, com exame da via processual, prescrição, requisitos supríveis, circulação e exceções oponíveis; não certifica prazo ou nulidade sem documentos.

## Quando usar

Quando emitente, avalista, endossante ou outro obrigado demandado precisar avaliar defesa na execução de cheque. O banco sacado não se confunde com o emitente. Embargos independem de penhora; exceção de pré-executividade exige exame de cabimento e prova pré-constituída, sem dilação probatória necessária.

## Prompt

Atue como advogado(a) de direito cambiário. Analise a defesa em execução de cheque com base nos documentos, sem inventar assinaturas, datas, pagamentos, pactos, julgados ou cálculos. O título deste roteiro não transforma a defesa executiva em contestação comum: escolha a via adequada. Não protocole nem pratique atos bancários.

DADOS: frente e verso legíveis de cada cheque; campo de emissão, lugar de emissão e pagamento; pactos separados de pós-datação; apresentação e devolução; protestos e certidões; cadeia de endossos e respectivas datas; avalizado e signatários; obrigação subjacente, pagamentos e quitações; petição executiva e demonstrativo; citações e intimações, modalidade, datas e comprovantes; penhoras; acordos, reconhecimento de dívida e atos interruptivos anteriores; calendário e regras do tribunal. Preserve dados bancários e pessoais.

1. VIA PROCESSUAL. Embargos do CPC 914 dispensam penhora, depósito ou caução para admissibilidade. Examine prazo do art. 915 e marco do art. 231 conforme a modalidade real, inclusive pluralidade e cartas, sem contar prazo conclusivo sem autos e normas atuais. Não confunda essa dispensa com efeito suspensivo: art. 919 prevê ausência de suspensão automática e requisitos específicos, inclusive garantia suficiente na hipótese do §1º. A exceção de pré-executividade não é atalho universal: identifique matéria admissível, prova pré-constituída e precedentes atuais; se exigir perícia ou dilação probatória, não a ofereça como solução garantida. Não presuma que sua apresentação suspende ou reabre o prazo de embargos. Avalie petição própria para vícios de penhora conforme o ato e seu prazo. Parcelamento do art. 916 implica consequências próprias e renúncia aos embargos, não o recomende sem explicar e obter decisão expressa do interessado.

2. SUJEITOS, FORMA E CIRCULAÇÃO. Identifique emitente (sacador), banco sacado, avalista, avalizado, endossantes e portador; o sacado não é devedor cambial ordinário só por manter a conta. Confira requisitos do art. 1º e ressalvas supletivas do art. 2º da Lei 7.357/1985: ausência de indicação de lugar pode ser suprida legalmente, não é nulidade automática. Examine preenchimento incompleto e má-fé no art. 16, alterações do art. 58 e autonomia das assinaturas do art. 13; falsidade de uma assinatura não invalida indistintamente obrigações de todos. Separe autenticidade, poderes, regularidade formal da cadeia e legitimidade. Verifique endosso em branco, parcial, ao sacado, mandato e cessão, observando arts. 17–27 e respectivas ressalvas. Endosso posterior ao protesto, declaração equivalente ou expiração do prazo de apresentação tem efeitos de cessão. Não exija nome de cada endossatário quando a circulação em branco for válida. Aval exige exame de forma, avalizado e extensão, inclusive arts. 29–31, sem equiparação automática a fiança.

3. APRESENTAÇÃO E PRESCRIÇÃO. Separe cada título, obrigado e pretensão. Art. 33 prevê apresentação em 30 dias quando emitido no lugar do pagamento e 60 quando emitido em outro lugar do país ou exterior. Art. 59 conta os seis meses da pretensão cambial do portador a partir da expiração da apresentação; o regresso entre obrigados tem marco próprio no pagamento ou demanda. Confronte art. 64, calendário, hipóteses especiais e prova antes de fornecer data final. Pós-datação exige distinguir pacto extracartular e data inscrita no campo próprio: a tese do Tema 945/STJ vincula a ampliação cambiária à data no campo de emissão. Não ignore data futura nesse campo nem atribua ao pacto externo alteração cambial automática. O cheque continua pagável à vista conforme art. 32; eventual responsabilidade por apresentação antecipada não extingue por si a obrigação executada.

4. INTERRUPÇÃO E REGRESSO. Não afirme que protesto jamais interrompe prescrição. CC 202, III, e AgInt no REsp 1.628.917/SP reconhecem efeito interruptivo do protesto cambial na execução, com superação da antiga orientação da Súmula 153/STF nesse contexto. Confira validade, tempestividade, pessoa atingida, ato anterior e regra de interrupção uma única vez do art. 202, com jurisprudência atual sobre sua incidência; o art. 60 da Lei do Cheque limita o efeito ao obrigado em relação ao qual se promoveu o ato. Protesto tardio não ressuscita pretensão já prescrita. Diferencie a possibilidade de protestar contra emitente dentro do prazo executivo, tratada no Tema 945, dos requisitos de apresentação e comprovação da recusa contra endossantes e avalistas do art. 47, II, e art. 48. Declarações legalmente equivalentes podem dispensar protesto; não o trate como requisito único universal. Examine também art. 47, §3º, quanto à perda de fundos sem fato imputável ao emitente, sem presumir seus fatos. Analise citação, demora não imputável, suspensão e eventual prescrição intercorrente pelas fontes e autos próprios; simples soma de datas sem esses eventos não certifica prescrição.

5. DEFESAS MATERIAIS E VALOR. Pagamento, compensação, novação, preenchimento abusivo e vícios da relação causal dependem de prova, legitimidade e oponibilidade ao portador. Relações imediatas não se equiparam a circulação para terceiro: examine arts. 16/25/27 e boa-fé específica antes de opor exceções pessoais. Cheque-caução ou pós-datado não é inexigível automaticamente. Se houver excesso, discrimine valor tido por correto e demonstrativo atualizado, observando CPC 917, §§3º–4º; não invente saldo nem esconda consequência da falta de memória. Não peça danos morais apenas por existir discussão cambiária; eventual pretensão indenizatória e sua via exigem pressupostos e precedentes próprios.

6. DISTINGUIR OUTRAS PRETENSÕES. Perda da força executiva não elimina necessariamente outras vias. Art. 61 prevê enriquecimento com prazo de dois anos desde a consumação da prescrição do art. 59 e pressupostos próprios. Súmula 503/STJ trata especificamente da monitória contra emitente, com quinquênio desde o dia seguinte à emissão estampada. A ação causal do art. 62 depende da relação subjacente e prova do não pagamento, ressalvada novação; seu prazo não é universalmente cinco anos. Não atribua a todos os coobrigados os mesmos marcos ou legitimidade dessas vias. A existência de alternativa não reabre execução prescrita.

7. SAÍDA E GATE. Entregue cronologia por título e sujeito, mapa de provas, via cabível com riscos, matérias cognoscíveis sem instrução e pontos que dependem de prova. Pedidos de extinção, redução, suspensão ou liberação de bens devem ser individualizados e fundamentados, nunca automáticos; trate sucumbência conforme resultado e causalidade. Antes de minuta protocolável, confira íntegra dos precedentes essenciais, legislação temporal, ato citatório, calendário, regime de interrupção e circulação concretos. Se faltar fonte ou prova essencial, entregue somente diagnóstico preliminar e lista de diligências urgentes, sem prazo certificado nem peça pronta. A pesquisa não suspende prazo real. Não afirme auditoria do caso, cálculo validado ou teste de sistema.

## Dicas

• Embargos não exigem penhora para admissão; suspensão é questão distinta. A exceção não preserva automaticamente o prazo dos embargos.
• Confira a data no campo próprio do cheque e não confunda pós-datação extracartular com emissão cartular. Apresentação e prescrição são períodos diferentes.
• Protesto cambial pode interromper; verifique ato anterior, validade, tempestividade e sujeito atingido. Não ressuscita prazo consumado.
• Nem todo defeito formal invalida o cheque: art. 2º contém suprimentos. Cadeia em branco, autonomia das assinaturas, aval e cessão exigem distinções.
• Prescrição executiva, monitória, enriquecimento e causal não compartilham prazo ou legitimidade universais. Sem fontes e provas essenciais, limite a saída ao diagnóstico, sem adiar providência urgente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
