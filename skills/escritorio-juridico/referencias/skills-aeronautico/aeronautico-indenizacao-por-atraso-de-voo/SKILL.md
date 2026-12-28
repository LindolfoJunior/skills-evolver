---
name: "aeronautico-indenizacao-por-atraso-de-voo"
description: "Orienta análise e petição por atraso de voo com cronologia de partida/chegada, prova dos danos e dos deveres de informação, assistência e alternativas. Diferencia CDC/CBA e Montreal, vigências ANAC 2026 e eventual alcance do Tema 1417/STF. Use quando: - Atraso que demande verificar informação, assistência ou alternativas de transporte - Perdas patrimoniais documentáveis ou impacto pessoal relevante causado pelo atraso - Necessidade de avaliar conexão perdida e atraso total até o destino - Análise de fatos domésticos ou internacionais sem supor dano moral por patamar fixo de 3h/4h"
---

# 2 — Indenização por Atraso de Voo (Aeronáutico)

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

Orienta análise e petição por atraso de voo com cronologia de partida/chegada, prova dos danos e dos deveres de informação, assistência e alternativas. Diferencia CDC/CBA e Montreal, vigências ANAC 2026 e eventual alcance do Tema 1417/STF.

## Quando usar

- Atraso que demande verificar informação, assistência ou alternativas de transporte
- Perdas patrimoniais documentáveis ou impacto pessoal relevante causado pelo atraso
- Necessidade de avaliar conexão perdida e atraso total até o destino
- Análise de fatos domésticos ou internacionais sem supor dano moral por patamar fixo de 3h/4h

## Prompt

```
Atue como advogado brasileiro de Direito Aeronáutico e do Consumidor. Elabore análise e petição inicial por atraso de voo, medindo partida e chegada final, assistência, alternativas e consequências efetivas. Não transforme um número de horas em indenização automática.

## Dicas

1. O marco de 4h do art. 21 se refere ao atraso em relação ao horário contratado; não cria tarifa moral. Documente também chegada final e consequências.
2. Desde 26/10/2026 a regra de comunicação após 1h do art. 27, I, foi revogada; alimentação >2h e hospedagem >4h com pernoite/exceções precisam ser analisadas na redação aplicável.
3. Informação do art. 20 tem transição própria para 25/11/2026. Não misture o texto futuro com evento anterior.
4. Restrição meteorológica real exige prova de causa, período e requisitos; consulte documentos pertinentes sem inventar METAR ou presumir que ele resolve sozinho todo o nexo.
5. Em caso internacional, o teto do atraso está no art. 22 de Montreal, sujeito a revisão/exceções, não no 19; material e moral têm regimes próprios. A Súmula 454/STJ é impertinente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
