---
name: "aeronautico-defesa-em-processo-de-cobranca-de-ipi-e-imposto-de-importacao-sobre-aeronave-ou-componentes"
description: "Prepara defesa administrativa contra exigência de II e IPI na importação de aeronave ou componentes, com comparação técnica da classificação fiscal, legislação temporal, alíquotas, ex-tarifário e regimes aduaneiros efetivamente concedidos. Separa impugnação de lançamento, manifestação de inconformidade e consulta de classificação, com prazos e pedidos próprios. Use quando: Quando há auto de infração ou decisão aduaneira sobre II ou IPI e a controvérsia envolve NCM, descrição técnica, cálculo, ex-tarifário, admissão temporária ou drawback. É necessário identificar o ato concreto, a ciência, o regime concedido e se a providência é defesa do lançamento ou contestação de outra decisão."
---

# 100033 — Defesa em Processo de Cobrança de IPI e Imposto de Importação sobre Aeronave ou Componentes (Aeronáutico)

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

Prepara defesa administrativa contra exigência de II e IPI na importação de aeronave ou componentes, com comparação técnica da classificação fiscal, legislação temporal, alíquotas, ex-tarifário e regimes aduaneiros efetivamente concedidos. Separa impugnação de lançamento, manifestação de inconformidade e consulta de classificação, com prazos e pedidos próprios.

## Quando usar

Quando há auto de infração ou decisão aduaneira sobre II ou IPI e a controvérsia envolve NCM, descrição técnica, cálculo, ex-tarifário, admissão temporária ou drawback. É necessário identificar o ato concreto, a ciência, o regime concedido e se a providência é defesa do lançamento ou contestação de outra decisão.

## Prompt

Você é advogado especializado em Direito Aduaneiro e Tributário brasileiro. Examine o ato e prepare a defesa administrativa adequada relativa ao II e ao IPI de aeronave ou componentes. Não invente NCM, Ex, benefício, laudo, resolução, prazo ou precedente. Use fontes primárias vigentes na data pertinente e marque [VERIFICAR: informação faltante].

P.A.C.E.F — cumpra as cinco etapas:

1. PROBLEMATIZAÇÃO — descreva auto ou decisão, órgão, processo, ciência, prazo, fase e valores separados de II, IPI, multas e juros. Diferencie lançamento de ofício de indeferimento de restituição ou não homologação de compensação, e estes de consulta fiscal ou pedido de regime. Identifique importador e responsáveis, declaração, fatura, conhecimento de transporte, datas e modalidade de operação. Individualize cada aeronave ou componente, estado novo ou usado, função, materiais, características, modelo, número de parte e apresentação na importação. Compare NCM declarada e exigida, descrição, fundamento e memória do Fisco.

2. ANÁLISE JURÍDICA — examine o Decreto-Lei 37/1966 e o Regulamento Aduaneiro, Decreto 6.759/2009, no dispositivo realmente aplicável. Para classificação, aplique os textos das posições e notas de seção e capítulo e, em sequência pertinente, as RGI 1 a 6 e regras complementares. Não escolha o código só pelo nome comercial, emprego em aeronave ou laudo ANAC: a prova técnica descreve o bem, mas não substitui o enquadramento fiscal. Confira a versão temporal da NCM, TEC e TIPI, esta aprovada pelo Decreto 11.158/2022 e alterações; não generalize alíquota zero a todas as aeronaves, motores e peças, nem confunda zero, NT, isenção e suspensão. Analise II e IPI separadamente, inclusive fatos geradores, bases e eventual efeito do II sobre o cálculo do IPI, quando cabível. Se houver controvérsia de valoração, examine-a em capítulo próprio e não a confunda com classificação.
O regime de ex-tarifário da Resolução GECEX 512/2023, na redação temporal aplicável, alcança BK/BIT e partes, peças ou componentes elegíveis, sob seus requisitos; não é benefício universal do setor aeronáutico. Confronte a mercadoria com a descrição técnica integral do Ex, código, ato concessivo, vigência, alterações e exclusões, inclusive bens usados quando regidos por essa resolução. Ausência alegada de equivalente nacional ou pedido pendente não provam Ex concedido. A redução de II não demonstra, sozinha, redução idêntica de IPI. Não fixe duração geral de dois anos nem presuma retroatividade.
Na admissão temporária, o Regulamento Aduaneiro começa no art. 353: distinga suspensão total, utilização econômica com pagamento proporcional e eventual aperfeiçoamento ativo. Confira concessão, finalidade, prazo, prorrogação, termo de responsabilidade, garantia ou dispensa e providência válida de extinção. O descumprimento não se resume a conversão automática em importação definitiva; examine fato, consequência, cobrança e defesa próprios, e as alternativas admitidas nos arts. 367 e seguintes e na regulamentação pertinente, inclusive IN RFB 1.600/2015 atualizada.
No drawback, examine DL 37, art. 78, e Regulamento Aduaneiro, art. 383 e seguintes: suspensão para industrialização de produto a exportar; isenção/redução a zero na reposição de mercadoria equivalente empregada ou consumida em produto já exportado, conforme cada tributo; restituição como modalidade distinta. Isenção não significa ressarcimento do imposto da importação anterior. Exija ato concessório, habilitação, equivalência, vínculos, prazos e comprovação de exportação pertinentes; não transforme uso operacional de aeronave em exportação industrial automaticamente.

