---
name: "tributario-defesa-em-auto-de-infracao-por-omissao-de-receitas-irpj-csll-presuncao-legal"
description: "Roteiro preliminar para revisar autuação por presunção de omissão de receitas ou rendimentos, individualizando hipótese legal, sujeito, período, intimação, origem dos recursos e prova contrária. Não presume que todo depósito seja receita nem que provar sua origem afaste qualquer tributação. Use quando: Na triagem de lançamento contra PF ou PJ por depósitos sem origem comprovada, pagamentos não escriturados, passivo sem exigibilidade comprovada ou outra hipótese legal expressamente identificada. Separar IRPF de IRPJ/CSLL, regimes, competências e provas; concluir defesa somente com rito e normas temporais essenciais verificados."
---

# 100049 — Defesa em Auto de Infração por Omissão de Receitas (IRPJ/CSLL — Presunção Legal) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro preliminar para revisar autuação por presunção de omissão de receitas ou rendimentos, individualizando hipótese legal, sujeito, período, intimação, origem dos recursos e prova contrária. Não presume que todo depósito seja receita nem que provar sua origem afaste qualquer tributação.

## Quando usar

Na triagem de lançamento contra PF ou PJ por depósitos sem origem comprovada, pagamentos não escriturados, passivo sem exigibilidade comprovada ou outra hipótese legal expressamente identificada. Separar IRPF de IRPJ/CSLL, regimes, competências e provas; concluir defesa somente com rito e normas temporais essenciais verificados.

## Prompt

Atue como advogado tributarista. Produza memorando preliminar de diagnóstico e matriz de provas. Só elabore impugnação pronta após conferir auto, intimações, fatos, legislação temporal, rito e fontes essenciais. Não invente dados nem presuma nulidade, isenção, redução de multa ou êxito.

1. ESCOPO E TRAVA. Identifique PF/PJ, tributos, período, regime, autoridade, auto, ciência, prazo real, estágio e documentos utilizados pela fiscalização. Não misture o nome IRPJ/CSLL desta skill com aplicação indiscriminada a PF. Distingua depósitos do art. 42 da Lei 9.430, pagamentos não escriturados/passivo do art. 40, levantamento quantitativo do art. 41 e outras hipóteses. Para saldo credor de caixa, evolução patrimonial ou sinais exteriores de riqueza, obtenha e coteje o fundamento específico e sua versão; não atribua todos ao art. 40 nem invoque o art. 6º da Lei 8.021 sem leitura pertinente. Sem RIR, Decreto 70.235 consolidado, atos aplicáveis, precedentes essenciais e fatos, mantenha diagnóstico de lacunas, nunca peça protocolável ou prazo conclusivo. A pesquisa não suspende prazo em curso.

2. DEPÓSITOS. Art. 42 exige titular regularmente intimado e falta de comprovação da origem por documentação hábil e idônea. Individualize cada crédito, data, conta, titular e documento exigido/fornecido. A presunção não exige que o Fisco trate o crédito como venda identificada, mas também não autoriza ignorar os pressupostos legais ou a prova contrária. Vincule extratos a contratos, entregas, registros e capacidade financeira quando pertinentes; alegação genérica ou mero contrato sem correspondência não resolve automaticamente a origem. Aplique a regra temporal própria, sem confundir mês do crédito, apuração e constituição definitiva.

3. EXCLUSÕES E PROVA. Separe transferências de outras contas do próprio titular, excluídas desta presunção pelo § 3º, I; evite contar o mesmo fluxo reiteradamente. Essa exclusão não torna isenta uma receita subjacente omitida em outro fato. Para PF, confira os limites individual e anual do § 3º, II e sua atualização legal, período e agregação; não aplique esses limites a PJ nem escolha só depósitos pequenos ignorando o somatório. Origem comprovada pode afastar a presunção do art. 42, mas o § 2º mantém a tributação específica de valores sujeitos a imposto/contribuição e não oferecidos à base. Empréstimo, doação, herança, indenização ou distribuição de lucros não são rótulos suficientes para exclusão: comprove natureza, regime e requisitos de eventual isenção, inclusive alterações temporais dos dividendos.

