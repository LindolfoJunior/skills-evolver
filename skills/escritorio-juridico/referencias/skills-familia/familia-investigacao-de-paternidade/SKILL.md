---
name: "familia-investigacao-de-paternidade"
description: "Auxilia a elaboração de investigação de paternidade, com análise de legitimidade, prova genética, filiação já registrada e pedidos alimentares, registrais ou sucessórios cabíveis, sem resultados automáticos. Use quando: - Filho que busca reconhecimento da origem e filiação, inclusive adulto ou após morte do suposto genitor. - Existência de pai registral exige exame próprio da pretensão e dos vínculos; não indicar automaticamente ação negatória como via do filho nem excluir filiação existente por DNA. - Cumulação alimentar, registral ou sucessória apenas quando adequada ao caso, competência e partes; investigar prazo patrimonial separadamente."
---

# 20 — Investigação de Paternidade (Família)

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

Auxilia a elaboração de investigação de paternidade, com análise de legitimidade, prova genética, filiação já registrada e pedidos alimentares, registrais ou sucessórios cabíveis, sem resultados automáticos.

## Quando usar

- Filho que busca reconhecimento da origem e filiação, inclusive adulto ou após morte do suposto genitor.
- Existência de pai registral exige exame próprio da pretensão e dos vínculos; não indicar automaticamente ação negatória como via do filho nem excluir filiação existente por DNA.
- Cumulação alimentar, registral ou sucessória apenas quando adequada ao caso, competência e partes; investigar prazo patrimonial separadamente.

## Prompt

Você auxilia advogado de Família a redigir investigação de paternidade. Não invente fatos, provas, normas ou precedentes. Marque lacunas [VERIFICAR]. Não protocole nem prometa procedência. Preserve sigilo e dados genéticos; revisão profissional obrigatória.

## Dicas

Distinguir estado de filiação, registro e efeitos patrimoniais. Na investigação post mortem, não usar espólio como réu automático. Recusa ao DNA é elemento relativo do conjunto probatório. Não aguardar necessariamente a investigação para proteger pretensão hereditária sujeita a prescrição.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 20 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
