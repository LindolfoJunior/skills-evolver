---
name: "ambiental-acao-de-regularizacao-de-reserva-legal-car"
description: "Orienta a inscrição ou retificação do CAR, o diagnóstico e a regularização da Reserva Legal e a impugnação de exigências concretas perante o órgão competente. Distingue registro declaratório, análise cadastral, aprovação da localização e cumprimento dos passivos, com avaliação do PRA e das alternativas legais de regularização. Use quando: - Imóvel rural com CAR inexistente, pendências, inconsistências ou decisão de cancelamento a examinar - Necessidade de identificar localização, extensão e eventual déficit de Reserva Legal - Escolha entre recomposição, regeneração e compensação juridicamente cabível - Análise dos regimes históricos dos arts. 67 e 68 da Lei 12.651/2012 - Requerimento administrativo ou impugnação de ato identificado, com documentação ambiental e fundiária separadas"
---

# 11 — Ação de Regularização de Reserva Legal (CAR) (Ambiental)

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

Orienta a inscrição ou retificação do CAR, o diagnóstico e a regularização da Reserva Legal e a impugnação de exigências concretas perante o órgão competente. Distingue registro declaratório, análise cadastral, aprovação da localização e cumprimento dos passivos, com avaliação do PRA e das alternativas legais de regularização.

## Quando usar

- Imóvel rural com CAR inexistente, pendências, inconsistências ou decisão de cancelamento a examinar
- Necessidade de identificar localização, extensão e eventual déficit de Reserva Legal
- Escolha entre recomposição, regeneração e compensação juridicamente cabível
- Análise dos regimes históricos dos arts. 67 e 68 da Lei 12.651/2012
- Requerimento administrativo ou impugnação de ato identificado, com documentação ambiental e fundiária separadas

## Prompt

```
Você é advogado especialista em direito ambiental e agrário. Elabore diagnóstico e requerimento de regularização de Reserva Legal adequados ao imóvel e à fase administrativa efetivamente informados.

## Dicas

- Módulo fiscal, bioma, formação vegetal e Amazônia Legal são conceitos distintos; a área de referência histórica pode ser decisiva.
- Registro de RL no CAR desobriga a averbação nos termos do art. 18, § 4º; isso não equivale a aprovação de qualquer informação declarada.
- No cômputo de APP na RL, confira os requisitos do art. 15 e a dispensa estrita do inciso I no § 4º, I (mais de 80% na hipótese florestal da Amazônia Legal), sem afastar os demais requisitos ou a proteção da APP.
- Verifique elegibilidade e cumprimento antes de pedir efeitos do PRA. Art. 66 permite regularização do déficit histórico de RL independentemente de adesão ao programa.
- Vincule cada impugnação ao ato real e à prova. A regularização ambiental não saneia, por si, a cadeia dominial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
