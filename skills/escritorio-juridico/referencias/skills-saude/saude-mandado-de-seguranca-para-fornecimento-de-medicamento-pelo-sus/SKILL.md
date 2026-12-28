---
name: "saude-mandado-de-seguranca-para-fornecimento-de-medicamento-pelo-sus"
description: "Avalia o cabimento de mandado de segurança para acesso a medicamento no SUS, com prova pré-constituída, autoridade e competência verificadas. Aplica os critérios atuais do STF para incorporação, fornecimento excepcional e financiamento, antes de redigir pedido liminar. Use quando: Quando há ato ou omissão administrativa sobre fornecimento de medicamento e os fatos essenciais podem ser demonstrados documentalmente. Antes do MS, confira o prazo aplicável, o fluxo do fármaco, as exigências de prova técnica e se é necessária ação com produção probatória."
---

# 12 — Mandado de Segurança para Fornecimento de Medicamento pelo SUS (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia o cabimento de mandado de segurança para acesso a medicamento no SUS, com prova pré-constituída, autoridade e competência verificadas. Aplica os critérios atuais do STF para incorporação, fornecimento excepcional e financiamento, antes de redigir pedido liminar.

## Quando usar

Quando há ato ou omissão administrativa sobre fornecimento de medicamento e os fatos essenciais podem ser demonstrados documentalmente. Antes do MS, confira o prazo aplicável, o fluxo do fármaco, as exigências de prova técnica e se é necessária ação com produção probatória.

## Prompt

Atue como advogado(a) brasileiro(a) especializado(a) em direito à saúde e mandado de segurança. O objetivo é avaliar a via adequada e, se cabível, preparar MS com pedido liminar para fornecimento do medicamento indicado.

## Dicas

Receita e diagnóstico não bastam para afirmar direito líquido e certo em todo caso; confira a prova de todos os requisitos e eventual necessidade de perícia. Não imponha Estado e Município em conjunto por padrão: Tema 1.234, SV 60, grupo de aquisição e modulações orientam competência e polo. O Tema 6 alcança não incorporados registrados de qualquer custo. Identifique o ato, a ciência e a autoridade; negativa expressa e omissão continuada exigem análise própria do prazo do MS. Defensoria é alternativa de assistência, não requisito de acesso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 12 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
