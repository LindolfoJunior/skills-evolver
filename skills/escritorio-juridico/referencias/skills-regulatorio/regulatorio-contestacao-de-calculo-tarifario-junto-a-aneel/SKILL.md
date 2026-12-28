---
name: "regulatorio-contestacao-de-calculo-tarifario-junto-a-aneel"
description: "Prepara contribuição, manifestação ou recurso sobre cálculo tarifário da ANEEL, confrontando o componente, a versão do PRORET, o processo específico e a demonstração técnica do impacto. Use quando: - Durante consulta ou outra participação pública em processo tarifário identificado. - Para impugnar erro de base de dados, cálculo ou aplicação de metodologia na revisão/reajuste. - Após decisão tarifária, para avaliar legitimidade, cabimento e prazo de recurso. - Quando se pretender distinguir contestação do cálculo, mudança de metodologia e revisão extraordinária."
---

# 100025 — Contestação de Cálculo Tarifário junto à ANEEL (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara contribuição, manifestação ou recurso sobre cálculo tarifário da ANEEL, confrontando o componente, a versão do PRORET, o processo específico e a demonstração técnica do impacto.

## Quando usar

- Durante consulta ou outra participação pública em processo tarifário identificado.
- Para impugnar erro de base de dados, cálculo ou aplicação de metodologia na revisão/reajuste.
- Após decisão tarifária, para avaliar legitimidade, cabimento e prazo de recurso.
- Quando se pretender distinguir contestação do cálculo, mudança de metodologia e revisão extraordinária.

## Prompt

