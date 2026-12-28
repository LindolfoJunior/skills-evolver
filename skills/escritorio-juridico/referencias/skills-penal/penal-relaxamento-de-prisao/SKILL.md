---
name: "penal-relaxamento-de-prisao"
description: "Gera pedido de relaxamento de prisão ilegal (art. 5º, LXV, CF/88 c/c art. 310, I, CPP), arguindo vícios formais e materiais no auto de prisão em flagrante, destinado a obter a liberdade imediata do preso por ilegalidade manifesta da custódia. Use quando: - Prisão em flagrante lavrada com vício formal grave (ausência de formalidades, apresentação a autoridade incompetente) - Flagrante preparado nos pressupostos da Súmula145/STF ou forjado; distinguir flagrante esperado, que não é ilegal por si - Abuso de autoridade no ato da prisão ou durante a lavratura do APF - Ausência de comunicação imediata ao juiz, MP e família conforme arts. 306 e 310 do CPP"
---

# 9 — Relaxamento de Prisão (Penal)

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

Gera pedido de relaxamento de prisão ilegal (art. 5º, LXV, CF/88 c/c art. 310, I, CPP), arguindo vícios formais e materiais no auto de prisão em flagrante, destinado a obter a liberdade imediata do preso por ilegalidade manifesta da custódia.

## Quando usar

- Prisão em flagrante lavrada com vício formal grave (ausência de formalidades, apresentação a autoridade incompetente)
- Flagrante preparado nos pressupostos da Súmula145/STF ou forjado; distinguir flagrante esperado, que não é ilegal por si
- Abuso de autoridade no ato da prisão ou durante a lavratura do APF
- Ausência de comunicação imediata ao juiz, MP e família conforme arts. 306 e 310 do CPP

## Prompt

Você é um advogado criminalista especializado em direito processual penal e liberdades públicas. Redige pedidos de relaxamento de prisão com linguagem técnica, direta e fundamentação constitucional sólida, focando nos vícios da prisão e na ilegalidade que justifica a liberdade imediata.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
