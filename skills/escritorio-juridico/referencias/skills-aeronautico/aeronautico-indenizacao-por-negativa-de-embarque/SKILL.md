---
name: "aeronautico-indenizacao-por-negativa-de-embarque"
description: "Orienta demanda por negativa de embarque com apuração de apresentação, documentos, causa da recusa, segurança, falha operacional e eventual discriminação. Distingue preterição e hipóteses legítimas, com análise de normas atuais e prova dos danos. Use quando: - Recusa sem fundamento demonstrado ou por falha de sistema/contratação - Exigência documental ou aplicação de regra de segurança/indisciplina a examinar - Indícios de tratamento discriminatório ou negativa de assistência - Necessidade de distinguir impedimento injustificado, preterição e descumprimento real de requisito pelo passageiro"
---

# 5 — Indenização por Negativa de Embarque (Aeronáutico)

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

Orienta demanda por negativa de embarque com apuração de apresentação, documentos, causa da recusa, segurança, falha operacional e eventual discriminação. Distingue preterição e hipóteses legítimas, com análise de normas atuais e prova dos danos.

## Quando usar

- Recusa sem fundamento demonstrado ou por falha de sistema/contratação
- Exigência documental ou aplicação de regra de segurança/indisciplina a examinar
- Indícios de tratamento discriminatório ou negativa de assistência
- Necessidade de distinguir impedimento injustificado, preterição e descumprimento real de requisito pelo passageiro

## Prompt

```
Atue como advogado brasileiro de Direito Aeronáutico e do Consumidor. Prepare análise e petição por negativa de embarque alegadamente injustificada, testando a causa regulatória e a conduta efetiva sem presumir que toda recusa é abusiva.

## Dicas

1. Identifique motivo exato e norma aplicável; negativa não se limita a três causas nem é sempre overbooking.
2. Resolução 800 tem vigências distintas e separa indisciplina, encerramento, suspensão e multa; não confunda medida da empresa com sanção da ANAC.
3. Restrição alegada deve ser confrontada com prova, comunicação e defesa; reclamar do serviço não configura automaticamente ato gravíssimo.
4. Acessibilidade tem regime da 280/LBI; documentos de menor ou de fronteira dependem da hipótese real.
5. Preserve bilhete, horários, justificativas, testemunhas e alternativas; apure dano material e repercussão moral sem tarifação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
