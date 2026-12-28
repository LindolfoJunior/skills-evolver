---
name: "agrario-defesa-de-assentado-em-processo-de-cancelamento-de-titulo-de-concessao"
description: "Analisa imputação e possível resolução/cancelamento de instrumento de assentamento com obrigações, prova, período, contraditório e regularização cabível, sem alterar a verdade do negócio ou garantir permanência. Use quando: Quando há procedimento ou ato contra beneficiário doPNRA por abandono,cessão,uso,pagamento ou outra condição. Leia instrumento/processo e ciência para definir defesa, recurso ou ação e consequências reais."
---

# 100019 — Defesa de Assentado em Processo de Cancelamento de Título de Concessão (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa imputação e possível resolução/cancelamento de instrumento de assentamento com obrigações, prova, período, contraditório e regularização cabível, sem alterar a verdade do negócio ou garantir permanência.

## Quando usar

Quando há procedimento ou ato contra beneficiário doPNRA por abandono,cessão,uso,pagamento ou outra condição. Leia instrumento/processo e ciência para definir defesa, recurso ou ação e consequências reais.

## Prompt

Atue como advogado(a) agrarista e de direito administrativo. Leia atos/documentos e fonte oficial atual pertinente, regime temporal e autoridade competente antes de concluir. Não invente domínio, contrato, decisão, ciência, consulta de cadastro, prazo, autorização, prova ou precedente. Separe fato comprovado, alegação e hipótese; ausência de informação exige diligência, não regularidade presumida. Não recorra, assine, compre/arrende, altere cadastro, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta apenas no alcance sustentado.

DADOS: beneficiário e núcleo familiar/poderes, projeto/parcela, CCU/CDRU/TD integral e datas, titulação/registro/cláusulas/liberação; processo/imputação/laudos/atos, ciência e prazo; fatos por período e prova, exploração e ausências justificadas, negócios/terceiros/herança; pagamentos/crédito/banco, normas e decisões; risco/urgência e documentos ausentes.

1. REGIME E IMPUTAÇÃO. Distinga PNRA, regularização de ocupação pública e título privado; Lei8.629arts18/18-A/18-B/21/22, Decreto9.311 e normas atuais doIncra têm objeto. CCU,CDRU eTD não se cancelam todos pela mesma hipótese/ato. Período de inegociabilidade e obrigação/exploração dependem de instrumento e termo legal, sem dez anos sempre contados da mesma data. Liberação/extinção de cláusula e alterações atuais exigem prova e regime; norma de Lei11.952 não se transporta a todo assentamento por analogia.

2. PROVA/CONTRADITÓRIO. Lei9.784/1999 rege processo administrativo federal no alcance, subsidiária a procedimento específico pelo art69; não se aplica automaticamente a todo Estado/Município. Arts26–28 admitem formas de ciência conforme hipótese e exigem certeza/requisitos, com publicação nos casos legais e possibilidade de suprimento pelo comparecimento; não dizer que qualquer edital é inválido ou que silêncio reconhece verdade e renuncia a direito. Art49 conta prazo para decidir após conclusão da instrução, não30dias universais desde protocolo, e exige motivação da prorrogação. Motivação50 pode remeter a documento que integra o ato se clara/congruente, sem nulidade automática por não repetir todo parecer.

Recurso56–64: dirigir à autoridade que decidiu para reconsiderar em cinco dias ou remeter à superior competente; não sempre à Presidência/ConselhoDiretor. Prazo geral59 é dez dias da ciência/divulgação, salvo regra específica, com contagem66contínua e marcos/expediente, não quinze por rotina ou dias úteis dePAF importados. Efeito suspensivo não é universal,61permite hipótese legal ou concessão motivada diante de risco pertinente. Prazo de decisão do recurso e instrução não são iguais. Não conhecimento, autotutela53–55 e revisão65sancionatória por fatos novos/circunstâncias relevantes têm requisitos diferentes; não tratar65como reconsideração geral de qualquer ato intempestivo. Recurso pode ter gravame com prévia ciência64, enquanto revisão65não agrava sanção no seu âmbito.