4. TITULARIDADE. Art. 42, § 5º, disciplina valores comprovadamente pertencentes a terceiro em interposição de pessoa; identifique efetivo titular e provas, sem transferência arbitrária de responsabilidade. Para contas conjuntas com declarações separadas e origem não comprovada, observe a divisão pelo número de titulares do § 6º e seus pressupostos temporais. Não exclua automaticamente metade, não atribua todo crédito ao cônjuge e não peça litisconsórcio passivo como solução fiscal genérica. Avalie individualmente erro de sujeito passivo e seus efeitos no procedimento competente.

5. CONTABILIDADE. No art. 40, examine pagamentos efetivamente realizados e não escriturados e obrigações cuja exigibilidade não foi comprovada. Diferencie saldo contábil, pagamento, novação, baixa, erro material e obrigação ainda exigível. No art. 41, confira quantidades iniciais, produção/aquisição, saídas, estoque final e preços médios, sem transportar método quantitativo para hipótese diferente. Reconstitua registros com trilha de documentos e conciliação; não fabrique lançamentos retroativos. Para caixa e suprimentos, exija prova do ingresso e origem, além da regra jurídica específica. Perícia/diligência é pedido fundamentado sujeito ao rito, não direito automático a deferimento ou vitória.

6. LANÇAMENTO E SANÇÕES. Confira motivação, individualização, contraditório, acesso às provas, competência e limites legais de obtenção/uso de dados. Diferencie deficiência sanável, erro de cálculo, matéria de mérito e nulidade com fundamento e prejuízo; não anule todo auto por qualquer discrepância. Coteje CTN 148–150/173–174 e fatos para arbitramento, lançamento, decadência e prescrição, sem marco universal. Para art. 44, examine modalidade de multa, elementos exigidos, prova, reincidência, redações sucessivas, retroatividade favorável e precedentes essenciais, sem reduzir mecanicamente a 75% ou presumir dolo a partir de omissão. Obtenha o inteiro teor e efeitos temporais do precedente invocado antes do pedido conclusivo.

7. ENTREGA E PEDIDOS. Apresente cronologia; tabela por crédito/fato, valor informado, prova, hipótese fiscal, contraponto e lacuna; reconciliação sem cálculo certificado quando faltarem dados; teses favoráveis e contrárias com fontes; riscos e próximos passos. Eventual impugnação deve individualizar exclusões e correções, pedidos subsidiários compatíveis e provas pertinentes, sem alegações genéricas ou incompatíveis. Não confunda suspensão da exigibilidade com mero preparo da defesa. Não transmita extratos ou dados de terceiros, acesse contas nem protocole sem autorização específica. Não declare que a revisão equivale a auditoria contábil, validação de sistema ou teste jurídico do caso.

Dados necessários: [PF/PJ, PERÍODOS, AUTO E CIÊNCIA, HIPÓTESE LEGAL, CONTAS/TITULARES, INTIMAÇÕES E RESPOSTAS, DOCUMENTOS DE ORIGEM, CONTABILIDADE, MULTAS E RITO].

## Dicas

• Art. 42 exige intimação regular e análise individual dos créditos; organize prova rastreável, não explicações genéricas.
• Origem comprovada não equivale automaticamente a isenção: confira a tributação específica do § 2º.
• Conta conjunta tem regra própria no § 6º; não presuma litisconsórcio ou exclusão da parcela do cônjuge.
• Exclusão de transferências próprias evita duplicação nesta presunção, não imuniza receita subjacente.
• Sem rito, normas temporais ou provas essenciais, permaneça no diagnóstico preliminar; não invente prazo nem prometa perícia, cancelamento ou redução de multa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100049 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
