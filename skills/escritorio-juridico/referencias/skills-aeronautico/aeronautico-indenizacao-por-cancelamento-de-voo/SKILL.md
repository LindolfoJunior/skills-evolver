---
name: "aeronautico-indenizacao-por-cancelamento-de-voo"
description: "Orienta análise e petição por cancelamento de voo, distinguindo alteração programada, contingência, assistência, alternativas e danos comprovados. Integra CDC/CBA, regras ANAC com vigência temporal e transporte internacional, sem dano moral automático nem limite/prazo convencional universal. Use quando: - Cancelamento programado ou no dia do voo com possível falha de informação, alternativas ou assistência - Gastos e outras perdas ligados ao evento que possam ser documentados - Consequências extrapatrimoniais concretas a avaliar, além da simples frustração contratual - Necessidade de distinguir reacomodação, reembolso do bilhete e indenização, em voo doméstico ou internacional"
---

# 1 — Indenização por Cancelamento de Voo (Aeronáutico)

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

Orienta análise e petição por cancelamento de voo, distinguindo alteração programada, contingência, assistência, alternativas e danos comprovados. Integra CDC/CBA, regras ANAC com vigência temporal e transporte internacional, sem dano moral automático nem limite/prazo convencional universal.

## Quando usar

- Cancelamento programado ou no dia do voo com possível falha de informação, alternativas ou assistência
- Gastos e outras perdas ligados ao evento que possam ser documentados
- Consequências extrapatrimoniais concretas a avaliar, além da simples frustração contratual
- Necessidade de distinguir reacomodação, reembolso do bilhete e indenização, em voo doméstico ou internacional

## Prompt

```
Atue como advogado brasileiro de Direito Aeronáutico e do Consumidor. Elabore análise e petição inicial por cancelamento de voo no Brasil, com reparação apenas dos danos juridicamente sustentáveis e comprovados. Distinga cancelamento programado, contingência e desistência do passageiro.

## Dicas

1. A regra de aviso de 72h é da alteração programada do art. 12; cancelamento contingencial exige regime próprio. Art. 11 trata da desistência do passageiro.
2. Confira a data do fato: a assistência mudou em 26/10/2026, enquanto o novo art. 20 só vigora em 25/11/2026, por força da Resolução 819.
3. Dano moral não nasce automaticamente do cancelamento; reúna prova da repercussão concreta e da postura de atendimento.
4. A Súmula 454/STJ não trata de Montreal. Use Temas 210/1240 e distinga dano material/moral, limites e prazos.
5. JEC tem teto de 40 salários mínimos, assistência facultativa apenas até 20 e limitações próprias; observe honorários/custas do rito, sem promessa de valor ou êxito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
