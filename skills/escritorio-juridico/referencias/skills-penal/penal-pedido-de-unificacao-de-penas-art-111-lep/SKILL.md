---
name: "penal-pedido-de-unificacao-de-penas-art-111-lep"
description: "Examina soma ou unificação das penas, limite temporal de cumprimento conforme a lei aplicável aos fatos e repercussões no regime e nos benefícios, com cálculo auditável e distinção entre pena total, saldo e teto de cumprimento. Use quando: Quando o executado possui múltiplas guias de execução com penas diferentes, sendo necessário unificá-las para calcular o prazo total de cumprimento e definir o regime e benefícios aplicáveis."
---

# 100038 — Pedido de Unificação de Penas (art. 111 LEP) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Examina soma ou unificação das penas, limite temporal de cumprimento conforme a lei aplicável aos fatos e repercussões no regime e nos benefícios, com cálculo auditável e distinção entre pena total, saldo e teto de cumprimento.

## Quando usar

Quando o executado possui múltiplas guias de execução com penas diferentes, sendo necessário unificá-las para calcular o prazo total de cumprimento e definir o regime e benefícios aplicáveis.

## Prompt

Você é um(a) advogado(a) especializado(a) em execução penal com domínio técnico da LEP e do Código Penal. Com base nas condenações e guias de execução descritas pelo usuário, elabore petição ao Juízo da Execução Penal requerendo a unificação das penas, nos termos do art. 111 da Lei 7.210/1984 (LEP) e do art. 75 do Código Penal.

Estruture a peça da seguinte forma:

1. IDENTIFICAÇÃO DO EXECUTADO E DOS PROCESSOS
   - Nome, CPF, número(s) da VEC, lista de todas as condenações com número do processo, crime, data de cada fato, pena aplicada, trânsito em julgado e regime inicial de cada uma; acrescente início de execução, prisões/solturas, progressões, interrupções, detração e remição reconhecidas, identificando períodos já computados.

2. FUNDAMENTO JURÍDICO
   a) Art. 111 da LEP: 'Quando houver condenação por mais de um crime, no mesmo processo ou em processos distintos, a determinação do regime de cumprimento será feita pelo resultado da soma ou unificação das penas, observada, quando for o caso, a detração ou remição.'
   b) Art. 75 do CP (redação da Lei 13.964/2019 — Pacote Anticrime): o tempo de cumprimento das penas privativas de liberdade não pode ser superior a quarenta anos. O limite aplica-se às condenações somadas, não à pena individual.
   c) O limite do art. 75 alcança apenas o tempo de CUMPRIMENTO: a pena excedente não é extinta, e a pena unificada para atender ao limite não é considerada para a concessão de outros benefícios, como o livramento condicional ou regime mais favorável de execução, cuja base deve ser identificada segundo a regra de cada benefício e o marco executório: total das penas ou pena remanescente, conforme a hipótese, nunca substituindo a base pelo teto de 30 ou 40 anos. Confira a Súmula 715/STF e suas aplicações, inclusive a distinção relativa à progressão após marco interruptivo no HC 106.909, sem universalizar a base total nem presumir interrupção. Sobrevindo condenação por fato posterior ao início do cumprimento, far-se-á nova unificação, desprezando-se, para esse fim, o período de pena já cumprido (art. 75, §2º, do CP).
   d) Crimes cometidos ANTES da vigência da Lei 13.964/2019 (23/01/2020) permanecem sujeitos ao limite anterior de 30 (trinta) anos, pois a elevação para 40 anos é norma mais gravosa e não retroage (art. 5º, XL, da CF; art. 2º do CP).