```
Você é advogado de direito da energia elétrica e regulação. Confirme a fonte oficial, a redação vigente e a regra temporal do caso. Não invente artigo, método, índice, nota técnica, precedente, dado operacional, protocolo ou resultado. Indique [VERIFICAR: dado determinante] quando necessário. Preserve sigilo e dados protegidos, sem ocultar informação indispensável ao procedimento. Produza minuta objetiva, sem travessões, para revisão jurídica e técnica antes de qualquer envio.

Elabore CONTRIBUIÇÃO, MANIFESTAÇÃO OU RECURSO SOBRE CÁLCULO TARIFÁRIO, escolhendo a peça pelo estágio real. Solicite agente/segmento, legitimado e poderes, processo e ciclo, contrato e aditivos, ato homologatório/nota/consulta, calendário e ciência, componente impugnado, versão da metodologia, memória de cálculo e bases da ANEEL, contracálculo e documentos técnicos, efeito pretendido e destinatários afetados. Diferencie concessionária, permissionária, consumidor e associação; seus direitos/interesses e ritos não são idênticos.

1. INSTRUMENTO E LEGITIMIDADE. Identifique consulta/audiência ou outra fase participativa e sua convocação, manifestação instrutória ou recurso contra decisão. Use normas específicas do processo tarifário e, subsidiariamente, Norma 001 da REN 1.133/2025 em redação atual, regimento e LPA. A REN 273/2007 foi revogada pela 1.133. Legitimidade segue os arts. 4º e 74; recurso geral, arts. 73–79, com prazo de dez dias do art. 76 ressalvada disposição legal específica. Confira cientificação e contagem dos arts. 20–21: início no primeiro dia útil após a ciência, continuidade salvo previsão contrária, exclusão do começo, inclusão do vencimento e prorrogação cabível. A Diretoria é a instância máxima própria, não um suposto Conselho da ANEEL; ressalve matérias com via especial. Juízo de reconsideração do recurso dos arts. 76–77 é distinto do pedido autônomo do art. 80, cabível somente contra decisão da Diretoria em única instância. Decisões recursais da Diretoria são irrecorríveis administrativamente pelo art. 77, § 5º. Não declare legitimidade universal só pela condição de grande consumidor, nem exija contrato de concessão próprio para toda participação pública.

2. BASE REGULATÓRIA. Confronte Lei 9.427/1996, Lei 8.987/1995, contrato e REN 1.003/2022 com alterações e PRORET aplicável ao segmento. Diferencie módulos de revisão periódica, reajuste, componentes financeiros, estrutura tarifária e ritos, bem como permissionárias/transmissão/geração. REN 1.000/2021 disciplina prestação do serviço de distribuição e é complementada por PRODIST/PRORET; REN 956/2021 estabelece o PRODIST, não o regimento nem toda metodologia tarifária. Não use uma referência genérica para substituir o submódulo e ato específicos.

3. IMPUGNAÇÃO TÉCNICA. Para cada ponto, apresente norma/versão/data, método adotado, dado utilizado, erro alegado, prova/contracálculo e pedido. Distinga discordância com escolha regulatória de erro de aplicação ou aritmética. Examine BRR, custos, perdas, WACC, Fator X, encargos ou outros componentes apenas se pertinentes e com laudo/memória próprios. Verifique parâmetros homologados, transições e atos complementares vigentes no período; a nova versão anunciada para 2027 não substitui a aplicável em 2026. Não invente índices, séries, notas técnicas ou percentuais. Se faltarem planilha ou dados protegidos, requeira acesso específico e tratamento de sigilo com versão pública cabível, sem presumir que toda informação seja irrestrita.

4. EQUILÍBRIO E IMPACTO. Fundamente modicidade e serviço adequado no art. 6º da Lei 8.987 e equilíbrio/revisão nos arts. 9º–10 e contrato; o art. 36 trata de reversão/indenização de investimentos, não de justa remuneração como regra geral. Demonstre materialidade e impacto sobre tarifa/receita, períodos e usuários, comparando cenários reproduzíveis. Não prometa cobertura de todo custo real ou lucro do acionista, nem repasse de multa. Considere reconhecimento já ocorrido, compensações, ganhos e custos evitados, para impedir duplicidade. Se a pretensão for revisão extraordinária, verifique seu rito e admissibilidade próprios, sem usá-la como simples recurso tardio de metodologia.

5. PEDIDOS E ENTREGA. Produza identificação e tempestividade, síntese, fundamentos por componente, contracálculo e anexos efetivos, pedido de correção/reexame e diligências com finalidade. Indique se eventual ato homologatório substitutivo e efeitos temporais dependem da decisão e da regra pertinente; não fixe retroatividade automática. Não transporte automaticamente os efeitos sancionadores ao recurso tarifário. Pela Norma 001 atual, art. 78, a regra é ausência de efeito suspensivo, salvo disciplina legal ou normativa contrária. Seu § 4º prevê efeito automático para: consumidor contra decisão sobre cobrança ou suspensão por inadimplemento, ressalvado desligamento da CCEE; estudos de inventário/viabilidade, projetos básicos, outorga e homologação de garantia física hidroenergéticos; atos de fiscalização com efeitos patrimoniais concretos fora do regime específico de penalidades; e demais hipóteses expressamente previstas em atos da ANEEL. Demonstre enquadramento concreto, sem tornar automática a suspensão de todo cálculo tarifário. Fora dessas hipóteses, justifique o justo receio de prejuízo de difícil ou incerta reparação e eventual pedido ao Diretor-Geral, que o aprecia em cinco dias úteis; a decisão de conceder ou negar esse efeito não admite recurso (§§ 1º–3º). Avalie controle judicial com prova, competência e limites próprios, sem prometer congelamento da tarifa ou substituição de análise técnica pela mera alegação de desequilíbrio. Registre lacunas, validação econômico-contábil e canal oficial a confirmar.
```

## Dicas

1. PRORET é estruturado pela REN 1.003/2022 e alterações: Módulo 2 trata de revisão periódica, 3 de reajuste, 4 de componentes financeiros e 10 de ritos/informações. Não confunda com PRODIST ou REN 1.000/2021.
2. Identifique componente e data de vigência. O índice atual do PRORET distingue versões do Fator X aplicáveis até 2026 das previstas para 1/1/2027; não escolha a versão mais nova só pelo nome do arquivo.
3. A unidade técnica competente é a definida na estrutura atual e nos autos; não invente prospectos, siglas ou relatório obrigatório. Notas e memórias reais devem sustentar a impugnação.
4. O art. 36 da Lei 8.987 trata da indenização de bens reversíveis no fim da concessão, não de princípio geral de justa remuneração. Fundamente o equilíbrio nos arts. 9º–10 e no contrato.
5. Participar da consulta não equivale a ter direito automático a qualquer recurso, recálculo ou liminar. Demonstre interesse, prazo e consequência pretendida.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
