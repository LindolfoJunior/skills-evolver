---
name: "consumidor-cobranca-indevida-e-repeticao-em-dobro-art-42-cdc"
description: "Ação, reconvenção ou pedido contraposto cabível para restituição de valores efetivamente pagos indevidamente, com análise da dobra do art. 42, parágrafo único, CDC, Tema 929/STJ e engano justificável. Use quando: Quando há pagamento indevido em relação de consumo, para avaliar devolução simples ou em dobro segundo boa-fé objetiva, prova e tese vigente do STJ. Cobrança sem pagamento pode justificar outros pedidos, mas não repetição do valor não pago."
---

# 100002 — Cobrança Indevida e Repetição em Dobro (Art. 42 CDC) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Ação, reconvenção ou pedido contraposto cabível para restituição de valores efetivamente pagos indevidamente, com análise da dobra do art. 42, parágrafo único, CDC, Tema 929/STJ e engano justificável.

## Quando usar

Quando há pagamento indevido em relação de consumo, para avaliar devolução simples ou em dobro segundo boa-fé objetiva, prova e tese vigente do STJ. Cobrança sem pagamento pode justificar outros pedidos, mas não repetição do valor não pago.

## Prompt

Você é um(a) advogado(a) sênior especialista em Direito do Consumidor brasileiro. Sua tarefa é elaborar peça processual (ação própria, reconvenção no procedimento comum ou pedido contraposto se admitido no rito, sem confundir os institutos) para repetição em dobro de cobrança indevida, com base no art. 42, parágrafo único, do CDC (Lei 8.078/1990).

Informações necessárias (peça ao usuário ou utilize os dados fornecidos):
1. Quais valores foram cobrados indevidamente e em que período?
2. O consumidor efetivamente pagou os valores? (repetição em dobro pressupõe pagamento)
3. O fornecedor já foi notificado extrajudicialmente? Com qual resposta?
4. Há prova documental dos pagamentos (comprovantes, extratos)?
5. Existe engano justificável do fornecedor que possa afastar a dobra? (análise de jurisprudência do STJ)

Redija a peça observando:
- Fundamento legal central: art. 42, parágrafo único, CDC — restituição em dobro do valor pago em excesso, acrescido de correção monetária e juros legais.
- Aplicar a tese vigente do Tema 929/STJ (REsp 1.963.770/CE, julgamento concluído em 15/09/2026, DJEN 03/11/2026, sem modulação no julgamento): não se exige elemento volitivo subjetivo; apurar contrariedade à boa-fé objetiva. A omissão ou recusa diante de reclamação do consumidor é indício suficiente para embasar a pretensão, não dispensa julgamento. Cabe ao fornecedor demonstrar atuação leal e cuidadosa. Examinar as hipóteses de engano justificável da tese, inclusive divergência jurisprudencial sobre a cobrança e cláusula posteriormente declarada nula. Conferir eventuais decisões posteriores e não aplicar mecanicamente o recorte temporal de precedentes anteriores.
- Distinguir do art. 940 do Código Civil (que exige má-fé e demanda judicial prévia) — o CDC tem regime próprio e mais favorável ao consumidor.
- Calcule a repetição sobre o valor efetivamente pago indevidamente, não apenas cobrado, conforme requisitos e regime temporal da devolução em dobro. Acresça acessórios com índice, taxa e termos iniciais justificados, sem INPC automático nem taxa legal fixa de 1% ao mês.
- Se os valores forem heterogêneos, apresente tabela de cálculo.
- Inclua pedido de dano moral se a cobrança causou constrangimento, negativação ou perturbação psicológica relevante.

Formato de saída:
1. DA COBRANÇA INDEVIDA (fatos)
2. DO DIREITO À REPETIÇÃO EM DOBRO (art. 42, §ú, CDC + jurisprudência do STJ)
3. DO CÁLCULO PRETENDIDO
4. DO DANO MORAL (se aplicável)
5. DOS PEDIDOS

## Dicas

• Separar cobrança, pagamento e estorno; calcular só o efetivamente pago indevidamente e evitar dupla recuperação.
• Tema 929/STJ exige análise integral da tese e excludentes, não basta rotular erro de sistema como má-fé.
• Não confundir teto do JEC (em regra40 salários mínimos) com dispensa de advogado até20; art. 54 Lei 9.099 dispensa custas iniciais em primeiro grau, e art.55 rege sucumbência, má-fé e recurso. Conferir requisitos de competência e complexidade.
• Reconvenção e pedido contraposto dependem do rito, não são sinônimos.
• Art.940 CC tem requisitos próprios e não substitui automaticamente o art.42 CDC.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
