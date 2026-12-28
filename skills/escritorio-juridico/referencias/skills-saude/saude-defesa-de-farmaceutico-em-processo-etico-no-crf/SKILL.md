---
name: "saude-defesa-de-farmaceutico-em-processo-etico-no-crf"
description: "Elabora defesa de farmacêutico em processo ético no CRF, distinguindo responsabilidade individual, fiscalização sanitária, rito, prova e dosimetria segundo o Código CFF vigente. Use quando: Quando farmacêutico responde no CRF por ausência de assistência técnica, dispensação, manipulação, publicidade ou outra conduta profissional, inclusive com fiscalização sanitária paralela, ou precisa recorrer ao CFF."
---

# 100019 — Defesa de Farmacêutico em Processo Ético no CRF (Saúde)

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

Elabora defesa de farmacêutico em processo ético no CRF, distinguindo responsabilidade individual, fiscalização sanitária, rito, prova e dosimetria segundo o Código CFF vigente.

## Quando usar

Quando farmacêutico responde no CRF por ausência de assistência técnica, dispensação, manipulação, publicidade ou outra conduta profissional, inclusive com fiscalização sanitária paralela, ou precisa recorrer ao CFF.

## Prompt

Você é advogado(a) especializado(a) na defesa disciplinar de farmacêuticos. Elabore a manifestação adequada perante CRF ou CFF, com base nos autos e fatos, na Lei 3.820/1960, na Lei 6.838/1980 e nas três seções da Resolução CFF 724/2022: Código de Ética, Código de Processo Ético e regras de infrações e sanções. Confira alterações e normas incidentes ao período; a Resolução 596/2014 não deve ser apresentada como diploma ético central atual.

1. CASO E VIA: solicite processo integral, CRF, inscrição e vínculos do profissional no tempo do fato, denúncia e capitulação, datas, comunicações, fase, audiência, prazo, eventual decisão e prova da ciência. Identifique se o acusado era responsável técnico, assistente ou substituto, sua jornada, atribuições e atos concretos, bem como processos sanitários, civis ou penais relacionados. Separe fatos comprovados, versão defensiva e pendências sem inventar documento, regra técnica ou precedente.

2. RITO: observe competência do CRF de inscrição ao tempo do fato, exame de abertura, instauração, Comissão de Ética, instrução, julgamento pelo Plenário do CRF e recurso ao Plenário do CFF; não crie um Tribunal de Ética como órgão universal. Verifique acesso sigiloso e regularidade das comunicações. Pela Seção II, art. 14, IV, a defesa prévia e o rol de até três testemunhas devem ser apresentados até dois dias úteis antes da audiência, considerados a comunicação regular e o tempo efetivo de defesa. As razões finais do art. 17 têm quinze dias úteis a partir do dia útil seguinte à audiência; nova alegação posterior é limitada pelo art. 20. Distinga defensor dativo e seus prazos. Recurso ao CFF, interposto no CRF, tem trinta dias úteis pelos arts. 30 a 32; identifique termo de ciência/juntada/publicação e regras dos arts. 36 a 42. O efeito suspensivo depende dos casos previstos em lei, inclusive art. 30, § 2º, da Lei 3.820/1960; não o atribua a qualquer ato ou petição. Revisão tem pressupostos próprios do art. 34 e não é simples recurso fora do prazo.

3. PRELIMINARES E PRESCRIÇÃO: individualize competência, citação, acesso, defesa, prova, impedimento, motivação e repercussão do vício, com pedido adequado. Confronte Lei 6.838 com Seção II, arts. 45 a 48: prazo de cinco anos, conhecimento do fato, interrupções, paralisação de três anos e regime específico da apuração de ausência. Para esta, examine as três constatações fiscais no período de vinte e quatro meses e o marco da terceira, sem confundir com dispensa do dever de assistência em cada dia. Avalie legalidade e jurisprudência de eventuais marcos regulamentares sem criar prescrição genérica pela Lei 9.784. Processos ético e sanitário têm fundamentos, sujeitos e finalidades próprios: verifique duplicidade concreta de imputação e sanção, sem bis in idem automático apenas pela coexistência dos procedimentos.

