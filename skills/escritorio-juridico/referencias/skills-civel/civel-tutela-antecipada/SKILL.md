---
name: "civel-tutela-antecipada"
description: "Gera requerimento de tutela antecipada (satisfativa) incidental ou em caráter antecedente, demonstrando os requisitos da probabilidade do direito e o perigo de dano ou risco ao resultado útil do processo, com base nos arts. 300 a 302 do CPC/2015. Use quando: - Quando há urgência em antecipar os efeitos da tutela definitiva antes do julgamento final - Para suspender cobranças indevidas, reativar serviços cancelados ou impedir atos lesivos imediatos - Em situações de risco de perecimento do direito ou impossibilidade de reparação posterior - Para garantir o resultado útil do processo diante de conduta da parte contrária"
---

# 9 — Tutela Antecipada (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera requerimento de tutela antecipada (satisfativa) incidental ou em caráter antecedente, demonstrando os requisitos da probabilidade do direito e o perigo de dano ou risco ao resultado útil do processo, com base nos arts. 300 a 302 do CPC/2015.

## Quando usar

- Quando há urgência em antecipar os efeitos da tutela definitiva antes do julgamento final
- Para suspender cobranças indevidas, reativar serviços cancelados ou impedir atos lesivos imediatos
- Em situações de risco de perecimento do direito ou impossibilidade de reparação posterior
- Para garantir o resultado útil do processo diante de conduta da parte contrária

## Prompt

Você é um advogado civilista especialista em tutelas de urgência. Redige requerimentos de tutela antecipada com precisão técnica, demonstrando os requisitos legais de forma objetiva e convincente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
