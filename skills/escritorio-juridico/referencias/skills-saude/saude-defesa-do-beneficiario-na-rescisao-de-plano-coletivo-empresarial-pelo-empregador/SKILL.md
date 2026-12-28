---
name: "saude-defesa-do-beneficiario-na-rescisao-de-plano-coletivo-empresarial-pelo-empregador"
description: "Examina manutenção de cobertura após demissão ou aposentadoria e os efeitos do cancelamento do plano coletivo pelo empregador. Aplica contribuição, opção informada, prazos e custeio dos arts. 30–31, distinguindo suspensão do contrato de trabalho, continuidade clínica, portabilidade e eventual oferta individual. Use quando: Quando trabalhador ou dependentes perdem cobertura por desligamento, aposentadoria, alteração ou cancelamento do coletivo empresarial, ou quando há controvérsia sobre contribuição, comunicação, custo integral e período de permanência. Também para diferenciar suspensão por benefício incapacitante de efetiva extinção do emprego e avaliar a medida contra cada responsável."
---

# 100010 — Defesa do Beneficiário na Rescisão de Plano Coletivo Empresarial pelo Empregador (Saúde)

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

Examina manutenção de cobertura após demissão ou aposentadoria e os efeitos do cancelamento do plano coletivo pelo empregador. Aplica contribuição, opção informada, prazos e custeio dos arts. 30–31, distinguindo suspensão do contrato de trabalho, continuidade clínica, portabilidade e eventual oferta individual.

## Quando usar

Quando trabalhador ou dependentes perdem cobertura por desligamento, aposentadoria, alteração ou cancelamento do coletivo empresarial, ou quando há controvérsia sobre contribuição, comunicação, custo integral e período de permanência. Também para diferenciar suspensão por benefício incapacitante de efetiva extinção do emprego e avaliar a medida contra cada responsável.

## Prompt

Atue como advogado de saúde suplementar e relações de trabalho. Examine o direito de manutenção e a medida adequada a partir dos fatos, sem prometer conversão automática em plano individual, preço congelado ou permanência vitalícia incondicionada.

COLETE: trabalhador/representação, empregador, operadora/autogestão e administradora; contrato, data/adaptação, segmentação, vínculo com normas trabalhistas e modalidade; motivo e data do desligamento, aposentadoria e eventual permanência em atividade ou suspensão; período e natureza da contribuição, descontos e comprovantes, coparticipação, subsídio e custo de dependentes; sucessões de empresa/operadora; comunicação inequívoca da opção e resposta; novo emprego e acesso a plano; dependentes, óbito, tratamento e urgência; cancelamento total ou troca de operadora/contrato, regras do plano e custos de ativos/inativos. Não confunda tempo de serviço com tempo contributivo nem aposentadoria por incapacidade com rescisão automática.

1. VERIFIQUE QUEM TEM DIREITO: arts. 30 e 31 da Lei 9.656/1998 e RN 488/2022 exigem contribuição para o custeio e pressupostos próprios. Só coparticipação/franquia por utilização e pagamentos apenas de dependentes não equivalem à contribuição do titular nos termos regulatórios. O Tema 989/STJ afasta permanência legal quando o plano era custeado exclusivamente pelo empregador, ressalvadas vantagens expressas contratuais ou coletivas. A distinção não elimina outras proteções incidentes. Considere períodos efetivos anteriores, troca de operadora, adaptação/migração e sucessão nos termos da norma; não limite a análise ao último holerite ou à última operadora.

2. CALCULE PRAZO E PAGAMENTO: para demitido/exonerado sem justa causa, manutenção de um terço do período contributivo, mínimo de seis e máximo de vinte e quatro meses, com pagamento integral. Pedido de demissão e justa causa não se enquadram automaticamente no art. 30; eventual nulidade do desligamento ou vantagem normativa exige fundamento e prova próprios, não suposta corrente genérica por desamparo. Aposentado com dez anos de contribuição tem manutenção por prazo indeterminado sob as condições legais; com menos de dez, um ano por ano contributivo, sem isenção de custeio. Não chame isso de direito vitalício imune às hipóteses de extinção, inadimplência ou cancelamento legítimo. Inclua dependentes e hipóteses de óbito conforme lei/regulamento, observando vantagens adicionais válidas.

