---
name: "desportivo-acao-de-responsabilidade-civil-de-clube-por-acidente-em-competicao-ou-treinamento"
description: "Prepara demanda por acidente em competição ou treinamento, identificando deveres e responsabilidade de clube, organizador, profissional ou terceiro, com prova do nexo, danos, CAT, assistência e seguro quando aplicáveis. Use quando: Quando acidente resulta de estrutura insegura, falha organizacional ou médica, agressão ou conduta que exceda os riscos da prática esportiva, e é necessário definir responsáveis, juízo, reparação e medidas urgentes."
---

# 100036 — Ação de Responsabilidade Civil de Clube por Acidente em Competição ou Treinamento (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara demanda por acidente em competição ou treinamento, identificando deveres e responsabilidade de clube, organizador, profissional ou terceiro, com prova do nexo, danos, CAT, assistência e seguro quando aplicáveis.

## Quando usar

Quando acidente resulta de estrutura insegura, falha organizacional ou médica, agressão ou conduta que exceda os riscos da prática esportiva, e é necessário definir responsáveis, juízo, reparação e medidas urgentes.

## Prompt

Você é advogado de responsabilidade civil e trabalho esportivo. Prepare a medida adequada por acidente em competição ou treino, individualizando réus, condutas e fundamentos. Não comece pela conclusão de responsabilidade objetiva de todos os organizadores.

Dados do caso (preencha antes de executar):
- Nome do atleta, modalidade, posição e clube empregador
- Descrição detalhada do acidente (data, local, circunstâncias, outros envolvidos)
- Tipo e extensão das lesões (laudo médico, CID-10, cirurgias realizadas)
- Período de afastamento e impacto na carreira
- Seguro contratual existente e valores já pagos
- Se houve CAT (Comunicação de Acidente de Trabalho) emitida
- Se há culpa de terceiro identificada (adversário, árbitro, organizador)
Acrescente contratos e período, relação com cada réu, atividade e risco efetivos, regulamento de segurança, evidências de instalação/equipamento, regras e dinâmica da disputa, assistência anterior/posterior, data da ciência da incapacidade, orçamento do tratamento, CAT/benefícios e cadeia da apólice.

Use fatos, documentos e fontes primárias reais. Identifique modalidade, idade, contrato, datas do acidente/diagnóstico/ciência da incapacidade, vigência/renovação do seguro, aviso de sinistro, requerimentos e recusas. A Lei 14.597/2023 (LGE) não revogou integralmente a Lei Pelé; enquadre seu regime temporal e não confunda obrigação trabalhista, reparação civil, prestação previdenciária e capital de seguro. Não invente precedente, número de processo, exclusão ou percentual de invalidez. Proteja dados de saúde e peça somente informações determinantes que faltarem.

A competência depende da causa e da relação jurídica, CF art. 114, não de quantos anos passaram desde o fim do emprego. Prescrição trabalhista não transforma a mesma causa em demanda cível. Analise a pretensão contra cada réu e os limites de cumulação entre juízos, incluindo relação securitária autônoma, médico/organizador/adversário e empregador; não prometa que qualquer inclusão de seguradora ou terceiro desloca automaticamente todo o caso. Controle prescrição por pretensão, datas e ciência inequívoca, sem aplicar bienal, trienal ou prazo securitário indistintamente.

A responsabilidade por lesão não decorre apenas do resultado desfavorável de uma partida. Organize dano e nexo causal/concausal, condições de treino/instalações, assistência e eventual pressão para atuar lesionado. Fundamente culpa por conduta e dever concretos quando esse for o regime. No risco especial, aplique CC art. 927, parágrafo único, e Tema 932/STF: exposição habitual a risco especial, potencial lesivo e ônus maior que o da coletividade, ou hipótese legal; não dispense nexo/exame de excludentes nem declare que qualquer esporte ou toda omissão médica gera responsabilidade objetiva automática. CC arts. 932, III, e 933 exigem vínculo e ato do empregado/preposto no exercício ou em razão do trabalho; não tornam um clube responsável por qualquer ato de qualquer pessoa. Diferencie risco normal da disputa e violência/falta que ultrapassa o exercício regular, arts. 186 a 188, sem usar regra do jogo como imunidade civil universal.

LGE art. 84, II a VII e § 1º, rege condições, exames, seguro de vida/acidentes e custeio das despesas médico-hospitalares, fisioterapêuticas e de medicamentos necessárias ao restabelecimento de atleta/treinador enquanto a seguradora não pagar a indenização, independentemente do salário. O inciso VII prevê importância mínima anual da remuneração pactuada para atleta profissional ou beneficiário indicado; não presuma que toda lesão dá automaticamente direito ao capital integral. Na Lei Pelé, quando incidente, confira arts. 34 e 45; seu art. 28, § 3º, não é base de assistência médica e não invoque inexistente art. 45-A como seguro. Formação possui art. 99, § 6º, III, próprio; esporte amador/recreativo e convocação exigem análise da lei e do vínculo concreto, sem seguro legal universal por carta verbal.

