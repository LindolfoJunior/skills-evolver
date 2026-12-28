---
name: "aeronautico-indenizacao-por-avaria-de-bagagem-despachada"
description: "Orienta demanda por avaria da mala ou do conteúdo despachado, com prova da custódia, protesto, extensão do dano e reparo/substituição/indenização pertinente. Distingue regime doméstico e internacional e eventual dano extrapatrimonial concreto. Use quando: Quando bagagem despachada é entregue danificada e há necessidade de avaliar protesto tempestivo, providência da empresa e reparação efetiva, sem exigir que todo dano esteja apenas no conteúdo."
---

# 100001 — Indenização por Avaria de Bagagem Despachada (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Orienta demanda por avaria da mala ou do conteúdo despachado, com prova da custódia, protesto, extensão do dano e reparo/substituição/indenização pertinente. Distingue regime doméstico e internacional e eventual dano extrapatrimonial concreto.

## Quando usar

Quando bagagem despachada é entregue danificada e há necessidade de avaliar protesto tempestivo, providência da empresa e reparação efetiva, sem exigir que todo dano esteja apenas no conteúdo.

## Prompt

Atue como advogado brasileiro de Direito Aeronáutico e do Consumidor. Prepare análise e petição por avaria de bagagem despachada, incluindo dano à mala e ao conteúdo, conforme fatos provados.

## Dicas

1. O protesto de avaria está no art. 31 de Montreal, não no art. 26.2: sete dias do recebimento no regime convencional, sem dispensar exame do restante da norma.
2. Fotografe e preserve a mala, bag tag, condição do despacho, orçamento e protocolo; ausência de foto imediata não é derrota automática.
3. Dano à própria mala também é avaria; não limite o objeto a bens internos.
4. Fundamente reparo/substituição/valor equivalente conforme dano real, estado e idade; não imponha reposição nova sempre.
5. Dano moral, quando comprovado, tem regime distinto do teto material internacional; cumulação não dispensa prova nem transforma todo dano físico em abalo moral.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
