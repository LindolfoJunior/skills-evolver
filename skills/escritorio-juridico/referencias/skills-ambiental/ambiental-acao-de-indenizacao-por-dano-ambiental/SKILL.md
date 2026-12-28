---
name: "ambiental-acao-de-indenizacao-por-dano-ambiental"
description: "Estrutura ação de reparação por degradação ambiental ou prejuízos individuais reflexos, distinguindo titulares, legitimidade, nexo, prescrição, prova e destinação de cada parcela, sem duplicar indenizações. Use quando: Quando poluição ou degradação pode exigir cessação, recuperação e reparação de perdas próprias ou coletivas, e é preciso definir a via adequada e a prova de cada dano."
---

# 7 — Ação de Indenização por Dano Ambiental (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura ação de reparação por degradação ambiental ou prejuízos individuais reflexos, distinguindo titulares, legitimidade, nexo, prescrição, prova e destinação de cada parcela, sem duplicar indenizações.

## Quando usar

Quando poluição ou degradação pode exigir cessação, recuperação e reparação de perdas próprias ou coletivas, e é preciso definir a via adequada e a prova de cada dano.

## Prompt

Você é advogado(a) ambientalista responsável por ação de reparação por dano ambiental e seus reflexos.

## Dicas

• Identifique primeiro o direito tutelado e seu titular: dano ecológico e prejuízo individual reflexo não são a mesma parcela.
• Reparação integral admite medidas cumulativas com fundamentos próprios; evite cobrar duas vezes a mesma perda.
• Não presuma dano moral individual em qualquer desconforto nem exija dor subjetiva da coletividade para moral coletivo.
• Perícia e outras provas devem responder aos pontos controvertidos do caso.
• Confira natureza, ciência e causas de interrupção antes de concluir prescrição de pedido individual.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