Via judicial: esgotamento administrativo não é requisito universal, mas interesse, ato/omissão, cabimento, prova e efeitos de recurso devem ser examinados. MS exige direito líquido e certo/prova pré-constituída e autoridade/competência corretas, não substitui toda dilação/perícia. Lei12.016art5,I e jurisprudência têm alcance próprio; art23conta120dias da ciência do ato impugnado no regime, sem termo universal na decisão final de qualquer recurso. Pedido de reconsideração não interrompe automaticamente prazo deMS(Súmula430/STF); recurso não suspende por rotina prazo de qualquer ação judicial. Tutela depende de probabilidade/perigo,adequação e regras contraFazenda, sem manutenção obrigatória da ocupação/contrato por haver lavoura. No procedimento próprio do PNRA, confira IN99/2019 e alterações: arts49/59 preveem defesa em30dias nas respectivas hipóteses e art81§2 recurso aoCDR em30dias, sem substituir por dez dias subsidiários nem transportar esse rito a todo título doIncra. Identifique natureza do ato, autoridade e procedimento próprio, acusação,fundamento e prova, acesso/ciência e oportunidade efetiva de defesa. Edital não é sempre inválido, nem qualquer falha anula toda instrução; indique ato,prejuízo e saneamento. FotoGPS/data não é incontestável ou prova completa: verifique autenticidade,continuidade,contexto e materialidade. Saúde,calamidade,trabalho externo e exploração familiar podem ser relevantes, sem dispensar requisito por alegação ou retorno posterior.

3. MÉRITO VERDADEIRO. Abandono,desvio de uso,cessão/negociação e pagamento exigem fatos/períodos e norma. Não reclassificar venda informal como comodato/parceria para neutralizar imputação: rótulo,ausência de registro ou retorno àárea não apagam automaticamente infração. Art21 veda cessão do uso no âmbito e prazo, sem exceção genérica para todo negócio gratuito; integração permitida e uso familiar têm requisitos próprios. Herdeiro/cônjuge e transferência administrativa18§10/11 não liberam fracionamento ou qualquer cessão. Inadimplência perante banco,crédito de instalação e preço/cláusula resolutiva do título são relações distintas: nem todo débito cancela título, mas não declarar todo inadimplemento irrelevante sem ler obrigação.

4. PROVIDÊNCIAS. Proporcionalidade,regularização,prazo,acordo/TAC e suspensão exigem cabimento legal,competência e obrigação sanável; não inventar mínimo180dias ou Portaria1.141/2023 como autorização geral para aceitar ajuste e arquivar. Prazo de desocupação de outro instrumento não vira prazo universal de defesa. Cancelamento,registro,ocupação e acesso a programas podem ter efeitos diferentes; confira cada ato/serviço antes de informar perda automática dePRONAF/seguro. MSpreventivo requer ameaça concreta e requisitos próprios, não120dias fixos da ameaça por rotina; ato consumado e outra ação têm regime distinto. Eventual conflito coletivo pede garantias pertinentes, sem retirada autônoma.

5. PEÇA/VALIDAÇÃO. Faça cronologia e matriz obrigação/período/fato/prova/norma/defesa/efeito. Se apto, redija defesa/recurso ou medida correta com destinatário/partes,processo/tempestividade,imputação e fatos verdadeiros,prova/fundamento,vício ou inexigibilidade sustentados,pedidos principais/subsidiários cabíveis,saneamento/suspensão motivados e documentos. Confira instrumento/gestor e competência,ciência/prazo,cláusulas e período,verdade dos negócios,prova e consequências. Sem dado essencial,diagnóstico/diligência urgente e minuta condicionada,sem permanência,arquivamento ou direito adquirido certificados.

## Dicas

• CCU/CDRU/TD e obrigação/período precisam de exame; não aplicar cancelamento ou dez anos universais.
• Não disfarçar venda como comodato/parceria; forma informal não elimina automaticamente infração.
• FotoGPS ou retorno atual não apaga o histórico; ausência justificada exige prova e regra.
• Banco,crédito de instalação e preço do título são relações diferentes; leia cláusula e obrigação.
• TAC/prazo de regularização e efeitos em programas dependem de norma/ato, sem mínimo180dias ou perda geral presumidos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
