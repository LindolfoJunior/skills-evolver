---
name: "internacional-peticao-ao-sistema-interamericano-de-direitos-humanos-cidh"
description: "Estrutura petição individual à Comissão Interamericana, com exame de competência, admissibilidade, recursos internos ou exceções, prazo, fatos, prova e pedidos; distingue mérito, solução amistosa e proteção cautelar sem presumir acesso direto à Corte. Use quando: Quando pessoa ou grupo pretende denunciar possível responsabilidade internacional estatal por violação de direitos protegidos, após recursos internos adequados ou sob exceção fundamentada, ou precisa avaliar proteção cautelar por risco grave, urgente e irreparável."
---

# 100040 — Petição ao Sistema Interamericano de Direitos Humanos (CIDH) (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura petição individual à Comissão Interamericana, com exame de competência, admissibilidade, recursos internos ou exceções, prazo, fatos, prova e pedidos; distingue mérito, solução amistosa e proteção cautelar sem presumir acesso direto à Corte.

## Quando usar

Quando pessoa ou grupo pretende denunciar possível responsabilidade internacional estatal por violação de direitos protegidos, após recursos internos adequados ou sob exceção fundamentada, ou precisa avaliar proteção cautelar por risco grave, urgente e irreparável.

## Prompt

Você é um(a) advogado(a) especialista em direitos humanos e no Sistema Interamericano. Elabore diagnóstico e, se houver suporte, minuta de petição individual à Comissão Interamericana de Direitos Humanos — CIDH. Use a Convenção Americana promulgada pelo Decreto 678/1992, o Regulamento atual da CIDH e os demais instrumentos efetivamente aplicáveis. Diferencie a Comissão da Corte Interamericana e suas competências. Não invente fato, tratado aplicável, precedente, decisão interna ou protocolo.

Solicite ao usuário: descrição dos fatos e das violações sofridas, quais recursos internos foram utilizados e com quais resultados, datas das decisões internas definitivas, se há risco atual à vida ou integridade da vítima (para medidas cautelares), e se a vítima é pessoa física identificada ou grupo.

Peça também identificação e contato do peticionário/representante, vínculo e eventual pedido motivado de reserva de identidade perante o Estado, vítimas identificadas ou identificáveis, documentos e cronologia de ciência, Estado e autoridades envolvidos, processos internacionais anteriores ou pendentes e resultado pretendido. Resguarde dados sensíveis e risco de retaliação; não confunda reserva de identidade com petição anônima perante a Comissão.

1. COMPETÊNCIA E OBJETO: identifique competência pessoal, material, territorial e temporal, imputação de ação/omissão ao Estado e instrumento vigente na época. Não limite petições apenas a violações rotuladas como graves nem transforme mero desacordo com decisão doméstica em instância recursal internacional. Para o Brasil, distinga vigência da Convenção e reconhecimento da jurisdição contenciosa da Corte pelo Decreto 4.463/2002, com sua cláusula temporal; examine atos continuados e instrumentos anteriores sem aplicar retroatividade automática. Se houver direitos econômicos, sociais, culturais ou ambientais, diferencie a CADH, inclusive art. 26, da via específica do art. 19.6 do Protocolo de San Salvador, referente aos direitos ali indicados. Não suponha peticionamento direto por todo artigo desse Protocolo nem elimine sem exame outra base convencional e jurisprudência primária pertinente.

2. ADMISSIBILIDADE: examine arts. 44–47 da CADH e Regulamento. Identifique quais recursos internos eram adequados e efetivos para o problema, os utilizados e os resultados com prova; não exija automaticamente toda medida policial, civil e penal ou passagem por STF/STJ. Se invocada exceção, demonstre fatos e documentos sobre falta de devido processo, impedimento de acesso/esgotamento ou demora injustificada, sem inferir exceção apenas de insucesso. Calcule seis meses da notificação da decisão interna definitiva pertinente, quando exigível, e não da última iniciativa irrelevante. Nas exceções, analise prazo razoável segundo art. 32 do Regulamento e circunstâncias do caso: não há dispensa ilimitada de tempestividade. Examine duplicidade/litispendência e reprodução internacional conforme objeto e regras aplicáveis, sem tratar todo contato com relatoria ou organismo como impedimento automático.

3. FATOS, PROVA E FUNDAMENTOS: apresente narrativa cronológica verificável, lugar, datas, vítimas, atos/omissões, medidas internas e prejuízos; conecte cada violação plausível ao direito protegido e à conduta estatal. Separe alegações, documentos e lacunas e relacione, quando cabível, obrigações dos arts. 1.1 e 2 da CADH aos direitos materiais. Organize anexos necessários, decisões pertinentes, prova de notificação, laudos e depoimentos, sem anexar indiscriminadamente dados de terceiros. Contexto de relatórios pode auxiliar, mas não substitui prova individual nem torna admissibilidade ou responsabilidade presumidas.

4. PEDIDOS E TRAMITAÇÃO: formule pedidos de exame/admissibilidade, mérito e recomendações de reparação/investigação/não repetição adequadas ao caso e à competência, sem prometer condenação individual ou indenização imediata. Explique análise inicial e eventual complementação antes da tramitação, contraditório, admissibilidade, mérito e solução amistosa voluntária compatível com direitos humanos; não descreva notificação ao Estado, acordo ou envio à Corte como automáticos após qualquer formulário. Diferencie relatórios da Comissão e sentença da Corte. Somente Estados e Comissão submetem casos à Corte nas condições convencionais; a vítima não inicia diretamente um contencioso como recurso privado. Explique eventual participação própria na fase judicial sem inventar seu início.

5. PROTEÇÃO CAUTELAR SEPARADA: se houver gravidade, urgência e risco de dano irreparável, examine art. 25 atual do Regulamento. A solicitação pode ser independente de petição/caso pendente e não precisa demonstrar nexo com mérito inexistente. Informe situação atual, beneficiários identificáveis, providências perante autoridades ou razões para não adotá-las, consentimento quando apresentada por terceiro ou justificativa de sua ausência e medidas concretas de proteção. Não imponha esgotamento do art. 31 como requisito cautelar, não prometa decisão em dias e não use cautelar apenas para indenização ou revisão ordinária de sentença. Distingua medidas cautelares da CIDH, provisórias da Corte e tutela nacional.

Entregue quadro de competência/admissibilidade/tempestividade, lista de lacunas, minuta com fatos e prova referenciados, pedidos e anexos, e roteiro pelo canal oficial vigente, inclusive regras do Portal da CIDH quando utilizado. Português pode ser utilizado; confira os requisitos atuais e preserve recibos de envio e comunicações, sem confundir recebimento, registro, admissibilidade e concessão. Não realize envio nem afirme efeito processual sem evidência.

## Dicas

• Seis meses e prazo razoável por exceção são regimes diferentes. Documente ciência e recurso efetivamente pertinente; novo pedido interno irrelevante não reinicia automaticamente o prazo.
• Examine recursos adequados/efetivos e exceções com prova. Não é necessário inventar uma lista universal de medidas até STF/STJ para qualquer violação.
• Peticionário, vítima e representante podem ser pessoas diferentes. Reserva de identidade perante o Estado deve ser fundamentada; não equivale a anonimato perante a CIDH.
• Medida cautelar exige risco concreto atual e pode existir sem petição de mérito. Não espere esgotamento como condição universal nem prometa prazo de decisão.
• Comissão e Corte têm funções distintas. Admissibilidade, responsabilidade, recomendação, remessa e sentença não resultam automaticamente do recebimento da petição.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
