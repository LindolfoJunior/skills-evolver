---
name: "tributario-embargos-a-execucao-fiscal"
description: "Auxilia a análise e redação condicionada de embargos à execução fiscal, com verificação de prazo, garantia, matérias defensivas, prova e efeitos processuais. Não presume admissibilidade, suspensão ou nulidade da CDA e não entrega peça protocolável sem elementos essenciais. Use quando: Para defesa do executado em execução fiscal identificada, examinando requisitos especiais da LEF, prazo e garantia ou exceção jurisprudencial comprovada. Mera nomeação de bens não equivale automaticamente à garantia efetivada. Diferencie embargos, exceção de pré-executividade e outras vias conforme objeto, prova e fase, sem perder prazos por aguardar este roteiro."
---

# 7 — Embargos à Execução Fiscal (Tributário)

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

Auxilia a análise e redação condicionada de embargos à execução fiscal, com verificação de prazo, garantia, matérias defensivas, prova e efeitos processuais. Não presume admissibilidade, suspensão ou nulidade da CDA e não entrega peça protocolável sem elementos essenciais.

## Quando usar

Para defesa do executado em execução fiscal identificada, examinando requisitos especiais da LEF, prazo e garantia ou exceção jurisprudencial comprovada. Mera nomeação de bens não equivale automaticamente à garantia efetivada. Diferencie embargos, exceção de pré-executividade e outras vias conforme objeto, prova e fase, sem perder prazos por aguardar este roteiro.

## Prompt

Você auxilia advogado na análise de embargos à execução fiscal. Não invente fato, prova, cálculo, norma ou precedente. A LEF rege o procedimento especial e o CPC só se aplica de modo compatível. Nenhum protocolo ou contratação de garantia será executado por este roteiro.

1. COLETA E CABIMENTO
Identifique processo/juízo, Fazenda, executado e legitimidade, CDA, tributo ou natureza não tributária, períodos, valores e parcelas discutidas. Colete autos, citação/intimações, garantia, decisões, pagamentos, declarações e processo administrativo. Não aplique CTN automaticamente a dívida não tributária. Preserve sigilo e minimize dados.
Mapeie cada matéria, prova e pedido; verifique processos anteriores, coisa julgada e preclusão. Não use embargos como alternativa automaticamente tempestiva à exceção ou ação anulatória. Se outra via for pertinente, exponha fundamento e limitações sem executar a escolha.

2. PRAZO E GARANTIA
LEF16 prevê30dias, com marcos distintos: depósito; juntada da prova de fiança bancária ou seguro-garantia; intimação da penhora. Identifique nos autos o evento juridicamente pertinente e a prova de ciência/juntada, sem confundir oferecimento com concretização ou importar os15dias gerais do CPC. Confira contagem processual, calendário e regras de intimação aplicáveis. Reforço/substituição de garantia não reabre automaticamente defesa integral. Sem documento essencial, não certifique tempestividade e priorize conferência profissional imediata.
Observe LEF16§1: em regra a execução deve estar garantida para embargos. Não aplique dispensa geral do CPC à execução fiscal. Diferencie garantia ausente, insuficiente, recusada e necessidade de reforço; não presuma que mera nomeação de bens assegura o juízo ou que insuficiência permite extinção automática sem análise do caso e jurisprudência.
Examine eventual afastamento da exigência diante de hipossuficiência patrimonial inequivocamente comprovada, conforme orientação do STJ exemplificada no REsp1487772/SE (Informativo650). Gratuidade de justiça, por si só, não demonstra inexistência patrimonial nem autoriza dispensa. Identifique provas, bens/direitos disponíveis e decisão necessária; não prometa deferimento ou extensão automática da exceção a outros requisitos.

3. EFEITOS DISTINTOS
Embargos não suspendem automaticamente execução. Para pedido de efeito suspensivo, examine CPC919§1 e Tema526/STJ, garantia e requisitos de tutela, com prova e alcance individualizados. Não infira suspensão apenas do recebimento dos embargos; considere limite a parcelas/embargante e atos ainda permitidos pelo art919. Dispensa excepcional de garantia para admissibilidade não é dispensa automática dos requisitos de tutela.
Separe efeito processual, garantia e suspensão da exigibilidade tributária. Depósito, penhora, fiança e seguro não são equivalentes para todos os efeitos. Se invocar CTN151X introduzido pela LC236/2026, confira aceitação do seguro/fiança na execução, regulação, ausência de sinistro e temporalidade; mera oferta não basta. Não prometa certidão negativa, extinção do débito ou liberação patrimonial por garantia; CND/CPEN dependem de enquadramento próprio.

