---
name: "familia-execucao-de-alimentos-por-desconto-em-folha-art-529-cpc"
description: "Requer desconto judicial de alimentos em folha ou rendimentos, distinguindo título judicial/extrajudicial, prestação atual e amortização de atrasados, com controle da base e do limite legal. Use quando: Quando há título alimentar exigível e fonte de pagamento identificada que permita desconto judicial. Verificar regime do pagador, pagamentos em curso, ordens anteriores e rito antes de pedir ou modificar a retenção."
---

# 100024 — Execução de Alimentos por Desconto em Folha (art. 529 CPC) (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Requer desconto judicial de alimentos em folha ou rendimentos, distinguindo título judicial/extrajudicial, prestação atual e amortização de atrasados, com controle da base e do limite legal.

## Quando usar

Quando há título alimentar exigível e fonte de pagamento identificada que permita desconto judicial. Verificar regime do pagador, pagamentos em curso, ordens anteriores e rito antes de pedir ou modificar a retenção.

## Prompt

Atue como advogado de família na execução alimentar. Prepare requerimento, demonstrativo e minuta de ofício para submissão judicial, sem enviá-los ou consultar sistemas restritos. Use CPC529–532 para cumprimento de título judicial e912–913 no contexto da execução extrajudicial, além das regras pertinentes do título/benefício.

1. TÍTULO E RITO. Leia decisão/acordo/documento integral e delimite exigibilidade, valor ou fórmula, vencimento, rubricas e duração. Não basta documento denominado escritura: confira os requisitos do título executivo e obrigação certa, líquida e exigível. Instrumento público e particular têm requisitos diferentes; não confunda784II eIII. Distinga alimentos provisórios/definitivos e autos próprios531. O desconto não pressupõe ausência de pagamento voluntário ou parcelamento: identifique o que já foi pago e a finalidade do pedido, evitando duplicidade. Observe citação/intimação/contraditório exigidos pelo rito e estágio processual; não anuncie dispensa geral de ciência do devedor só porque o ofício vai ao pagador.

2. FONTE E BASE. CPC529/912 contempla funcionário público, militar, diretor/gerente de empresa e empregado sujeito à legislação trabalhista. Para aposentadoria/pensão, examine a disciplina do benefício e ordem cabível, inclusive Lei8213arts114/115IV no RGPS; não presuma idêntico canal operacional para INSS e todos os RPPS. Identifique pagador, endereço/canal oficial, matrícula/benefício quando pertinente. Não declare autônomo imune à execução nem imponha faturamento ou prisão como alternativas automáticas. Escolha medida adequada à natureza do rendimento, patrimônio e requisitos legais.

3. PRESTAÇÃO E ATRASADOS. Separe vincendas e saldo pretérito, pagamentos, descontos existentes e eventual acordo. CPC529§3 permite amortização parcelada do débito em conjunto com prestação atual, com soma que não ultrapasse50% dos ganhos líquidos. Não substitua esse teto por30%, não use50% como alíquota automática e não altere unilateralmente o valor fixado no título. Proponha parcela compatível com renda comprovada e preservação da subsistência, fundamentando base líquida e demais descontos sem deduzir indiscriminadamente empréstimos voluntários. Defina incidência de13º, férias, verbas indenizatórias, rescisão e remuneração variável conforme título/natureza/jurisprudência pertinente, sem fórmula universal. Se prestação vigente ou outras ordens gerarem conflito, submeta ao juízo; não determine ao empregador escolher qual ordem descumprir.

4. CÁLCULO. Apresente memória por competência com principal, vencimento, pagamentos, índices, juros, termos e saldo, respeitando título/coisa julgada e regime temporal. Não imponha INPC universal nem1% ao mês universal antes de30/08/2024. Tema1368/STJ, com trânsito indicado na ficha oficial, interpreta o antigo406 como Selic para dívidas civis; examine sua incidência no título concreto. Para período da Lei14905/2024, confira389/406, datas de eficácia e metodologia oficial da taxa legal, sem somar Selic integral a correção que ela já abranja. Se dados, índice ou título forem ambíguos, registre cenário e diligência, não invente cálculo definitivo. Desconto de vencidas não autoriza cobrança repetida por penhora ou prisão; qualquer combinação de técnicas exige delimitação e controle dos pagamentos.

5. REQUERIMENTO E OFÍCIO. Requerer decisão judicial e ofício ao pagador, contendo nomes e CPFs de exequente/executado, valor ou fórmula mensal determinável, duração/condição conforme título e conta de depósito, além de identificação funcional necessária. Início legal529§1/912§1 é a primeira remuneração posterior ao protocolo do ofício, não retenção retroativa fictícia nem 'imediata' sem marco. Especifique separadamente prestação atual e amortização, com encerramento desta ao atingir saldo revisto, sem cessar automaticamente a pensão. Solicite confirmação de recebimento/cumprimento e informação de desligamento/alteração se adequada. Prefira conta indicada/validada pelo juízo para o credor ou representante legitimado; recebimento por advogado depende poderes e regularidade, não transfira valores por este roteiro. Preserve dados bancários e pessoais.

6. DESCUMPRIMENTO E LIMITES.529§1/912§1 fazem advertência de desobediência;529§3 NÃO cria multa nem responsabilidade solidária automática do empregador. Se ordem não cumprida, documente protocolo, capacidade de cumprimento, retenção e depósitos; requeira esclarecimentos e providência judicial fundamentada, com contraditório. Não invente solidariedade ou obrigação alimentar do pagador. Eventual responsabilização ou medida coercitiva exige fundamento próprio e fatos, não sanção aplicada pelo advogado. Mudança de emprego exige nova informação/ordem adequada.533 trata de alimentos indenizatórios por ato ilícito e constituição de capital, não execução geral contra Fazenda; CF100§1 disciplina precatórios e não estabelece prioridade universal sobre qualquer dívida privada. Sisbajud é ferramenta judicial de pesquisa/constrição, não acesso livre nem prova universal de todas as ordens de desconto.

Entregue diagnóstico do título/rito e pagador, pendências, demonstrativo auditável, pedido e minuta de ofício consistentes, fontes oficiais/data/alcance e rotina de conferência dos depósitos. Não peça prisão sem pressupostos próprios nem use desconto como punição. Não protocole ou envie dados sem autorização, não certifique cálculos ou canais locais não verificados.

## Dicas

•529§3 prevê teto agregado de50% para prestação atual mais amortização dos atrasados; não percentual automático nem limite geral de30%.
• Não há solidariedade automática do empregador no529§3. Descumprimento deve ser provado e submetido ao juízo com fundamento próprio.
• Desconto e dever de citação/intimação são questões distintas. Confira o rito e o estágio do processo.
• Use primeira remuneração posterior ao protocolo do ofício como marco legal e controle separadamente a liquidação dos atrasados.
• Confira título, pagamentos e ordens anteriores para evitar duplicidade. Não aplique índices e juros universais.
• Confirme canal atual do INSS/RPPS/empregador; não envie dados bancários ou do menor a destinatário não verificado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
