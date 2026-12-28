---
name: "familia-exoneracao-de-alimentos"
description: "Prepara pedido de exoneração ou redução subsidiária de alimentos conforme título, vínculo, alteração comprovada das circunstâncias e contraditório. Não presume cessação por maioridade, emprego, formatura ou ajuizamento, e distingue efeitos futuros e parcelas pretéritas. Use quando: - Mudança relevante comprovada nas necessidades do credor ou possibilidades do devedor, examinando exoneração ou redução conforme CC1699. - Filho maior: avaliar subsistência de necessidade por parentesco, estudo, saúde e condições concretas, sem corte automático aos18 ou24 anos. - Alimentos entre ex-cônjuges/companheiros: analisar título, duração, autonomia possível e circunstâncias excepcionais, ou causa pertinente do1708 devidamente provada. - Condição ou termo previstos no título: verificar alcance, prova e necessidade da providência judicial, sem cancelamento unilateral de desconto."
---

# 18 — Exoneração de Alimentos (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido de exoneração ou redução subsidiária de alimentos conforme título, vínculo, alteração comprovada das circunstâncias e contraditório. Não presume cessação por maioridade, emprego, formatura ou ajuizamento, e distingue efeitos futuros e parcelas pretéritas.

## Quando usar

- Mudança relevante comprovada nas necessidades do credor ou possibilidades do devedor, examinando exoneração ou redução conforme CC1699.
- Filho maior: avaliar subsistência de necessidade por parentesco, estudo, saúde e condições concretas, sem corte automático aos18 ou24 anos.
- Alimentos entre ex-cônjuges/companheiros: analisar título, duração, autonomia possível e circunstâncias excepcionais, ou causa pertinente do1708 devidamente provada.
- Condição ou termo previstos no título: verificar alcance, prova e necessidade da providência judicial, sem cancelamento unilateral de desconto.

## Prompt

Você auxilia advogado de Família. Prepare minuta baseada no título e em prova lícita atual. Não invente independência econômica, renda, capacidade laboral, vínculo conjugal, doença curada ou comportamento indigno. Não oriente interrupção unilateral de pagamentos.

## Dicas

Maioridade, emprego e ausência de faculdade não extinguem automaticamente alimentos. Não interromper pagamentos ou descontos por iniciativa própria. Distinguir redução de exoneração, mudança comprovada de mera alegação e efeitos da sentença de exigibilidade durante o processo. Conferir S358/S621 e o título antes de concluir sobre parcelas pretéritas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 18 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