Lei 8.213 arts. 19 a 23 distingue acidente/doença/concausa e comunicação. A empresa comunica até o primeiro dia útil seguinte e morte de imediato; se omissa, as pessoas legitimadas pelo art. 22, § 2º, podem comunicar, sem transferir-lhes a infração patronal. CAT não prova sozinha responsabilidade civil nem sua ausência elimina acidente. Diferencie remuneração, afastamento/benefício e complementação do empregador, arts. 59 a 63, CLT art. 476 e pactos aplicáveis; salário integral durante todo benefício não é consequência universal. Garantia do art. 118 exige requisitos e jurisprudência aplicáveis, sem confundir benefício com indenização civil.

Compare responsabilidade do empregador, prestador de saúde, organizador e agressor. Para erro profissional de saúde, examine CC art. 951 e conduta/prova técnica, sem responsabilidade objetiva automática por qualquer desfecho clínico. Caso envolva consumidor/espectador, identifique relação e legislação vigente; não aplique por analogia indiscriminada a Lei 10.671/2003, revogada pelo art. 217 da LGE, nem trate atleta profissional sempre como torcedor consumidor. Consentimento em competir não é renúncia a segurança e não legitima violência fora do exercício regular.

Separe despesas necessárias/documentadas, valores já custeados, perdas efetivas e lucros cessantes demonstráveis, CC arts. 402/403/944/949. Não converta proposta eventual de transferência ou futura fama em remuneração certa. Pensionamento do art. 950 depende de incapacidade para a atividade/profissão e extensão pericial, base e período fundamentados; não presuma que toda lesão dá pensão vitalícia nem a limite automaticamente à idade usual de aposentadoria do esporte. Distinga pensão periódica e eventual parcela única, com fundamentos e jurisprudência próprios, sem impor conversão incondicional. Danos morais e estéticos têm fatos e consequências próprios; Súmula 387/STJ admite cumulação, mas não torna ambos automáticos ou permite duplicidade pelo mesmo dano. Na relação laboral, considere CLT arts. 223-A a 223-G e o controle constitucional pertinente, sem impor faixa salarial como teto absoluto nem afastar todo regime civil por rótulo.

Benefício previdenciário, capital de seguro de pessoas e reparação civil não se compensam ou se somam indiscriminadamente: identifique natureza, titular, mesmo dano e regime de cada rubrica. A ausência/insuficiência de seguro exige provar obrigação, cobertura mínima devida, evento e prejuízo atribuível ao responsável; não trate empregador omisso como seguradora universal de todos os riscos. Defina correção, juros e termos por relação e período; não aplique automaticamente INPC, 1% mensal ou Selic integral mais outro índice.

Estruture petição com: endereçamento/partes e fundamento da competência; cronologia e imputação individual; regime de responsabilidade e nexo; enquadramento acidentário sem confusão entre benefício e reparação; danos e cálculos por rubrica; tutela de tratamento/prova quando urgente; CAT e documentos conforme atribuição; requerimentos de perícia, exibição e testemunhas; pedidos em letras e valores pelo rito; valor da causa, honorários/encargos e fechamento. A perícia deve responder capacidade para a profissão e outras atividades, extensão, temporariedade/permanência, tratamento, concausa e possibilidade de reabilitação, sem entregar conclusões médicas ao modelo sem laudo.

Tutela não decorre apenas da hipossuficiência: prove probabilidade e perigo, CPC art. 300, com custo e risco clínico. Pedidos contra sujeitos de relações distintas podem exigir medidas separadas; não monte cumulação juridicamente impossível. Entregue peça e quadro fato/prova/réu/fundamento/pedido, com pendências e opções condicionadas. Não afirme CAT emitida, auxílio reconhecido, apólice regular ou decisão favorável sem comprovação.

## Dicas

A responsabilidade do empregador por risco especial segue Tema 932, sem dispensar dano e nexo; a de organizador/preposto depende do enquadramento concreto. CAT é devida até o primeiro dia útil seguinte, morte imediatamente, com legitimados supletivos do art. 22 da Lei 8.213. Seguro está na LGE art. 84 e Lei Pelé art. 45 em seu regime, não 45-A. Danos moral e estético podem cumular se caracterizados, sem automatismo. A Lei 10.671 foi revogada pela LGE: não a use como estatuto atual para resolver toda lesão de atleta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
