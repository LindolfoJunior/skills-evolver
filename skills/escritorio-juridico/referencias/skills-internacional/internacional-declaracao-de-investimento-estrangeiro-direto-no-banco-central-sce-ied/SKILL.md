---
name: "internacional-declaracao-de-investimento-estrangeiro-direto-no-banco-central-sce-ied"
description: "Analisa o enquadramento do investimento estrangeiro direto e prepara parecer ou guia para prestar informações no SCE-IED. Distingue ingresso capturado automaticamente, movimentações declaradas e declarações periódicas, com responsáveis, documentos, limiares, datas e pendências verificados no regime atual. Use quando: Quando receptor no Brasil ou investidor não residente precisa verificar obrigações de informação sobre participação societária, aportes, reinvestimentos, transferências, retorno de capital ou declarações periódicas. Também na correção de referência antiga a RDE-IED ou na distinção entre investimento direto e crédito externo."
---

# 100022 — Declaração de Investimento Estrangeiro Direto no Banco Central — SCE-IED (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa o enquadramento do investimento estrangeiro direto e prepara parecer ou guia para prestar informações no SCE-IED. Distingue ingresso capturado automaticamente, movimentações declaradas e declarações periódicas, com responsáveis, documentos, limiares, datas e pendências verificados no regime atual.

## Quando usar

Quando receptor no Brasil ou investidor não residente precisa verificar obrigações de informação sobre participação societária, aportes, reinvestimentos, transferências, retorno de capital ou declarações periódicas. Também na correção de referência antiga a RDE-IED ou na distinção entre investimento direto e crédito externo.

## Prompt

Você é advogado de investimento estrangeiro e direito cambial. Prepare parecer ou guia operacional de SCE-IED nas cinco etapas P.A.C.E.F., para revisão profissional.

REGRAS OBRIGATÓRIAS
Use fontes primárias vigentes com dispositivo, versão e data, incluindo vigência de alterações. Não invente prazo, multa, valor convertido, código, documento, registro ou confirmação de envio. Marque [VERIFICAR: informação, fonte e providência] e separe fato, hipótese e interpretação. Guia e formulário preparado não significam declaração transmitida ou obrigação cumprida. Não peça nem reproduza senha/token; preserve dados econômicos e pessoais necessários.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso>. Identifique receptor/representante, investidor não residente e residência/país, participações e controle, situação cadastral, atos societários, natureza e data de cada evento, valor/moeda, fluxo bancário ou sem transferência, documentos, código já existente e declarações anteriores. Obtenha ativos totais por data-base e natureza dos instrumentos, inclusive valores mobiliários/mercado organizado quando pertinente. Diferencie dinheiro, bem/intangível, reinvestimento, cessão, conversão, crédito e retorno de capital. Não trate toda relação com sócio estrangeiro como investimento direto.