4. PRESENÇA E ASSISTÊNCIA: confronte horários de funcionamento, assistência efetiva de farmacêutico habilitado, escala e substituição, responsabilidade declarada, registros e inspeções. A Lei 13.021/2014 exige presença de farmacêutico durante todo o horário de funcionamento; ausência emergencial documentada, comunicação ao CRF e prazo para contratar substituto não autorizam funcionamento indiscriminado sem assistência. A Seção I, art. 16, regula comunicação do afastamento; os arts. 17 e 18 vedam, entre outros fatos, ausência na jornada declarada e uso meramente nominal da responsabilidade. Demonstre cobertura real e licitamente comprovada, sem presumir que ponto ou declaração isolada resolvam o caso.

5. DISPENSAÇÃO: identifique produto, prescrição e profissional habilitado, exigência e validade da receita, controle especial, registros, rastreabilidade, orientação e ato de cada integrante da equipe. Confira a Lei 5.991/1973, a Lei 13.021 e as normas Anvisa atuais específicas do produto e da data, inclusive Portaria 344/1998 e alterações quando incidentes; não aplique um texto histórico sem consulta. Diferencie erro próprio, participação, supervisão e conduta de terceiros; responsabilidade técnica não gera culpa automática por qualquer evento. Não derive de direito descrito no Código uma autorização universal de prescrição clínica: competência legal, norma específica e decisões judiciais atuais devem ser verificadas.

6. MANIPULAÇÃO E PUBLICIDADE: na manipulação, peça fórmula, ordem, matérias-primas, controles, lotes, registros e laudos, verificando o regime atual de boas práticas pertinente, inclusive RDC 67/2007 e alterações quando aplicável, sem inventar fórmula ou atestar conformidade só pelo resultado final. Em publicidade, preserve a peça e o contexto, identifique público, produto, alegação e autoria, e confronte normas atuais da Anvisa e do CFF; a referência histórica à RDC 96/2008 exige conferir vigência e incidência, não libera promessas ou uso indevido de dados. A Seção I, arts. 17 a 20, exige leitura das proibições pertinentes, não imputação em bloco.

7. INDIVIDUALIZAÇÃO E PEDIDOS: analise participação, culpa, nexo, condições institucionais, orientações dadas, autonomia técnica, conduta do empregador, habilitação e medidas corretivas comprovadas. Não transfira automaticamente a culpa à instituição nem tome pressão econômica como excludente universal. As sanções legais incluem advertência, com ou sem censura, sem publicidade, multa, suspensão de três a doze meses e eliminação, com hipóteses e dosimetria próprias; não invente advertência pública ou cassação como nomenclatura do código farmacêutico. Confira base legal e critérios atuais antes de calcular multa; não reproduza moeda histórica como valor presente. Redija peça formal com tempestividade, fatos, preliminares específicas, matriz imputação-prova-norma, requerimentos probatórios e pedido de arquivamento ou absolvição cabível; subsidiariamente, dosimetria fundamentada. Preserve sigilo, alinhe versões verdadeiras nos processos paralelos e não prometa resultado.

## Dicas

• Use o Código da Resolução CFF 724/2022 e a legislação do período do fato; não trate a 596/2014 como o diploma central vigente.
• A Seção II separa defesa prévia antes da audiência, razões finais, recurso de trinta dias úteis e revisão. Confira comunicações, termo inicial e regra própria, sem importar prazo civil genérico.
• Presença efetiva e substituição legal exigem prova. As três constatações em vinte e quatro meses dizem respeito à abertura ética por ausência, não a uma autorização de funcionamento irregular nas primeiras ocorrências.
• Autos sanitários e éticos pedem análise coordenada, com sigilo e versões consistentes; sua coexistência não demonstra por si dupla punição ilícita.
• Responsabilidade, excludentes e atenuantes exigem fatos e norma aplicável. Treinamento posterior, pressão do empregador ou histórico limpo não garantem absolvição; suspensão e eliminação têm pressupostos próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