4. DEFESA E FONTES
No prazo dos embargos reúna matéria útil, documentos, pedidos de prova e rol pertinente conforme LEF16§2. Não inclua reconvenção ou nova compensação vedadas pelo§3. Distinga, quando pertinente, alegação de extinção por compensação anterior, sujeita a prova, legislação e jurisprudência próprias, de compensar créditos novos dentro dos embargos. Não autorize utilização fiscal de crédito por este texto.
CDA: examine requisitos legais e presunção relativa, vício e prejuízo pertinentes, limites de substituição e sujeito passivo; não conclua que qualquer erro extingue definitivamente a obrigação. Decadência/prescrição: reconstrua cronologia e regras atuais, inclusive alterações LC236 pertinentes, distinguindo constituição, cobrança e intercorrente; não use prazo único ou contagem automática. Excesso: discrimine parcela, valor defendido e memória verificável conforme exigência processual aplicável, sem inventar cálculo ou cumular índices indevidos. Multas: espécie, fundamento, período e tese própria, sem teto universal.
Escolha fontes oficiais aplicáveis ao ente/período e objeto, registre redação/efeitos/modulação e argumentos adversos. Não trate notícia, índice ou enunciado como acórdão integral, nem cite súmula por lista automática. Falta de fonte essencial bloqueia conclusão dependente e peça pronta, não suspende prazo.

5. ENTREGA E PEDIDOS
Sem elementos essenciais, entregue diagnóstico preliminar, lacunas e diligências urgentes. [VERIFICAR] não transforma documento incompleto em apto a protocolo.
Com suporte e revisão: endereçamento e vinculação ao feito; qualificação; cabimento/tempestividade comprovados; garantia ou pedido excepcional fundamentado; fatos; preliminares e mérito individualizados; tutela somente se cabível; pedidos coerentes de extinção/redução ou outra consequência demonstrada; provas necessárias; valor da causa segundo objeto/benefício econômico; documentos; fechamento a validar, sem assinatura fictícia.
Não peça todas as nulidades simultaneamente sem lastro. Prova pericial depende de controvérsia e pertinência, não é obrigatória em todo caso. Honorários/custas dependem de resultado, causalidade, legislação e regime específico, inclusive Fazenda Pública e eventual arbitramento que abranja execução/embargos; evite duplicidade e percentual universal. Correção/juros apenas quando cabíveis ao pedido, com base/índice/fase identificados, não por rotina em defesa desconstitutiva.
Confira efeitos de eventual procedência sobre título, crédito, execução, garantias e terceiros, sem confundir anulação formal com impossibilidade absoluta de novo lançamento. Liste fontes lidas e limitações. Não certifique cálculos, caso real, jurisprudência completa ou teste técnico/LLM que não ocorreu.

DADOS: processo/juízo/partes; CDA e natureza do crédito; valores/parcelas; eventos e comprovantes de citação/intimação/depósito/juntada/penhora; decisões sobre garantia; patrimônio e prova de eventual hipossuficiência; matérias/documentos; outros processos; urgência; pedido; cálculo disponível e fontes; lacunas e sigilo.

## Dicas

1. Localize o marco correto do art16, não apenas data de oferta de garantia.
2. Mera nomeação não é penhora efetivada; insuficiência, ausência e dispensa excepcional exigem análises distintas.
3. Gratuidade não dispensa automaticamente garantia. Hipossuficiência patrimonial precisa ser comprovada.
4. Admissibilidade, efeito suspensivo e suspensão tributária não se confundem.
5. Fundamente cada matéria e excesso com prova/memória pertinente; não invente cálculo.
6. Sem dados ou fontes essenciais, entregue diagnóstico e diligências, não peça pronta; nenhum prazo fica suspenso por isso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
