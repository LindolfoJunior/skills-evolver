---
name: "aeronautico-indenizacao-por-overbooking"
description: "Orienta demanda por overbooking/preterição, distinguindo apresentação regular, voluntariado negociado, compensação regulamentar, assistência e danos civis. Examina prova, causa e valores sem indenização moral tarifada nem equiparação automática de voluntário a preterido. Use quando: - Passageiro regularmente apresentado não transportado por excesso de passageiros/assentos - Dúvida sobre voluntariado e cumprimento da compensação negociada - Compensação regulamentar, alternativas ou assistência não prestadas em preterição configurada - Prejuízos e repercussões ligados ao impedimento a demonstrar"
---

# 4 — Indenização por Overbooking (Aeronáutico)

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

Orienta demanda por overbooking/preterição, distinguindo apresentação regular, voluntariado negociado, compensação regulamentar, assistência e danos civis. Examina prova, causa e valores sem indenização moral tarifada nem equiparação automática de voluntário a preterido.

## Quando usar

- Passageiro regularmente apresentado não transportado por excesso de passageiros/assentos
- Dúvida sobre voluntariado e cumprimento da compensação negociada
- Compensação regulamentar, alternativas ou assistência não prestadas em preterição configurada
- Prejuízos e repercussões ligados ao impedimento a demonstrar

## Prompt

```
Atue como advogado brasileiro de Direito Aeronáutico e do Consumidor. Prepare análise e petição por excesso de passageiros e eventual preterição involuntária, distinguindo voluntariado e falha efetiva da transportadora.

## Dicas

1. Voluntário reacomodado com compensação aceita não é preterido pela definição do art. 23§ 1º; cobrança do acordo tem base própria.
2. Compensação regulamentar é do art. 24: 250 DES doméstico/500 DES internacional, não tarifa de dano moral.
3. Guarde prova de apresentação regular, motivo, alternativas, consentimento e valores pagos; reserva sozinha não resolve toda controvérsia.
4. Diferencie norma material, assistência e prova do dano; não prometa faixa de indenização.
5. Confronte precedentes específicos de overbooking com fatos/data, sem transplantar automaticamente os de mero atraso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