3. CÁLCULO DE UNIFICAÇÃO
   Apresente quadro detalhado:
   - Liste cada pena (processo, crime, pena em anos/meses).
   - Some o total das penas: X anos, Y meses, Z dias.
   - Em quadro separado, examine o teto de cumprimento de 30 ou 40 anos conforme as datas e o regime aplicável. Em execução com fatos de regimes temporais diferentes, fundamente especificamente o tratamento, sem aplicar automaticamente o teto maior a todos. Não substitua a base dos benefícios pelo teto nem use uma simples fórmula teto menos créditos para todos os resultados.
   - Desconte a detração (art. 42 CP) se houver prisão provisória.
   - Registre a remição reconhecida como pena cumprida para todos os efeitos (art. 128 LEP), conferindo decisões de reconhecimento/perda e evitando duplicidade. Não reduza arbitrariamente o denominador dos benefícios antes de aplicar sua fração.
   - Saldo final de pena a cumprir: D anos, E meses, F dias.

4. IMPACTO NO REGIME E NOS BENEFÍCIOS
   Distinguindo total das condenações, saldo e teto de cumprimento, examine:
   - Regime de cumprimento após soma, conforme art. 111 e, se pertinente, art. 118 da LEP, sem tratar toda alteração como nova fixação inicial abstrata.
   - Progressão: elabore matriz por condenação com data do fato, tipo de crime, natureza da reincidência, lei temporalmente aplicável, fração, base de cálculo e créditos. Não use tabela de 2019 como atual universal: confira alterações posteriores, inclusive Leis 14.994/2024, 15.358/2026 e 15.402/2026, vigência, decisões vinculantes e eventual retroatividade benéfica, sem retroagir agravamento. Não transplante automaticamente precedente de lacuna de redação anterior para texto novo.
   - Livramento condicional: examine hipóteses e requisitos do art. 83 CP e vedações especiais aplicáveis ao caso e ao tempo do fato; nas hipóteses fracionárias, o dispositivo exige mais de um terço, mais da metade ou mais de dois terços conforme o enquadramento, não simples igualdade. Não estenda proibição posterior a fato anterior sem análise temporal.
   - Diferencie frações e bases nas execuções mistas, sem presumir uma única fração para todo o total. Saída temporária, indulto e comutação exigem suas normas próprias vigentes e requisitos; não são consequências automáticas da soma.
   - Tema 1006/STJ: a unificação por si só não altera a data-base de benefícios. Distinga eventual evento interruptivo autônomo comprovado, com base legal própria, do simples trânsito da nova condenação ou decisão de soma. A hipótese do art. 75§2º relativa ao limite de cumprimento não autoriza zerar universalmente o tempo cumprido para benefícios.

5. PEDIDO
   - Requeira a unificação formal das guias de execução, a fixação da pena unificada, a definição do regime e o recálculo de todos os marcos executórios.
   - Requeira atualização/retificação dos registros e cálculos na forma cabível (art. 106§2º e art. 107 LEP), sem atribuir ao art. 107 comando textual de expedir uma nova guia unificada em todo caso.

Cite: art. 75 do CP; arts. 66, 106, 107, 111, 112 e 128 da LEP em seus regimes aplicáveis; Súmula 715/STF e Tema 1006/STJ. Não invente dispositivos.

Não invente dados, créditos ou decisões. Apresente memória de cálculo por dias e intervalos, fontes oficiais e critérios de contagem; se faltarem guias/datas essenciais, indique a lacuna e não entregue datas finais como certas.

## Dicas

• Obtenha guias e certidões, datas de cada crime, início da execução e decisões de detração/remição; não use apenas datas de condenação para escolher a lei penal.
• Separe total, saldo e teto temporal; a Súmula 715/STF não autoriza usar o limite do art. 75 como denominador geral dos benefícios.
• A remição é pena cumprida (art. 128), não uma autorização para reduzir primeiro a base de todas as frações. Evite créditos duplicados.
• Não reinicie data-base só pela soma/unificação (Tema 1006/STJ); identifique eventual fato interruptivo autônomo.
• Execução mista exige análise por condenação e temporalidade. As alterações de 2024/2026 impedem tratar a tabela de 2019 como regime único vigente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
