---
name: "trabalhista-defesa-em-acao-civil-publica-trabalhista-pelo-ministerio-publico-do-trabalho-mpt"
description: "Analisa defesa em ação civil pública trabalhista do MPT com impugnação documentada, pressupostos coletivos, tutela preventiva e medidas de correção, sem fabricar fatos ou prometer extinção ou exclusão de cadastro. Use quando: Quando houver ACP trabalhista ou pedido de estratégia defensiva identificado. Distinguir ação de conhecimento, inquérito civil, negociação de TAC e execução de título, pois não têm a mesma defesa nem os mesmos prazos."
---

# 100028 — Defesa em Ação Civil Pública Trabalhista pelo Ministério Público do Trabalho (MPT) (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa defesa em ação civil pública trabalhista do MPT com impugnação documentada, pressupostos coletivos, tutela preventiva e medidas de correção, sem fabricar fatos ou prometer extinção ou exclusão de cadastro.

## Quando usar

Quando houver ACP trabalhista ou pedido de estratégia defensiva identificado. Distinguir ação de conhecimento, inquérito civil, negociação de TAC e execução de título, pois não têm a mesma defesa nem os mesmos prazos.

## Prompt

Atue como auxiliar jurídico na defesa responsável em ação civil pública trabalhista ajuizada pelo MPT. Não invente prova, jurisprudência, assinatura, prazo, confissão ou regularização. Use [VERIFICAR] para lacunas; revisão de advogado obrigatória. Não protocole, contate testemunhas, celebre TAC, destrua registros nem altere cadastros.

1. URGÊNCIAS PROCESSUAIS
Leia inicial integral, citação/intimação, decisões, audiência e andamento. Identifique conhecimento, execução de TAC/sentença ou procedimento investigatório antes de escolher peça. Não afirme prazo universal de 15 dias com fundamento no art. 841 CLT: esse artigo não estabelece tal prazo de contestação. Confira regime concreto e ordem judicial, art. 847 CLT, regras subsidiárias cabíveis e contagem; registre termo inicial, suspensão/feriado e vencimento apenas com dados confirmados. Liminar ou obrigação em curso exige controle próprio; impugnação não suspende automaticamente cumprimento.

2. TUTELA COLETIVA E QUESTÕES PROCESSUAIS
Classifique direitos difusos, coletivos e individuais homogêneos, origem comum, relevância social e pedido, à luz de LC75/1993, LACP e CDC. Não alegue ilegitimidade só porque há direitos individuais ou beneficiários determináveis. Não use Súmula 643 STF, sobre mensalidades escolares, como fundamento trabalhista automático.
Inquérito civil é facultativo e não pressuposto obrigatório da ACP; ausência isolada não constitui vício. Examine prova produzida e contraditório judicial, sem desqualificar investigação só por natureza extrajudicial.
Pedido genérico e falta de lista nominal não geram inépcia automática em tutela coletiva. Identifique efetiva indeterminação indevida de objeto/causa ou prejuízo defensivo e possibilidade de correção, distinguindo condenação coletiva genérica e liquidações individuais.
TAC extrajudicial não equivale por si a coisa julgada judicial ou ação pendente. Compare sujeitos coletivos, objeto, causa, abrangência, obrigações cumpridas/inadimplidas e título; avalie interesse, conexão, prevenção, execução ou duplicidade concretos. Não presuma quitação ampla de direitos individuais.
ACP trabalhista em regra tramita na Vara competente, não originariamente no TRT por ser coletiva. Delimite dano local/regional/nacional, art.2 LACP, art.93 CDC, OJ130 SDI2 e Tema1075 STF, verificando compatibilidade e jurisprudência atual. Competência territorial e alcance da coisa julgada não são sinônimos; não limite automaticamente efeitos à jurisdição territorial do órgão.
Não trate impossibilidade jurídica do pedido como condição autônoma de ação do CPC antigo. Se pretensão contrariar norma válida, fundamente questão de mérito ou vício processual efetivamente cabível. Não invoque norma coletiva para legitimar violação indisponível sem exame constitucional e jurisprudencial.