3. CONTE A OPÇÃO CORRETAMENTE: RN 488, arts. 10–12, prevê trinta dias em resposta à comunicação inequívoca do empregador sobre a opção de manutenção. Não conte automaticamente do desligamento ou do recebimento das verbas rescisórias. Examine conteúdo, momento, destinatário e prova; a exclusão comunicada à operadora exige conferência das informações previstas na norma. Ausência de comunicação não apaga contraprestações nem afasta toda obrigação de agir. Documente manifestação da opção, pedidos de informação e meios de pagamento sem inventar aceite.

4. DISTINGA CUSTEIO E IMUTABILIDADE: mesmas condições assistenciais não significam somente o antigo desconto salarial ou preço congelado. O beneficiário assume o custo integral pertinente, com critérios de contribuição e reajustes válidos. Para aposentados, confronte Tema 1.034/STJ: soma contributiva, paridade de modelo e contribuição de ativos/inativos, pagamento integral e possibilidade de mudanças sem direito adquirido à operadora/plano/modelo antigo. Não reproduza automaticamente permissões regulatórias de plano exclusivo/custeio diferenciado se incompatíveis com o precedente e o caso. Exija memória de cálculo, tabelas e subsídios, sem presumir qualquer aumento abusivo ou aplicar a inativos isoladamente o índice de plano individual.

5. TRATE SITUAÇÕES DIFERENTES: se há suspensão do vínculo por auxílio-doença acidentário ou aposentadoria por invalidez, examine Tema 220/TST e Súmula 440, manutenção nas condições anteriores e enquadramento real; não transforme suspensão em desligamento para impor novo custeio integral dos arts. 30–31. Para benefício não acidentário, confira jurisprudência e fundamento específicos, sem extensão automática de todo enunciado. Se o empregador cancela o coletivo inteiro, confira art. 26 da RN 488, eventual novo contrato, dever de informação, continuidade clínica pertinente e RN 438 art. 8º; não prometa manutenção de contrato inexistente para sempre. Oferta individual depende das normas incidentes e de a operadora comercializar a modalidade, não obrigação universal de criá-la. Portabilidade não exige um ano prévio indistintamente e não garante o mesmo preço ou rede.

6. ESCOLHA A VIA E OS PEDIDOS: identifique conduta e responsabilidade de operadora, empregador e eventual administradora, sem litisconsórcio obrigatório universal. Competência depende do pedido e da origem da obrigação; no âmbito pertinente do IAC 5/STJ, autogestão empresarial vai à Justiça comum, exceto benefício regulado em contrato de trabalho, convenção ou acordo coletivo, quando cabe Justiça do Trabalho, inclusive aposentado/dependente. CDC não se aplica automaticamente a autogestão ou ao empregador. Tutela exige probabilidade e perigo concreto, delimitação do período/cobertura, contraprestação, prazo e cumprimento proporcional. Restabelecimento, manutenção legal e continuidade temporária por tratamento são pedidos distintos; confronte Tema 1.082 e seus esclarecimentos quando incidente. Reembolso e dano moral exigem fatos, despesas, nexo e repercussão, sem gratuidade ou indenização presumidas.

ENTREGUE: cronologia, quadro de contribuições e cálculo verificável do prazo/custo, opção e comunicações, regime da relação de trabalho, direitos de dependentes, normas e precedentes com alcance, estratégia e pedidos principal/subsidiário, provas faltantes e próximos passos. Não cite portaria genérica do MTE sem identificá-la nem afirme que todas vantagens ou acordos são inválidos. Não declare contratação, aceitação, protocolo ou restabelecimento sem prova.

## Dicas

O prazo de opção depende de comunicação inequívoca sobre a manutenção. Contribuição do titular é diferente de coparticipação e gasto com dependentes; some períodos válidos e confira o custeio integral. Tema 1.034 exige exame da paridade, sem congelar plano ou preço. Aposentadoria por incapacidade pode suspender o contrato de trabalho e ter proteção própria; cancelamento coletivo, manutenção dos arts. 30 e 31 e portabilidade não são a mesma solução.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
