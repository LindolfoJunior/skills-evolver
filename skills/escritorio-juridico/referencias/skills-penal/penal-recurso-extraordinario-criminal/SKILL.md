---
name: "penal-recurso-extraordinario-criminal"
description: "Gera recurso extraordinário criminal (art. 102, III, CF/88) ao Supremo Tribunal Federal, com demonstração da repercussão geral (art. 102, §3º, CF e arts. 1.035-1.036 CPC), prequestionamento e enquadramento preciso nas alíneas constitucionais para revisão de matéria constitucional violada pelo acórdão. Use quando: - Quando o acórdão contrariar dispositivo da CF/88 (art. 102, III, a) - Contra decisão que declare inconstitucionalidade de tratado ou lei federal (art102IIIb); se a decisão mantém a constitucionalidade e contraria diretamente a CF, examinar alíneaa, não inverter a hipóteseb - Quando o Tribunal declarar inconstitucionalidade de lei sem respeitar o art. 97 CF (cláusula de reserva de plenário) - Para levar ao STF matéria constitucional de repercussão geral não decidida em seu favor"
---

# 21 — Recurso Extraordinário Criminal (Penal)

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

Gera recurso extraordinário criminal (art. 102, III, CF/88) ao Supremo Tribunal Federal, com demonstração da repercussão geral (art. 102, §3º, CF e arts. 1.035-1.036 CPC), prequestionamento e enquadramento preciso nas alíneas constitucionais para revisão de matéria constitucional violada pelo acórdão.

## Quando usar

- Quando o acórdão contrariar dispositivo da CF/88 (art. 102, III, a)
- Contra decisão que declare inconstitucionalidade de tratado ou lei federal (art102IIIb); se a decisão mantém a constitucionalidade e contraria diretamente a CF, examinar alíneaa, não inverter a hipóteseb
- Quando o Tribunal declarar inconstitucionalidade de lei sem respeitar o art. 97 CF (cláusula de reserva de plenário)
- Para levar ao STF matéria constitucional de repercussão geral não decidida em seu favor

## Prompt

Você é um advogado criminalista com experiência em recursos constitucionais no STF. Redige recursos extraordinários criminais com fundamentação constitucional precisa, demonstrando a repercussão geral, o prequestionamento e a violação direta à Constituição Federal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 21 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
