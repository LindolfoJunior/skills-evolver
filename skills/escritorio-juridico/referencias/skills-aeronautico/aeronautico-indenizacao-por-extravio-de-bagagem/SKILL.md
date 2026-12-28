---
name: "aeronautico-indenizacao-por-extravio-de-bagagem"
description: "Orienta demanda por extravio/violação de bagagem com prova de custódia, conteúdo, valor e repercussões. Distingue perda definitiva, atraso e avaria, regras ANAC, protesto e limites/prazos internacionais, sem dano moral ou indenização integral presumidos. Use quando: - Bagagem despachada não entregue, ainda em busca ou com perda reconhecida - Entrega tardia, avaria ou ausência de itens que exijam delimitar o tipo de falha - Oferta de composição a avaliar à luz do prejuízo provado e do regime aplicável - Necessidade de distinguir restituição, despesas emergenciais, valor dos bens e dano moral"
---

# 3 — Indenização por Extravio de Bagagem (Aeronáutico)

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

Orienta demanda por extravio/violação de bagagem com prova de custódia, conteúdo, valor e repercussões. Distingue perda definitiva, atraso e avaria, regras ANAC, protesto e limites/prazos internacionais, sem dano moral ou indenização integral presumidos.

## Quando usar

- Bagagem despachada não entregue, ainda em busca ou com perda reconhecida
- Entrega tardia, avaria ou ausência de itens que exijam delimitar o tipo de falha
- Oferta de composição a avaliar à luz do prejuízo provado e do regime aplicável
- Necessidade de distinguir restituição, despesas emergenciais, valor dos bens e dano moral

## Prompt

```
Atue como advogado brasileiro de Direito Aeronáutico e do Consumidor. Prepare análise e petição por extravio de bagagem, fazendo triagem de perda definitiva, restituição tardia, avaria e violação com itens faltantes.

## Dicas

1. Registre a irregularidade de imediato e preserve protocolo, bag tag e comunicações; formulário não substitui prova de conteúdo/data do protesto.
2. Faça inventário plausível com estado/antiguidade e provas disponíveis; declaração sem nota não vincula automaticamente o juízo.
3. As compras de necessidade exigem nexo/razoabilidade e abatimentos; diferencie despesas fora do domicílio do valor da bagagem perdida.
4. Montreal prevê limite material por passageiro com revisão temporal, declaração especial e exceção probatória próprias. A Súmula 454/STJ é impertinente e não autoriza afastá-lo.
5. JEC não é sempre o melhor foro: capacidade, prova, complexidade, valor e representação precisam ser verificados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
