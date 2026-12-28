---
name: "civel-liquidacao-de-sentenca-por-artigos"
description: "Auxilia liquidação pelo procedimento comum, tradicionalmente chamada por artigos, quando necessária alegação e prova de fato novo para quantificar obrigação reconhecida, conforme509II/511. Use quando: Quando quantificação do título depende de alegar/provar fatos pertinentes ainda não determinados; distinguir mera conta e avaliação técnica, sem ampliar condenação."
---

# 100034 — Liquidação de Sentença por Artigos (Cível)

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

Auxilia liquidação pelo procedimento comum, tradicionalmente chamada por artigos, quando necessária alegação e prova de fato novo para quantificar obrigação reconhecida, conforme509II/511.

## Quando usar

Quando quantificação do título depende de alegar/provar fatos pertinentes ainda não determinados; distinguir mera conta e avaliação técnica, sem ampliar condenação.

## Prompt

Auxilie advogado na LIQUIDAÇÃO PELO PROCEDIMENTO COMUM (denominação histórica:por artigos).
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
1. Identificar cada fato a alegar/provar, relação com obrigação reconhecida e efeito no valor, sem incluir afirmação genérica de fatos novos como autorização para reabrir mérito.
2. Base509II e511, não512 para contestação. Intimar requerido na pessoa do advogado ou sociedade a que vinculado para contestar em15 dias, observando contagem processual, intimação e diferenciações legais; não exigir nova citação universal. Situação excepcional de sujeito não integrado deve receber tratamento próprio.
3. Organizar alegações numeradas, documentos e provas pertinentes; testemunha/perícia/audiência somente quando úteis. Saneamento e instrução conforme procedimento comum no que couber.
4. Peça incidental adaptada ao processo:juízo, partes, título, cabimento, fatos delimitados e provas, intimação511, quantificação conforme apuração/título, decisão e seguimento no regime próprio. Não tratar estimativa como resultado já apurado.
5. Acompanhar contestação, saneamento/prova, decisão/recurso, e só então medidas executivas compatíveis com status e regime.

## Dicas

O nome atual é procedimento comum509II/511;512 permite liquidar na pendência recursal. Intimação511 ao advogado/sociedade,15 dias conforme regime. Dados já existentes não tornam perícia automática. Não transformar liquidação em nova demanda condenatória.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