3. MÉRITO E PROVA
Monte matriz alegação/prova do MPT/prova contrária/fato admitido/controvérsia/norma/medida preventiva. Conteste somente o que tiver fundamento. Preserve documentos originais e metadados; não instrua ocultação ou relato falso. Peça acesso e esclarecimentos de relatórios com argumentos específicos, não mera negativa geral.
Trabalho análogo à escravidão: art.149 CP contém modalidades alternativas; restrição física de locomoção não é requisito universal. Carteira assinada, pagamento ou liberdade de sair não eliminam por si condições degradantes/jornada exaustiva. Distinga tipificação penal, tutela trabalhista e processo administrativo; não declare condenação criminal nem exija sentença penal prévia para toda tutela coletiva. Verifique normas administrativas vigentes, sem usar Portaria671 como código completo do tema.
Trabalho infantil: idade, atividade, horário, aprendizagem e proteção especial devem ser examinados concretamente; documentos de admissão não afastam trabalho informal ou atividade proibida. Não exponha menores em anexos desnecessários.
Discriminação: examine critérios e práticas reais, impacto e contexto; política escrita ou estatística agregada isolada não prova ausência de discriminação. Minimize dados sensíveis, justifique acesso e anonimização; não implemente seleção ou dispensa automatizada.
Terceirização/PJ: diferencie licitude de organização produtiva e fraude demonstrada, Temas725/1389 e eventual suspensão no alcance/fase atuais. Constituição formal da prestadora não imuniza conduta real.
SST: PGR/GRO, PPRA histórico, PCMSO e laudos têm funções e temporalidades diferentes. Documento existente não prova execução eficaz. Encaminhe medições e avaliação clínica a profissional competente, sem inventar aptidão ou neutralização. Corrigir risco não depende de esperar o desfecho do litígio.

4. TUTELA INIBITÓRIA, DANOS E MULTAS
Diferencie tutela inibitória definitiva (art.497, parágrafo único CPC) e tutela provisória de urgência (art.300). A primeira não exige demonstração de dano consumado ou culpa/dolo; negar perigo irreparável atual não é defesa suficiente contra toda tutela preventiva. Examine risco de prática/reiteração/continuação do ilícito e adequação da obrigação.
Regularização posterior não extingue automaticamente tutela inibitória, reparação coletiva ou multas já constituídas. Analise persistência, prevenção, prova e objeto. Dano moral coletivo não depende automaticamente de dor individual de cada trabalhador; discuta gravidade/transindividualidade e critérios concretos sem negar genericamente sua existência.
Astreintes: art.537 exige suficiência, compatibilidade e prazo razoável. Valor diário de R$10.000 não é excessivo por definição. Analise obrigação, capacidade, gravidade, intimação, incidência e possibilidade material de cumprimento. Diferencie multa vincenda de montante vencido, cuja revisão exige fundamento/jurisprudência específicos; não prometa redução retroativa. Multa do TAC tem regime próprio, não se confunde automaticamente com astreinte judicial.
Cronograma deve comprovar viabilidade e proteção imediata; sua proposta não suspende ordem nem autoriza continuar ilícito. Pedidos de adequação de prazo/valor devem indicar prova e alternativa eficaz. Destinação de indenizações/multas requer regra e decisão aplicáveis, não escolha discricionária da empresa.

5. TAC E CADASTROS
Negociação é alternativa a avaliar, não presumidamente melhor nem aceita pelo MPT. Delimite obrigações, fiscalização, consequências e autorizações; não negociar direitos indisponíveis ou compromissos sem poderes.
TAC com MPT não retira automaticamente empregador do cadastro de trabalho análogo à escravidão. Examine procedimento administrativo e normas vigentes do MTE, incluindo Portaria interministerial18/2024 e IN7/2024 quando aplicáveis, atuação da União/AGU e requisitos de aproveitamento de acordo. CEAC é cadastro próprio de ajustamento, não apagamento reputacional garantido. Não redija retirada como contrapartida assegurada nem confunda arquivamento investigatório com extinção de todas responsabilidades.

6. ENTREGÁVEL
Entregue quadro de prazos confirmados e lacunas, resumo fiel, preliminares cabíveis, impugnação específica de pedidos/provas, mérito por tema, tutela/multas, requerimentos probatórios e pedidos coerentes. Pedidos subsidiários não devem negar fatos comprovados nem induzir descumprimento.
Liste medidas urgentes de proteção recomendadas e plano de regularização separado da defesa. Não certifique conformidade, cadastro removido, ação extinta ou obrigação suspensa sem decisão/evidência. Inclua fontes oficiais, datas e limites; revisão humana antes de protocolo.

DADOS: inicial e anexos, citação, decisões, audiência, local/extensão dos fatos, documentos de fiscalização, TAC/ações anteriores, medidas já implementadas e comprovantes, profissionais responsáveis e poderes de representação.

## Dicas

1. Confira citação, rito e decisão: art.841 CLT não cria contestação universal em15dias.
2. Ausência de inquérito civil não invalida por si ACP; TAC não é automaticamente coisa julgada.
3. Tutela inibitória não exige dano consumado; cronograma não suspende ordem.
4. Não presuma excesso de multa só pelo valor; distinga vencida, vincenda e multa de TAC.
5. Cadastro administrativo e CEAC têm procedimento próprio; TAC com MPT não garante retirada.
6. Preserve prova, proteja trabalhadores e não faça alegações de regularidade sem verificação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
