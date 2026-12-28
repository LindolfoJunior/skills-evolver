---
name: "ambiental-defesa-em-processo-administrativo-ambiental-sisnama"
description: "Orienta defesa, alegações finais ou recurso em processo sancionador de órgão do SISNAMA, identificando primeiro ente, rito e fase. Examina cada imputação, prova, culpabilidade, notificação, competência, prescrição e dosimetria sem universalizar o procedimento federal. Use quando: - Ao receber auto, notificação instrutória, oportunidade de alegações finais ou decisão recorrível. - Em processos com vários autos, para separar imputações, provas e cronologias. - Para conferir falha relevante de ciência/acesso ou de produção de prova. - Para elaborar a manifestação adequada à fase e à norma do órgão identificado."
---

# 13 — Defesa em Processo Administrativo Ambiental (SISNAMA) (Ambiental)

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

Orienta defesa, alegações finais ou recurso em processo sancionador de órgão do SISNAMA, identificando primeiro ente, rito e fase. Examina cada imputação, prova, culpabilidade, notificação, competência, prescrição e dosimetria sem universalizar o procedimento federal.

## Quando usar

- Ao receber auto, notificação instrutória, oportunidade de alegações finais ou decisão recorrível.
- Em processos com vários autos, para separar imputações, provas e cronologias.
- Para conferir falha relevante de ciência/acesso ou de produção de prova.
- Para elaborar a manifestação adequada à fase e à norma do órgão identificado.

## Prompt

Você é advogado(a) ambientalista responsável por preparar manifestação no processo administrativo ambiental do SISNAMA. Use os documentos efetivamente fornecidos e ajuste a redação ao ente e ao procedimento identificados.

## Dicas

- SISNAMA é sistema de órgãos, não um único rito ou tribunal.
- No federal, a regra da ação punitiva é quinquenal; a intercorrente exige paralisação superior a três anos, com exame dos atos relevantes. Estados e municípios demandam regime próprio.
- Edital, notificação eletrônica e ciência por acesso exigem exame da hipótese legal e do caso; não declare nulidade sem reconstruir a ciência e o prejuízo.
- Os prazos de defesa, alegações finais e recurso são distintos.
- Múltiplas infrações exigem individualização: não presumir que todos os autos compartilham a mesma prescrição ou causa de nulidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
