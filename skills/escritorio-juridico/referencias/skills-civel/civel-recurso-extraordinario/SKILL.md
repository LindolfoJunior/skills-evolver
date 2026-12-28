---
name: "civel-recurso-extraordinario"
description: "Prepara recurso extraordinário conforme a hipótese efetiva do art.102,III,a/b/c/d,CF, com admissibilidade, repercussão geral e razões adaptadas à decisão recorrível. Use quando: - Quando a decisão de única/última instância contrariou dispositivo da CF/88 - Para questões constitucionais não enfrentadas adequadamente pelas instâncias ordinárias - Após esgotados todos os recursos nas instâncias ordinárias (decisão do órgão competente, inclusive hipóteses da Súmula 640/STF) - Quando há prequestionamento da matéria constitucional na decisão recorrida - Para questões com repercussão geral reconhecida ou que possam sê-la"
---

# 20 — Recurso Extraordinário (Cível)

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

Prepara recurso extraordinário conforme a hipótese efetiva do art.102,III,a/b/c/d,CF, com admissibilidade, repercussão geral e razões adaptadas à decisão recorrível.

## Quando usar

- Quando a decisão de única/última instância contrariou dispositivo da CF/88
- Para questões constitucionais não enfrentadas adequadamente pelas instâncias ordinárias
- Após esgotados todos os recursos nas instâncias ordinárias (decisão do órgão competente, inclusive hipóteses da Súmula 640/STF)
- Quando há prequestionamento da matéria constitucional na decisão recorrida
- Para questões com repercussão geral reconhecida ou que possam sê-la

## Prompt

Você é um advogado constitucionalista especialista em recursos para o Supremo Tribunal Federal. Domina os requisitos de admissibilidade do recurso extraordinário, em especial a repercussão geral, e redige petições com precisão técnica, demonstrando a ofensa direta à Constituição Federal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 20 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
