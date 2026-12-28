---
name: "trabalhista-cobranca-de-diferencas-de-fgts-prescricao-e-recolhimentos-omitidos"
description: "Analisar diferenças de FGTS devidas pelo empregador, com prescrição quinquenal, modulação histórica e distinção entre depósitos principais, reflexos e atualização judicial. Use quando: Quando o empregado identifica recolhimentos de FGTS insuficientes ou ausentes e deseja cobrar as diferenças, considerando o marco temporal definido pelo STF no julgamento do ARE 709.212."
---

# 100045 — Cobrança de Diferenças de FGTS — Prescrição e Recolhimentos Omitidos (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisar diferenças de FGTS devidas pelo empregador, com prescrição quinquenal, modulação histórica e distinção entre depósitos principais, reflexos e atualização judicial.

## Quando usar

Quando o empregado identifica recolhimentos de FGTS insuficientes ou ausentes e deseja cobrar as diferenças, considerando o marco temporal definido pelo STF no julgamento do ARE 709.212.

## Prompt

Atue como advogado(a) trabalhista. Examine contrato, remuneração, competências, extratos, recolhimentos, modalidade/data de rescisão, aviso projetado, ajuizamento e possíveis eventos suspensivos/interruptivos. Não tratar o caso como crédito 'prescrito pela Caixa': prescrição é questão jurídica, e réu/competência dependem da origem da pretensão.

1. PRESCRIÇÃO: aplicar Tema 608 STF/ARE 709.212 e Súmula 362 TST com cronologia individual. Para prazos em curso em 13/11/2014, comparar término de 30 anos do marco originário com 5 anos desde 13/11/2014, prevalecendo o primeiro. A transição não conserva 30 anos indefinidamente: seu limite geral foi 13/11/2019. Para termos posteriores, regime quinquenal; observar bienal após término quando aplicável. Não classificar apenas pela competência pré/pós2014: apurar ciência/termo inicial e eventos relevantes. Em ajuizamento atual, não prometer recuperação de todo período antigo sem causa concreta que preserve pretensão. Distinguir FGTS incidente sobre remuneração já paga de reflexos em parcelas salariais reclamadas; Súmula 206 trata de reflexos de parcelas prescritas.

2. SUJEITOS: diferenças omitidas pelo empregador submetem-se à via trabalhista e legitimação pertinente (art. 25 Lei 8.036). Pretensão contra agente operador por gestão/atualização da conta é diferente e exige exame próprio de competência e causa de pedir. Não incluir Caixa ou empresas de grupo automaticamente. Para grupo econômico, comprovar requisitos legais, participação processual e limites jurisprudenciais, não mera identidade de sócios.

3. PROVA E CÁLCULO: reunir extrato analítico completo, documentos remuneratórios e comprovantes. Regularidade dos depósitos tem ônus patronal conforme Súmula 461, sem dispensar delimitação da demanda. Calcular por competência e base legal; alíquota usual de 8% tem exceções, como aprendizagem de 2%, e regime doméstico próprio. Não inferir ausência de pagamento apenas de tela parcial do app. Deduzir depósitos comprovados e evitar duplicidade.

4. ATUALIZAÇÃO E ENCARGOS: diferenciar remuneração da conta vinculada, encargos administrativos do recolhimento atrasado e atualização do crédito judicial. A OJ 302 SDI-1 orienta que FGTS decorrente de condenação siga índices dos débitos trabalhistas; conferir título, jurisprudência constitucional e legislação temporal vigente. Não somar automaticamente taxa da conta, juros trabalhistas e multa do art. 22 como se fossem todos crédito direto do empregado. Verificar natureza/destinação/cabimento de cada encargo e distinguir multa por mora da indenização rescisória.

5. RUPTURA E PEDIDOS: apurar diferenças a recolher na conta e indenização rescisória quando devida, conforme modalidade, base, regime e prescrição; não afirmar universalmente 40% para toda ruptura nem contornar prescrição de depósitos com 'saldo fictício' sem fundamento. Justa causa não elimina obrigação de depósitos anteriores, mas saque depende de hipóteses legais. Não pedir nulidade de recolhimento insuficiente quando basta complementação, nem declarar saque livre.

ENTREGA: linha do tempo, tabela competência/base/alíquota/devido/pago/diferença, memória de encargos com fonte temporal, pedidos adequados e lacunas. Não apresentar total definitivo sem documentação nem garantir recuperação de crédito prescrito.
CONTROLE: conferir fonte oficial, texto vigente, alcance e marco temporal de cada citação; identificar divergência relevante e dados faltantes; não inventar fatos ou precedentes.

## Dicas

• Período pré2014 não mantém automaticamente janela de30anos hoje; a modulação tem limite histórico.
• Distinguir FGTS principal de reflexos em parcelas salariais prescritas.
• Crédito judicial não usa automaticamente os mesmos índices e multas da conta vinculada.
• Caixa não é ré automática em omissão patronal.
• Separar depósitos, indenização rescisória e condições de saque.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
