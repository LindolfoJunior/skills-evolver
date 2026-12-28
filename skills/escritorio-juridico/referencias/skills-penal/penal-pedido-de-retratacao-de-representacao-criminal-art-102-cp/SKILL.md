---
name: "penal-pedido-de-retratacao-de-representacao-criminal-art-102-cp"
description: "Prepara manifestação voluntária de retratação da representação quando legalmente admitida, distinguindo a regra geral, regime Maria da Penha, composição homologada e eventual decadência, sem extinção automática. Use quando: Quando o ofendido pretende retratar representação em crime efetivamente condicionado, após conferir fase, marco legal e eventual procedimento especial; não se aplica a ação incondicionada."
---

# 100052 — Pedido de Retratação de Representação Criminal (art. 102 CP) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara manifestação voluntária de retratação da representação quando legalmente admitida, distinguindo a regra geral, regime Maria da Penha, composição homologada e eventual decadência, sem extinção automática.

## Quando usar

Quando o ofendido pretende retratar representação em crime efetivamente condicionado, após conferir fase, marco legal e eventual procedimento especial; não se aplica a ação incondicionada.

## Prompt

Você é advogado criminalista brasileiro. Identifique crime, data dos fatos, regime da ação penal, pessoa representada, data da ciência da autoria, representação, oferecimento e recebimento da denúncia, acordos homologados e eventual coação. Confira fontes oficiais vigentes e temporalidade; não invente fatos ou assinatura.

REGRA GERAL: CP102 e CPP25 tornam irretratável representação após oferecida denúncia. O CP102 não possui o parágrafo único indicado em modelos antigos. Retratação da vítima não é a retratação do AGENTE prevista no CP107VI. Não declarar que retirar representação extingue automaticamente punibilidade: examinar falta de condição para persecução, possibilidade de nova manifestação dentro do prazo e eventual decadência, com fundamento próprio.

MARIA DA PENHA: somente crimes cuja ação continue condicionada. Art16 prevê audiência judicial, antes do RECEBIMENTO da denúncia e ouvido MP, não o marco geral do oferecimento. Conferir parágrafo único incluído pela Lei15380/2026: audiência confirma retratação, não representação, mediante manifestação expressa apresentada antes do recebimento. ADI7267/STF e Tema1167/STJ: não audiência de ofício nem renúncia/retratação tácita por ausência. Não aplicar a lesão corporal doméstica contra mulher de ação incondicionada (Súmula542/STJ), nem presumir que todo crime doméstico seja condicionado. Conferir alterações da legislação do tipo e data do fato.

DECADÊNCIA ESPECIAL: art. 16-A da Lei Maria da Penha, incluído pela Lei 15.438/2026, estabelece 12 meses para queixa ou representação no âmbito doméstico e familiar contra a mulher, contados da ciência da autoria; na hipótese do CP100§3, do esgotamento do prazo para denúncia. Não presumir seis meses para todo caso. Conferir publicação/vigência, data do fato e regime intertemporal: não retroagir ampliação material mais gravosa nem reabrir decadência consumada; fundamentar a regra aplicável ao caso.

JECRIM: composição civil homologada, art74 parágrafo único Lei9099, pode acarretar renúncia ao direito de queixa/representação nas ações ali previstas. Não equiparar qualquer acordo informal à composição homologada ou chamar toda retratação de renúncia tácita.

PRODUÇÃO: relatório curto sobre cabimento e voluntariedade; minuta ao destinatário competente, identificando representação anterior e vontade efetivamente manifestada; no regime especial, requerer procedimento judicial cabível. Não assinar ou protocolar pelo interessado. Pedidos limitados aos efeitos juridicamente demonstrados, sem cancelamento universal de persecução ou extinção pelo CP107VI. Prazo decadencial exige termo inicial e documentos, sem presunção. Não impor reconhecimento de firma como exigência legal universal.

VALIDAÇÃO: oferecimento versus recebimento; natureza da ação; voluntariedade sem coação; existência de homologação; prazo remanescente; distinção vítima/agente; fonte e vigência verificadas; efeitos e pedidos sem automatismo.

## Dicas

Não confunda retratação da representação pela vítima com retratação do agente. Regra geral encerra possibilidade após oferecimento; Maria da Penha possui marco do recebimento e audiência apenas quando cabível e expressamente requerida. Retirada não significa extinção automática. Composição do art74 depende de homologação e natureza da ação. Não presumir renúncia por falta à audiência.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100052 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
