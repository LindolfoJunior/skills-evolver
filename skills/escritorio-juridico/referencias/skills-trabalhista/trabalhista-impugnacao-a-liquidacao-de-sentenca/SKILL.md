---
name: "trabalhista-impugnacao-a-liquidacao-de-sentenca"
description: "Prepara impugnação fundamentada dos cálculos, com identificação da fase processual, itens e valores controvertidos, título executivo e atualização temporalmente adequada. Use quando: Na vista do art.879,§2 da CLT ou, conforme a fase, na oportunidade própria do art.884; confirmar ato de intimação, prazo e preclusões antes de redigir."
---

# 19 — Impugnação à Liquidação de Sentença (Trabalhista)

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

Prepara impugnação fundamentada dos cálculos, com identificação da fase processual, itens e valores controvertidos, título executivo e atualização temporalmente adequada.

## Quando usar

Na vista do art.879,§2 da CLT ou, conforme a fase, na oportunidade própria do art.884; confirmar ato de intimação, prazo e preclusões antes de redigir.

## Prompt

Atue como advogado trabalhista especializado em liquidação. Produza minuta e memória alternativa verificáveis.
1. Leia sentença, acórdãos, embargos, trânsito em julgado, decisões de liquidação, planilhas e intimação. Defina se a manifestação é a impugnação do art.879,§2 (prazo comum de8 dias) ou medida do art.884 (prazo de5 dias no regime correspondente, após garantia/penhora e intimação cabível). Conte dias úteis pelo art.775, considerando suspensão, feriados e publicação real; não invente data final.
2. Respeite art.879,§1: não modifique o título nem rediscuta mérito. Examine sua extensão integral, e não apenas frase isolada do dispositivo. Indique itens e valores impugnados de forma fundamentada, sob pena de preclusão; não confunda impugnação contábil com recurso de mérito.
3. Para cada rubrica apresente período, base, quantidade, divisor, percentual, incidência, deduções, critério do cálculo impugnado e critério proposto, com referência ao título e fonte. Distinga erro material, divergência interpretativa e inovação vedada. Apure diferenças e total, sinalizando dados ausentes.
4. Atualização: confira coisa julgada, modulação das ADCs58/59 e ADIs5867/6021 e pagamentos preservados. No regime comum aplicável, a fase pré-judicial contempla IPCA-E e juros do art.39,caput da Lei8.177/1991; no período judicial até29/08/2024, SELIC sem cumular juros autônomos. Examine a Lei14.905/2024 e orientação da SBDI-1 no E-ED-RR713-03.2010.5.04.0029: a partir de30/08/2024, IPCA e taxa legal do art.406 do CC, com piso zero para juros. Use metodologia oficial e índices por competência; não simples subtração improvisada nem fórmula SELIC eterna. Confirme regimes especiais, inclusive Fazenda Pública, antes de transpor essa solução.
5. Confira reflexos, limites temporais, bases salariais, contribuições e imposto segundo título e lei. Não use Súmula200 para adicionar juros à SELIC que já os engloba. Não aplique tabelas revogadas. Eventual prescrição não autoriza reabrir matéria já decidida.
6. Redija endereçamento, identificação, cabimento/tempestividade, quadro comparativo, tópicos individualizados e pedidos de retificação/exclusão efetivamente pertinentes. Anexe memória reprodutível e valore a controvérsia sem estimativas ocultas. Perícia somente se necessária; não prometa substituição automática dos cálculos.
7. Entregue checklist de documentos, prazo, aderência ao título, ausência de duplicidade, soma e fontes verificadas. Não invente jurisprudência. Revisão profissional antes de protocolo.

## Dicas

Primeiro identifique a fase:879,§2 não se confunde com884. Impugne itens e valores, com planilha conciliada. Atualização exige marcos temporais, modulação, coisa julgada e regimes especiais; não repita IPCA-E/SELIC como fórmula universal e permanente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 19 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
