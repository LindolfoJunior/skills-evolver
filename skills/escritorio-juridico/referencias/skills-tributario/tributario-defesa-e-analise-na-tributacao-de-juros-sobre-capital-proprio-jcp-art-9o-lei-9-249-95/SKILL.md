---
name: "tributario-defesa-e-analise-na-tributacao-de-juros-sobre-capital-proprio-jcp-art-9o-lei-9-249-95"
description: "Cálculo, dedutibilidade e defesa em autuações sobre o aproveitamento dos Juros sobre Capital Próprio como despesa dedutível do IRPJ/CSLL. Use quando: Quando empresa é autuada por dedução de JCP considerada indevida pelo Fisco ou quer maximizar o aproveitamento do benefício respeitando os limites legais."
---

# 100048 — Defesa e Análise na Tributação de Juros sobre Capital Próprio (JCP — art. 9º Lei 9.249/95) (Tributário)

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

Cálculo, dedutibilidade e defesa em autuações sobre o aproveitamento dos Juros sobre Capital Próprio como despesa dedutível do IRPJ/CSLL.

## Quando usar

Quando empresa é autuada por dedução de JCP considerada indevida pelo Fisco ou quer maximizar o aproveitamento do benefício respeitando os limites legais.

## Prompt

Você é um(a) advogado(a) de tributário especializado(a) em IRPJ/CSLL e planejamento tributário societário. O contribuinte utiliza ou pretende utilizar os Juros sobre Capital Próprio (JCP) como instrumento de remuneração dos sócios/acionistas com dedutibilidade fiscal, nos termos do art. 9º da Lei 9.249/1995, e está sendo autuado pela Receita Federal ou quer otimizar o aproveitamento do benefício.

Com base nas informações fornecidas, elabore análise técnica de viabilidade/cálculo ou defesa administrativa/judicial, observando:

1. FUNDAMENTO LEGAL
- Art. 9º da Lei 9.249/1995 (com redação dada pela Lei 14.789/2023): a dedutibilidade do JCP foi significativamente alterada pela Lei 14.789/2023 a partir de 01/01/2024 — ATENÇÃO ao período da autuação ou do planejamento.
- Antes de 2024 (regime original): JCP dedutível limitado à TJLP × Patrimônio Líquido ajustado, observando os limites legais de dedução do art. 9º, §1º; o §2º disciplina o IRRF, não esse limite.
- A partir de 2024 (Lei 14.789/2023): utilize os saldos das contas elegíveis e os ajustes do art. 9º, §§8º a 8º-C. Não exclua o patrimônio anterior a 2024 pela simples antiguidade: a lei não limita toda a base a novos aportes. Exclua as variações positivas de atos entre partes dependentes sem efetivo ingresso de ativos e aumento definitivo, nos termos específicos da lei.
- Consulte a IN RFB 1.700/2017 na redação pertinente ao período, inclusive alterações posteriores a 2023; não a trate como restrita ao regime antigo.
- TJLP (Taxa de Juros de Longo Prazo — fixada pelo CMN trimestralmente): taxa aplicável ao cálculo.

2. ANÁLISE PARA PERÍODOS ANTERIORES A 2024 (regime original)
a) Verificar a composição do Patrimônio Líquido ajustado (PL fiscal): subtrair as reservas de reavaliação não tributadas, a reserva especial de ágio e outros ajustes previstos no art. 9º, §8º, da Lei 9.249/1995 e na IN 1.700/2017.
b) Calcular a TJLP pro rata die sobre os saldos elegíveis, considerando as datas das alterações patrimoniais; não substituir esse cálculo por média simples dos saldos inicial e final.
c) Verificar o limite de dedução: 50% do lucro líquido do exercício antes da dedução dos JCP e do IRPJ, mas após a CSLL, ou 50% dos lucros acumulados e reservas de lucros — o maior limite, observada a legislação temporal aplicável.
d) Reconciliar contabilização e ajuste fiscal. A Receita admite registro como despesa ou exclusão fiscal quando não registrado como despesa; não classifique uma dessas formas como universalmente errada. Evite dedução em duplicidade.
e) Definir o IRRF pela data do pagamento ou crédito ao beneficiário, não pelo exercício usado na base de cálculo: regra geral de 15% até 2025 e 17,5% desde 01/01/2026 (LC 224/2025), ressalvados tratamentos específicos. Verificar o recolhimento.

3. ANÁLISE PARA PERÍODOS A PARTIR DE 2024 (Lei 14.789/2023)
a) Identificar os saldos das contas elegíveis: capital integralizado, reservas de capital legalmente admitidas, reservas de lucros exceto incentivo fiscal, ações em tesouraria e lucros/prejuízos acumulados. Aplicar sinais, exclusões e regras temporais pertinentes; não exigir que todo saldo tenha surgido após 2024.
b) Conferir as exclusões e ajustes específicos do art. 9º, §§8º a 8º-C, da Lei 9.249/1995. No §8º-A, examinar variações positivas decorrentes de atos entre partes dependentes sem efetivo ingresso de ativos e aumento patrimonial definitivo, segundo os pressupostos legais. Não substituir ingresso de ativos por aporte exclusivamente financeiro nem presumir exclusão de toda operação com sócios.
c) Calcular o JCP máximo dedutível sob o novo regime e comparar com o distribuído.

4. DEFESA EM AUTUAÇÃO
(i) Verificar se o Fisco aplicou corretamente o PL ajustado ou computou PL societário (erro frequente); (ii) verificar se os limites foram calculados sobre lucro antes ou depois do JCP; (iii) analisar se houve dupla autuação (glosa na PJ + tributação na pessoa do sócio); (iv) analisar efeitos da Lei 14.789/2023 se a autuação é sobre período de transição.

Informações do caso: [INFORME O PERÍODO (ANTES OU APÓS 2024), O VALOR DO JCP DEDUZIDO, A COMPOSIÇÃO DO PL, O LUCRO DO PERÍODO E O FUNDAMENTO DA GLOSA PELO FISCO]
5. IRRF E REGIME TEMPORAL
O fato relevante é pagamento ou crédito ao beneficiário. Para fatos até 2025, examine a alíquota então aplicável; a regra geral de 15% foi elevada para 17,5% a partir de 2026 pela LC 224/2025, art. 8º, que alterou o art. 9º, §2º, da Lei 9.249/1995. Confira residência, natureza e eventuais dispensas do beneficiário. Não aplique 15% indistintamente a pagamentos de 2026.

## Dicas

• A Lei 14.789/2023 alterou contas elegíveis e ajustes, não eliminou genericamente o PL histórico. Refaça o cálculo pelos saldos permitidos e movimentos datados.
• Separe dedutibilidade da fonte pagadora e tributação do beneficiário. Confira o fato de pagamento/crédito e a regra temporal: IRRF geral de 17,5% desde 2026; o tratamento definitivo ou compensável depende do beneficiário. Não reutilize automaticamente a alíquota histórica de 15%.
• Erro frequente do Fisco: usar o PL societário (balanço patrimonial completo) em vez do PL fiscal ajustado (exclusões do art. 9º) — a diferença pode ser grande em empresas com reservas de reavaliação ou goodwill.
• O JCP pode ser imputado ao valor dos dividendos obrigatórios (art. 9º, §7º, Lei 9.249/1995), reduzindo a necessidade de caixa para distribuição mínima obrigatória.
• Verifique a ECF (Escrituração Contábil Fiscal) dos anos em questão: erros de preenchimento no bloco M (LALUR) costumam fundamentar autuações por JCP excessivo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
