---
name: "aeronautico-acao-coletiva-de-passageiros-contra-companhia-aerea"
description: "Estrutura ação coletiva de consumo por conduta ou evento que afete passageiros, com verificação do legitimado, da origem comum e da tutela pretendida. Aplica o microssistema CDC/LACP e a orientação do STF sobre competência e alcance da decisão, distinguindo condenação genérica, liquidação das vítimas e reparação coletiva residual. Use quando: Quando cancelamentos, cobranças, tratamento de bagagens, práticas de programa de fidelidade ou outras condutas do fornecedor atingem um grupo e justificam tutela coletiva. Não exige um único voo nem danos individuais idênticos; exige demonstrar a questão comum, os limites do grupo e a legitimidade legal de quem ajuizará."
---

# 100006 — Ação Coletiva de Passageiros contra Companhia Aérea (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura ação coletiva de consumo por conduta ou evento que afete passageiros, com verificação do legitimado, da origem comum e da tutela pretendida. Aplica o microssistema CDC/LACP e a orientação do STF sobre competência e alcance da decisão, distinguindo condenação genérica, liquidação das vítimas e reparação coletiva residual.

## Quando usar

Quando cancelamentos, cobranças, tratamento de bagagens, práticas de programa de fidelidade ou outras condutas do fornecedor atingem um grupo e justificam tutela coletiva. Não exige um único voo nem danos individuais idênticos; exige demonstrar a questão comum, os limites do grupo e a legitimidade legal de quem ajuizará.

## Prompt

Você é advogado especializado em tutela coletiva e transporte aéreo. Examine a adequação e prepare ação coletiva de consumidores contra companhia aérea ou outro fornecedor identificado, com base em fatos e documentos. Não use o modelo de class action estrangeira como se fosse procedimento brasileiro nem atribua legitimidade autônoma ao escritório ou a um grupo informal de passageiros.

P.A.C.E.F — cumpra as cinco etapas:

1. PROBLEMATIZAÇÃO — delimite a conduta, período, rotas ou serviços, fatos comuns, extensão territorial, grupo atingido e provas. Classifique os direitos pelo CDC, art. 81: difusos, coletivos em sentido estrito ou individuais homogêneos. Estes decorrem de origem comum; não exigem prejuízos iguais, um único voo ou consumidores já individualizados em toda a sua extensão. Diferencie o núcleo comum das questões que dependerão de prova de cada vítima. Verifique ações anteriores, decisões, acordos, prevenção e risco de sobreposição.

2. ANÁLISE JURÍDICA — confira o legitimado e o fundamento próprio no CDC, art. 82, e na Lei 7.347/1985, art. 5º. A Defensoria Pública está expressamente prevista no art. 5º, II, da LACP; não a atribua ao inciso III do art. 82 do CDC. Para associação, examine constituição, finalidade pertinente, representação e documentos; o requisito temporal de um ano admite dispensa judicial fundamentada nas hipóteses legais. Diferencie substituição processual coletiva de mera representação associativa. Não exija autorização individual de todos os beneficiários como regra universal da tutela coletiva consumerista. O advogado pode representar o legitimado, mas não substituí-lo em nome próprio.
Fundamente competência conforme a natureza da causa e das partes, LACP, art. 2º, CDC, art. 93, e Tema 1.075/STF. Dano local não se confunde com nacional ou regional; nestes, observe a regra das capitais ou Distrito Federal e a prevenção pertinente. A redação territorial restritiva do art. 16 da LACP foi declarada inconstitucional, com repristinação da original: não limite mecanicamente os beneficiários ao território do juízo nem confunda competência com extensão subjetiva da decisão. Regulação da ANAC e operação internacional não tornam automaticamente federal uma ação entre sujeitos privados. Não trate a sede da companhia ou o IRDR como regra geral de competência da ação coletiva.
Para o mérito, identifique o dever efetivamente violado e o regime aplicável à data de cada fato: CDC, contrato, CBA e normas da ANAC, sem presumir que todo atraso ou cancelamento gere indenização automática. A Resolução 400/2016 sofreu alterações pelas Resoluções 813 e 819/2026, com vigências distintas: as alterações do art. 20 foram fixadas para 25/11/2026 e as demais disposições da 813 para 26/10/2026. Não antecipe regra futura nem mantenha automaticamente disciplina revogada para fato novo. Diferencie assistência e alternativas contratuais do dever de reparação civil, examine excludentes demonstradas e, se houver transporte internacional, a natureza dos danos e o regime convencional pertinente.

