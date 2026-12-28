---
name: "aeronautico-acao-de-reembolso-de-passagem-recusa-indevida-de-reembolso"
description: "Prepara minuta de restituição de valores de passagem aérea quando se alega recusa ou atraso indevido de reembolso. Distingue desistência do passageiro, alteração ou cancelamento pelo transportador, tarifas e utilização parcial, aplicando os artigos corretos da Resolução ANAC 400/2016 e examinando CDC, contrato, datas e prova. Devolução em dobro e dano moral dependem de pressupostos próprios. Use quando: - O passageiro escolheu reembolso entre as alternativas cabíveis por alteração, cancelamento, atraso ou preterição, mas a quantia não foi restituída corretamente. - A desistência satisfaz o art. 11 da Resolução ANAC 400 ou outra hipótese legal/contratual comprovada de restituição. - A cobrança de multa, retenção de tarifas ou cálculo de reembolso é impugnado com base no contrato e nas regras aplicáveis. - Houve imposição de crédito sem concordância ou descumprimento do prazo de reembol..."
---

# 11 — Ação de Reembolso de Passagem (Recusa Indevida de Reembolso) (Aeronáutico)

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

Prepara minuta de restituição de valores de passagem aérea quando se alega recusa ou atraso indevido de reembolso. Distingue desistência do passageiro, alteração ou cancelamento pelo transportador, tarifas e utilização parcial, aplicando os artigos corretos da Resolução ANAC 400/2016 e examinando CDC, contrato, datas e prova. Devolução em dobro e dano moral dependem de pressupostos próprios.

## Quando usar

- O passageiro escolheu reembolso entre as alternativas cabíveis por alteração, cancelamento, atraso ou preterição, mas a quantia não foi restituída corretamente.
- A desistência satisfaz o art. 11 da Resolução ANAC 400 ou outra hipótese legal/contratual comprovada de restituição.
- A cobrança de multa, retenção de tarifas ou cálculo de reembolso é impugnado com base no contrato e nas regras aplicáveis.
- Houve imposição de crédito sem concordância ou descumprimento do prazo de reembolso, exigindo análise de responsabilidade, mora e prejuízos.
- O caso envolve compra remota ou emissão com pontos: conferir a disciplina específica e a jurisprudência atual antes de equiparar todos os cancelamentos.

## Prompt

```
Você é advogado com atuação em transporte aéreo e Direito do Consumidor. Prepare minuta de ação de reembolso de passagem conforme os fatos, documentos e escolha efetiva do passageiro. Não presuma que toda desistência dá restituição integral nem que toda demora gera devolução em dobro ou dano moral.

## Dicas

- O prazo geral do art. 29 da Resolução 400 é sete dias da solicitação, respeitando os meios de pagamento; não há a divisão sete dias úteis/cartão versus trinta dias/outros no texto vigente. Guarde pedido, resposta e estorno.
- Discrimine preço, tarifas aeroportuárias, encargos governamentais, serviços opcionais e multa. O art. 29, parágrafo único, remete ao art. 4º, § 1º, II e III; não peça os mesmos componentes duas vezes.
- Crédito depende de concordância, informação escrita e utilização livre nos termos do art. 31. Confira se houve aceitação e qual o seu alcance.
- Desistência em 24 horas exige compra com antecedência mínima de sete dias para a regra do art. 11. Para compra remota, examine também CDC, art. 49, e o estado atual da controvérsia, sem anunciar voto isolado como decisão definitiva.
- Dobro não decorre de toda demora de reembolso: identifique cobrança/pagamento indevidos e aplique os requisitos e ressalvas do Tema 929. Dano moral, prescrição, juros e despesas dependem do caso e do rito; não prometa resultado superior por contratar advogado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
