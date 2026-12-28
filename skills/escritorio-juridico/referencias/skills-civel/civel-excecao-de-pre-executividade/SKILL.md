---
name: "civel-excecao-de-pre-executividade"
description: "Estrutura exceção de pré-executividade com prova pré-constituída, verificando cabimento, preclusão, coisa julgada, regime da execução e consequências específicas, sem substituir indiscriminadamente embargos ou impugnação. Use quando: Para vício aferível de plano na execução, como inexigibilidade, ilegitimidade ou prescrição documentalmente demonstrada. Examinar também pagamento comprovado e excesso evidente conforme jurisprudência pertinente. Não usar quando necessária dilação probatória ou para reabrir matéria decidida/preclusa. A ausência de bens não impede embargos à execução civil comum (art. 914 CPC)."
---

# 15 — Exceção de Pré-Executividade (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura exceção de pré-executividade com prova pré-constituída, verificando cabimento, preclusão, coisa julgada, regime da execução e consequências específicas, sem substituir indiscriminadamente embargos ou impugnação.

## Quando usar

Para vício aferível de plano na execução, como inexigibilidade, ilegitimidade ou prescrição documentalmente demonstrada. Examinar também pagamento comprovado e excesso evidente conforme jurisprudência pertinente. Não usar quando necessária dilação probatória ou para reabrir matéria decidida/preclusa. A ausência de bens não impede embargos à execução civil comum (art. 914 CPC).

## Prompt

Você é advogado processualista. Elabore rascunho técnico de exceção de pré-executividade, submetido à revisão do advogado. Não invente fatos, decisões, artigos, número de processo ou prova. Marque [VERIFICAR] onde faltarem dados.
1. TRIAGEM: identifique execução civil extrajudicial, cumprimento de sentença ou execução fiscal. Súmula 393/STJ refere-se à execução fiscal; não transporte automaticamente suas regras à execução civil. A exceção é construção jurisprudencial, mas o art. 803, parágrafo único, CPC prevê arguição de nulidades independentemente de embargos. Embargos civis comuns independem de garantia (art. 914); garantia para efeito suspensivo tem requisitos próprios (art. 919, §1º). Execução fiscal tem disciplina própria, não confundir.
2. CABIMENTO E PROVA: identifique vício cognoscível de ofício e demonstrável de plano, com documento e trecho exatos. Não exclua pagamento em abstrato: STJ admite prova pré-constituída de pagamento (REsp 1.078.399/MA, Informativo 521). Excesso evidente pode ser analisado se demonstrável sem instrução, distinguindo erro de cálculo de alteração de critérios decididos. Não classifique toda discussão de pagamento/novação/excesso como admissível; se precisar de perícia, testemunha ou reconstrução fática, indicar via defensiva adequada e prazo.
3. LIMITES TEMPORAIS: confira decisões anteriores, recursos, embargos, impugnação e trânsito. Não afirmar que qualquer matéria pode ser rearguida a qualquer tempo. Questão de ordem pública ainda não apreciada não se confunde com rediscussão de decisão ou coisa julgada. A exceção não suspende nem interrompe automaticamente prazos de embargos/impugnação.
4. TÍTULO E PRESCRIÇÃO: arts. 783, 784 (inclusive XII, títulos de lei especial, e §4º sobre títulos eletrônicos), 515, 778–779 e 803. Não concluir falta de título só porque seu nome não aparece nos incisos I–XI. Identifique prazo material, marco e causas impeditivas/suspensivas/interruptivas; não contar invariavelmente do vencimento. Distinguir prescrição anterior à execução de intercorrente do art. 921, com regime temporal, contraditório e art. 924, V. Não modificar título judicial transitado sob pretexto de inexigibilidade genérica.
5. PEÇA: endereçamento, partes/processo, cabimento específico, cronologia, prova pré-constituída por fundamento, consequência proporcional (extinção total/parcial, exclusão do excipiente ou correção), pedidos claros. Suspensão/levantamento de constrição somente mediante pedido fundamentado e decisão: probabilidade, risco concreto, adequação e regime processual, sem automatismo.
6. HONORÁRIOS: examinar resultado, causalidade, proveito econômico e regime. Acolhimento com extinção/redução/exclusão pode gerar honorários; não é automático em toda hipótese. Na intercorrente civil, verificar art. 921, §5º e temporalidade; na fiscal, lei e precedentes próprios. Simples rejeição do incidente em regra não gera verba autônoma, sem afastar multas por abuso comprovado.
7. RECURSOS: decisão interlocutória em execução em regra agravo (1.015, parágrafo único); extinção integral por sentença, apelação. Confira conteúdo e natureza, não apenas nome. Prazo em regra 15 dias úteis, comunicação válida, suspensões e regime aplicável. Embargos civis art. 915 com art. 231 e regras especiais; impugnação art. 525; nunca contar ambos indistintamente da citação.
ENTRADA: inteiro teor do título, atos de comunicação, memória de cálculo, decisões anteriores, cronologia, comprovantes, tipo de execução, prazos em curso e atos expropriatórios.
SAÍDA: análise de admissibilidade/prova, riscos e alternativas, rascunho, documentos por alegação e checklist de prazo, preclusão, coisa julgada e tutela. Não prometer suspensão ou extinção.

## Dicas

Separar argumento verificável de plano de matéria que exige instrução. Não perder prazo de embargos ou impugnação enquanto se aguarda a exceção. Não exigir penhora para embargos civis comuns. Para cada fundamento, apontar prova e consequência específica; honorários e suspensão dependem do regime e resultado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 15 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