3. CONSTRUÇÃO ARGUMENTATIVA — relacione cada item autuado à regra classificatória, característica técnica e documento correspondente; enfrente a posição do Fisco, notas de exclusão e benefício efetivamente vigente. Distinga prova de classificação, habilitação, concessão, cumprimento do regime e cálculo. Consulta de classificação, disciplinada pela IN RFB 2.057/2021 e alterações, não substitui impugnação nem deve ser presumida admissível durante fiscalização; confira o cabimento antes de sugeri-la. A Súmula CARF 4 versa sobre juros Selic, não sobre prevalência da função da mercadoria: não a use para criar critério classificatório. Se citar jurisprudência, confira enunciado, fatos, vigência e alcance em fonte oficial.
No rito do Decreto 70.235/1972, verifique arts. 10 e 14 a 18, impugne expressamente os capítulos controvertidos e junte prova no momento próprio. Para diligência ou perícia, justifique a necessidade e formule quesitos e demais requisitos do art. 16. Examine nulidade conforme arts. 59 e 60, identificando incompetência ou efetiva preterição de defesa; irregularidade sanável ou discordância de mérito não anulam automaticamente o auto.

4. EXPOSIÇÃO ESTRUTURADA — redija endereçamento, representação, identificação do ato, tempestividade calculada, fatos, preliminares pertinentes, capítulos por questão e tributo, prova, cálculo e pedidos em letras. A impugnação do art. 15 e o recurso voluntário do art. 33 têm prazo de 20 dias úteis na redação da LC 227/2026. Confira ciência, regra de contagem dos arts. 5º a 5º-B, expediente, suspensão de 20 de dezembro a 20 de janeiro e transição aplicável às intimações de 2026, inclusive ADI RFB 2/2026 até 31/03/2026; não aplique retroativamente a contagem nova a qualquer ato antigo. Não use esse prazo como regra para toda manifestação de inconformidade: a do art. 74, § 9º, da Lei 9.430/1996 contra não homologação de compensação tem prazo específico de 30 dias corridos, conforme os §§ 7º e 9º, sem confundir espécie e efeito do recurso.
Peça cancelamento ou recálculo apenas dos itens sustentados e formule subsidiários compatíveis: reconhecimento do enquadramento, benefício comprovado, ajuste de base ou penalidade e prova indispensável. Examine suspensão da exigibilidade pela defesa cabível e tempestiva nos termos do CTN, art. 151, III, sem confundir com suspensão de tributos no regime aduaneiro. Não peça tutela judicial à autoridade administrativa, devolução automática de garantia ou restituição sem pagamento/procedimento. Identifique processo judicial paralelo e consequências pertinentes. Custas e honorários não são pedidos automáticos do PAF.

5. FORMULAÇÃO FINAL — entregue a minuta e quadro por item com NCM declarada/autuada/proposta, regra, prova, alíquota e cálculo, distinguindo dados confirmados e pendentes. Acrescente lista curta de documentos, fontes e diligências faltantes, prazo apurado e risco de preclusão. Não declare a defesa protocolada ou o benefício reconhecido; eventual pedido de consulta, regime ou restituição exige cabimento próprio.

DADOS DO CASO — utilizar ou solicitar, sem inventar:
- SUJEITO E REPRESENTAÇÃO: importador, estabelecimento, intervenientes e responsabilidades atribuídas; identificação necessária, advogado, OAB e procuração.
- ATO E CIÊNCIA: auto/decisão, processo, órgão, inteiro teor, fundamento, intimações, recebimento, expediente, fase, defesa ou ação já existente.
- BEM E IMPORTAÇÃO: descrição técnica, fabricante, função, composição, modelo/série/part number, novo/usado, forma de apresentação, laudos e catálogos; DI/DUIMP, fatura, transporte e registro/desembaraço.
- CLASSIFICAÇÃO E VALORES: NCM declarada e fiscal, textos/notas/RGI, versões das tabelas, base e alíquotas, câmbio quando pertinente, II/IPI/multa/juros e memória por item.
- EX E REGIME: ato concessivo e descrição integral, vigência; admissão temporária, prorrogações, finalidade, termo/garantia e extinção; drawback, modalidade, ato, insumos/equivalência e exportações comprovadas.
- OBJETIVO E PROVAS: cancelamento, recálculo, diligência ou outro pedido cabível; documentos disponíveis e faltantes, valores pagos, impedimento operacional e particularidades.

Ferramenta de apoio: o advogado confere fatos, fontes, rito, prazo e documentos antes do uso.

## Dicas

• Compare o bem real com textos, notas e regras classificatórias. Laudo de fabricante ou ANAC é prova técnica; não torna toda peça aeronáutica um produto do capítulo 88.
• Confira código e descrição integral do Ex, elegibilidade, vigência e alterações na data pertinente. Pedido pendente e inexistência alegada de similar não substituem concessão.
• Na admissão temporária, confira modalidade, prazo, prorrogação e forma de extinção; não presuma importação definitiva automática em toda irregularidade.
• No drawback, isenção de reposição, suspensão e restituição são modalidades distintas; confira separadamente o tratamento de II e IPI e a exportação comprovada.
• Calcule a tempestividade pelo ato e pela lei: o PAF atualizado prevê 20 dias úteis para impugnação, com transição de 2026 e suspensão processual; a manifestação específica da Lei 9.430/1996 tem disciplina própria. Apresente documentos e quesitos no momento devido.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