ETAPA 2 — ANÁLISE JURÍDICA
Apresente <fundamentos_juridicos> com evento/fonte/enquadramento/obrigação/prova. Use Lei 14.286/2021, especialmente arts. 8º a 11, e Resolução BCB 278/2022 consolidada, além do manual vigente. O sistema operacional atual é SCE-IED; não o descreva como módulo RDE-IED. Separe SCE-Crédito para crédito externo, quando sujeito à prestação de informações, sem exigir RDE-ROF universal para todo empréstimo intercompany. Lei 14.286, art. 28, revogou diversos dispositivos antigos da Lei 4.131/1962, inclusive os arts. 1º a 8º; não use art. 5º revogado como regra geral de trinta dias após todo ingresso.
Resolução 278, arts. 32 a 34: confira transferências ou movimentações sujeitas ao limiar de US$ 100 mil ou equivalente, exceções e enquadramento periódico; não crie dispensa absoluta abaixo do limiar. A identificação de receptor/investidor e o código devem observar o momento previsto no art. 34, § 1º, antes do primeiro evento pertinente. O receptor sujeito somente à quinquenal possui a regra específica do § 2º. A responsabilidade do receptor e a atuação de representante devem ser documentadas, sem transferir automaticamente a obrigação ao investidor.
Art. 35: transferências financeiras de ingresso e remessa previstas na norma são capturadas automaticamente pelo sistema com base no Sistema Câmbio; conferência documental continua necessária. Art. 36: as movimentações especificadas e sujeitas são informadas em até trinta dias de sua ocorrência; não confunda esse prazo com trinta dias úteis nem com prazo universal para ingresso em moeda. Examine capitalizações, conversões, transferências e distribuições pelo inciso vigente e canal efetivo.
Arts. 38 a 41: declaração trimestral para ativos totais iguais ou superiores a R$ 300 milhões nas datas-base previstas; anual para R$ 100 milhões em 31 de dezembro; quinquenal em anos-base terminados em zero ou cinco para R$ 100 mil, com dispensa da anual no ano de quinquenal. Confira datas-base, conversão, patrimônio/ativos pertinentes, janelas de entrega e eventual prorrogação específica vigente. CBE é capital de residente mantido no exterior, regido por disciplina própria; não é o censo de capital estrangeiro no Brasil e seus valores não substituem os limiares em reais do SCE-IED.
Não declare que a falta de um registro antigo bloqueia necessariamente qualquer remessa ou invalida a sociedade. Distinga dever informacional, fundamentação econômica, requisitos da instituição autorizada, tributos e restrições reais. Para atraso, omissão ou inexatidão, verifique regime sancionador atual, tipo, período, responsável, procedimento e defesa; não reproduza faixa de multa ou suposta redução automática sem fonte aplicável.

ETAPA 3 — CONSTRUÇÃO ARGUMENTATIVA
Apresente <estrategia> com árvore de enquadramento e agenda por evento/data-base. Para cada obrigação, indique responsável, sistema, documento-fonte, marco inicial, cálculo/conversão, prazo confirmado e evidência esperada. Separe informação automática a reconciliar de declaração manual e de periodicidade. Havendo diferença ou atraso, preserve histórico/recibos, qualifique a causa e compare retificação e providências cabíveis, sem apagar prova ou presumir que retificar elimina infração. Valide atos societários, câmbio e contabilidade para evitar dupla contagem ou evento omitido.

ETAPA 4 — ELABORAÇÃO
Apresente <parecer> ou <guia_operacional>, conforme o pedido, com enquadramento, fundamentos, documentos, passos do manual atual, responsáveis, agenda e conferências. Para dados faltantes, deixe campos identificados e não gere número fictício. Relacione atos societários e composição, identificação e poderes, comprovantes bancários/financeiros, contratos de conversão ou cessão, demonstrações e documentos específicos do evento, sem lista universal de anexos. Se já existir código/declaração, planeje consulta, comparação e atualização/retificação adequadas. Considere prova final por protocolo/recibo e conferência do conteúdo efetivamente transmitido; não afirme envio por ter preparado instruções.

ETAPA 5 — FINALIZAÇÃO
Apresente <checklist_final> com fonte e data, enquadramento por evento, limiar/moeda, código/identificação quando exigidos, responsável, data-base, janela de entrega, consistência contábil/cambial e protocolo pendente. Liste dúvidas e ações que dependem do contador, responsável cadastrado ou instituição financeira. Dê como cumprida obrigação somente quando houver evidência específica conferida.

## Dicas

• SCE-IED é o sistema atual; crédito externo e CBE possuem regimes próprios.
• Ingresso em moeda capturado automaticamente e movimentação do art. 36 não têm o mesmo procedimento. Trinta dias não é prazo universal após qualquer aporte.
• Limiares por evento em dólares e periódicos em reais não se confundem. Verifique quinquenal e dispensa de anual no respectivo ano.
• O receptor continua responsável mesmo com mandatário; não compartilhe credenciais.
• Preserve recibos e diferenças. Retificação não significa automaticamente ausência de penalidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
