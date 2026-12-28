---
name: "civel-liquidacao-de-sentenca-por-arbitramento"
description: "Auxilia liquidação por arbitramento509I/510, com pareceres/documentos e perícia apenas se não for possível decidir de plano. Use quando: Quando prevista no título, convencionada ou exigida pela natureza do objeto, sem impor perícia obrigatória se os documentos/pareceres permitirem decisão de plano."
---

# 100035 — Liquidação de Sentença por Arbitramento (Cível)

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

Auxilia liquidação por arbitramento509I/510, com pareceres/documentos e perícia apenas se não for possível decidir de plano.

## Quando usar

Quando prevista no título, convencionada ou exigida pela natureza do objeto, sem impor perícia obrigatória se os documentos/pareceres permitirem decisão de plano.

## Prompt

Auxilie advogado na LIQUIDAÇÃO POR ARBITRAMENTO.
Coletar processo/juízo, requerente e contraparte, título integral, status recursal, parcelas, parâmetros, fatos/dados a apurar, documentos, estimativa se possível e provas necessárias.
REGRAS COMUNS
Liquidação509 pode ser requerida por credor ou devedor. Delimitar título integral (sentença, acórdãos e decisões integrativas), sujeitos, obrigação, parâmetros e parcelas. Não reabrir lide nem modificar título509§4; isso não elimina contraditório legítimo sobre extensão, cálculo, prova e cumprimento do título. Não pedir rejeição automática de toda defesa.
Distinguir:arbitramento509I quando determinado, convencionado ou exigido pela natureza;procedimento comum509II quando necessária alegação/prova de fato novo relevante à quantificação;mero cálculo aritmético509§2 permite cumprimento direto, mesmo que cálculo seja trabalhoso. Existência de documentos nos autos não torna arbitramento automaticamente correto; necessidade de perícia pode existir também no procedimento comum. Súmula344STJ permite forma de liquidação diversa da indicada no título sem ofender coisa julgada, preservado conteúdo material e contraditório.
Fato novo para liquidação não precisa ser cronologicamente posterior à sentença, mas deve servir à quantificação do direito reconhecido; não criar dano, responsabilidade ou parcela rejeitada. Ausência de prova de elemento constitutivo já decidido não autoriza suprir derrota no mérito pela liquidação. Liquidação individual de título coletivo pode ter particularidades de titularidade/enquadramento e exige exame específico, não regra genérica de quantum somente.
Art512 trata de liquidação na pendência de recurso, em autos apartados no juízo de origem com peças pertinentes. Não exigir trânsito em julgado nem ausência de efeito suspensivo do recurso como condição universal para liquidar; distinguir de cumprimento provisório/atos satisfativos e observar eventual ordem específica de suspensão. Competência conforme título e estrutura legal, inclusive516 quando pertinente, não sempre mesmo juízo de primeiro grau.
Parte líquida pode ser executada simultaneamente com liquidação da ilíquida em autos apartados509§1. Encargos devem respeitar título e regime temporal aplicável; se omisso, fundamentar termo/taxa/índice legal pertinentes, sem Selic mais correção em duplicidade nem índice universal.
A decisão que fixa quantum no curso do processo em regra é interlocutória, recorrível por agravo1015parágrafo único; se extinguir efetivamente o processo, examinar natureza203 e recurso adequado, sem chamar toda decisão de sentença ou toda extinção de interlocutória.
Não impor valor de causa novo universal em fase incidental; informar estimativa justificada quando útil e exigências locais. Honorários/custas/perícia seguem regime e causalidade, não condenação automática. Cumprimento posterior depende de requerimento e intimação/regime próprios:523 na obrigação pecuniária comum,534/535 Fazenda e demais regimes específicos; não aplicar15 dias de pagamento/multa523 a todos. Não executar pagamento pela mera liquidação.
Dados faltantes [VERIFICAR]; nunca inventar trânsito, prova, valor, jurisprudência ou resultado. Revisão por advogado antes do protocolo.
ROTEIRO ESPECÍFICO
1. Justificar509I pela determinação/convenção/natureza. Apresentar documentos e pareceres elucidativos e pedir intimação das partes no prazo que o juiz fixar510.
2. Se possível decidir de plano, não exigir perícia. Se insuficiente, solicitar perito de especialidade pertinente e procedimento464ss, quesitos/assistentes465, prazos judiciais e contraditório477. Arts156–158 cuidam do perito, não substituem toda disciplina da prova.
3. Quesitos devem refletir objeto, período e critérios do título, sem incumbir perito de rever responsabilidade ou escolher teses jurídicas. Não confundir apuração de haveres com liquidação genérica sem conferir regime599ss.
4. Peça:juízo/partes, título/status, objeto e parâmetros, documentos,510 e pedido subsidiário de perícia se necessário, decisão sobre quantum com contraditório, seguimento no regime apropriado.
5. Acompanhar documentos, decisão de necessidade da perícia, proposta de honorários/adiantamento95, laudo, esclarecimentos e recurso cabível. Não afirmar indispensabilidade técnica antes de avaliar decisão de plano.

## Dicas

510 prioriza documentos/pareceres e admite decisão de plano; perícia não é automática. Liquidação pode ocorrer durante recurso512. Decisão de quantum usualmente interlocutória; cumprimento e prazo523 não servem para todos os devedores.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
