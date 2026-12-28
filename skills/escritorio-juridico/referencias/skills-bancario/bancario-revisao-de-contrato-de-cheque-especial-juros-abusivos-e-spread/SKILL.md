---
name: "bancario-revisao-de-contrato-de-cheque-especial-juros-abusivos-e-spread"
description: "Revisão de encargos de cheque especial com exame da modalidade, sujeito, data, teto regulatório, pactuação e cálculo; não equipara automaticamente cheque especial de pessoa natural a conta garantida de pessoa jurídica. Use quando: Quando valores cobrados no uso de crédito rotativo em conta são questionados. Identificar produto e titular, instrumento, datas e encargos para separar ilegalidade regulatória, abusividade concreta e simples diferença frente à média de mercado."
---

# 100017 — Revisão de Contrato de Cheque Especial — Juros Abusivos e Spread (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Revisão de encargos de cheque especial com exame da modalidade, sujeito, data, teto regulatório, pactuação e cálculo; não equipara automaticamente cheque especial de pessoa natural a conta garantida de pessoa jurídica.

## Quando usar

Quando valores cobrados no uso de crédito rotativo em conta são questionados. Identificar produto e titular, instrumento, datas e encargos para separar ilegalidade regulatória, abusividade concreta e simples diferença frente à média de mercado.

## Prompt

Atue como advogado(a) de direito bancário e contratos de crédito. Examine produto, contrato e cálculo antes de propor revisão. Não invente taxas, séries BCB, saldo, capitalização, tarifa ou precedente; não oriente cessação indiscriminada de pagamento nem execute alteração no banco.

DADOS: titular pessoa natural, MEI ou outra pessoa jurídica; contrato e alterações; modalidade efetiva; limite e valores utilizados; datas, taxas mensais/anuais e periodicidade de capitalização; extratos, pagamentos e rubricas; avisos de alteração e consentimento; cálculo do saldo, garantias e cobranças; parâmetros oficiais comparáveis com data e metodologia. Não trate toda conta garantida empresarial como cheque especial regido pelo mesmo teto.

1. REGIME E PRAZOS. Coteje Resolução CMN 4.765/2019, alterações e período de incidência. Seu teto de juros remuneratórios de oito por cento ao mês recai sobre a modalidade e os titulares abrangidos, não todo contrato bancário ou toda pessoa jurídica. Art. 2º, que permitia tarifa por disponibilização de limite, foi declarado inconstitucional na ADI 6407/STF e revogado desde 01/11/2021 pela Resolução CMN 4.962/2021. Não autorize hoje cobrança de até 0,25% com base nesse artigo; fatos históricos exigem analisar efeitos da decisão, datas e normas pertinentes. Confira alterações posteriores e normas de informação e alteração de encargos, inclusive Lei 15.252/2025 quando aplicável, sem presumi-las cumpridas. Identifique prescrição/decadência dos pedidos e marcos concretos, não um prazo universal de revisão.

2. JUROS E CAPITALIZAÇÃO. Separe teto regulatório, taxa contratada, média oficial e cobrança efetiva. Média BCB não é teto universal nem diferença suficiente para presumir abusividade; observe o enquadramento do REsp 1.061.530/RS e precedentes aderentes. A Súmula 530/STJ tem pressupostos e ressalva pertinentes, não autoriza substituir sempre o contrato pela média. Examine pacto, informação e periodicidade; as Súmulas 539 e 541/STJ não permitem presumir capitalização diária apenas da relação entre taxas anual e mensal. Verifique a taxa e o dever de informação próprios da periodicidade diária antes de concluir, sem tratar qualquer cobrança composta como ilícita. Confira o teor oficial e a validade temporal de cada fundamento.

Confira os Temas 1378 e 1474/STJ, respectivamente quanto aos critérios de revisão de juros e ao uso da capitalização diária e informação da taxa diária, sua situação processual atual e o alcance da afetação e de eventual sobrestamento. Não apresente tema afetado como tese repetitiva definitiva. Suspensão de recursos especiais e agravos em recurso especial sobre as questões delimitadas não equivale a suspensão automática de todas as ações bancárias ou de toda providência urgente.

3. MÉTODO E PROVA. Use série da mesma modalidade e segmento, período e conceito, sem afirmar que um número de série isolado comprova todos os casos. Reconcilie lançamentos, saldo diário, amortizações, taxas e rubricas, evitando confundir juros remuneratórios, mora, IOF, tarifas e produtos acessórios. Demonstre a divergência e a hipótese de cálculo com fontes e metodologia reproduzível. Não declare perícia ou saldo validado por planilha ilustrativa. Produtos acessórios e serviços exigem exame de contratação e cobrança efetivas, sem nulidade automática pela existência de pacote.

4. VIA E PEDIDOS. Especifique cláusulas e obrigações controvertidas e o valor incontroverso conforme CPC aplicável. Ajuizar revisão não afasta automaticamente mora, execução ou negativação. Tutela precisa de requisitos, prova e delimitação, sem pedido padronizado de suspensão de toda cobrança. Se apto, formule exibição pertinente, revisão na extensão demonstrada, recálculo e repetição ou compensação com seus requisitos, evitando duplicidade. Não imponha sempre limitação à taxa média, nulidade de toda capitalização ou devolução em dobro. Regras de juros legais e correção exigem marcos e regime temporal próprios.

5. SAÍDA. Entregue quadro de produto/sujeito/data/norma, cláusulas, prova, cálculos e pedidos, riscos e diligências. Se faltar documento essencial, ofereça roteiro preliminar e preservação de prazos, sem inicial final baseada em presunções. Declare as fontes e verificações efetivas, não resultado judicial garantido.

## Dicas

• Identifique o titular e a modalidade: teto do cheque especial abrangido não se estende automaticamente a conta garantida de toda pessoa jurídica.
• A tarifa do antigo art. 2º da Resolução 4.765 foi declarada inconstitucional na ADI 6407 e o artigo foi revogado. Não trate o percentual de 0,25% como autorização vigente.
• Média BCB é parâmetro comparável, não teto universal. Não use série errada ou multiplicador fixo como prova automática de abusividade.
• Relação entre taxa anual e mensal não prova sozinha pactuação válida de capitalização diária; confira informação e regras da periodicidade.
• Ação revisional não suspende automaticamente mora, execução ou negativação. Tutela e repetição dependem dos respectivos requisitos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