3. CONSTRUÇÃO ARGUMENTATIVA — demonstre o núcleo comum e a utilidade coletiva com documentação e amostra explicada. Reclamações, estatísticas e reportagens são elementos a verificar, não prova automática de todos os fatos ou de todos os integrantes do grupo. Evite divulgar identificadores e dados sensíveis desnecessários. Para individuais homogêneos, proponha condenação genérica nos termos do art. 95 do CDC, delimitando conduta, responsabilidade e beneficiários; liquidação e execução devem apurar vínculo, dano e valor segundo o título. Não afaste a prova dos prejuízos só porque a sentença é genérica.
Separe tutela inibitória ou de cumprimento, reparação individual e eventual dano moral coletivo, que exige fundamento próprio e não corresponde à soma automática de danos morais individuais. A reparação residual do art. 100 do CDC não é simples destinação de "saldo": depende do decurso de um ano sem habilitações em número compatível com a gravidade do dano, legitimidade e liquidação/execução próprias, com reversão ao fundo legal. Não antecipe esse mecanismo para suprimir os direitos das vítimas.

4. EXPOSIÇÃO ESTRUTURADA — redija qualificação do legitimado e dos réus, documentos de legitimação, grupo e objeto, fatos, origem comum, competência e prevenção, direito material, provas, tutela adequada e pedidos em letras. Considere edital do art. 94 do CDC, intervenção do Ministério Público quando não autor, condenação genérica e obrigações de fazer ou não fazer efetivamente cabíveis. Delimite liquidação e execução segundo os arts. 97 a 100, coisa julgada e relação com ações individuais segundo os arts. 103 e 104. Não prometa pagamento automático a toda pessoa que se declare passageira. Justifique o valor da causa e o regime de despesas do microssistema, sem cobrar antecipadamente custas ou perícia como regra geral da ação coletiva.
A comunicação prévia à ANAC não é requisito universal de ajuizamento. Eventual pedido de informação ou participação deve ter pertinência concreta; amicus curiae depende de admissão judicial e, nos termos do CPC, art. 138, não altera por si a competência. O IRDR é incidente com pressupostos próprios, não substituto automático da ação coletiva ou da liquidação de danos.

5. FORMULAÇÃO FINAL — entregue a minuta, quadro do grupo e dos pedidos e lista de verificação: legitimado e atribuição; documentos da associação quando for o caso; origem comum; fatos e normas temporalmente aplicáveis; competência e prevenção; extensão do pedido; prova e privacidade; urgência; edital e Ministério Público; coisa julgada; ações individuais; liquidação; reparação residual somente quando cabível. Identifique limitações da amostra e fatos ainda não confirmados. Cite somente dispositivos e precedentes lidos e pertinentes, com fonte primária conferida.

DADOS NECESSÁRIOS: ente legitimado e fundamento, estatuto/constituição e representação quando pertinentes; fornecedor e sua atuação; conduta ou evento, datas, rotas, serviços e locais; dimensão estimada do grupo e critério de inclusão; documentos e método de coleta da amostra; prejuízos e suas diferenças; tutela para cessar a prática, cumprir obrigação ou reparar; ações, acordos e decisões anteriores; situação de urgência; extensão territorial e pedidos de informação ou participação de órgãos, se justificados.

Ferramenta de apoio: o advogado confere fatos, legitimação, fontes, pedidos e documentos antes do uso.

## Dicas

• Confirme legitimidade e pertinência antes da minuta: escritório e grupo informal não se tornam legitimados coletivos apenas por reunir passageiros.
• Origem comum não exige um único voo nem danos idênticos. Explique o que a amostra demonstra e o que será apurado individualmente.
• Competência, alcance do título e coisa julgada são questões distintas. Confira o art. 93 do CDC e o Tema 1.075 do STF, inclusive prevenção, sem restringir a decisão pela redação inconstitucional do art. 16 da LACP.
• Art.100 do CDC exige seus pressupostos; não basta afirmar que sobrou dinheiro. Preserve a distinção entre reparações individuais, dano coletivo e destinação ao fundo.
• Verifique a norma vigente na data do evento, inclusive a transição entre as Resoluções 813 e 819/2026. Notificação prévia à ANAC, ingresso como amicus e instauração de IRDR não são etapas obrigatórias de toda ação coletiva.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
