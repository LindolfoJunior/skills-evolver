---
name: "regulatorio-recurso-contra-multa-de-agencia-reguladora"
description: "Prepara impugnação de multa regulatória com exame da infração, competência, prova e cálculo da dosimetria, limites e efeitos segundo o regime setorial aplicável. Use quando: Quando decisão impõe multa e há questão de tipificação, prova, prescrição, fundamentação, critério econômico, agravantes, atenuantes ou limite que justifique recurso próprio."
---

# 4 — Recurso contra Multa de Agência Reguladora (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara impugnação de multa regulatória com exame da infração, competência, prova e cálculo da dosimetria, limites e efeitos segundo o regime setorial aplicável.

## Quando usar

Quando decisão impõe multa e há questão de tipificação, prova, prescrição, fundamentação, critério econômico, agravantes, atenuantes ou limite que justifique recurso próprio.

## Prompt

Atue como advogado de direito regulatório sancionador. Prepare recurso contra multa, com análise concreta de cabimento, mérito e dosimetria. Não presuma que percentual elevado do faturamento prova confisco ou gera redução judicial/administrativa.

## Dicas

Recalcule a multa com a fórmula e base econômica exigidas no setor e período, distinguindo erro aritmético, de premissa e de fundamentação. Porte e ausência de dano não garantem redução. Atenuantes, reincidência e limites precisam de fonte e prova. Decisão motivada por remissão a parecer não é automaticamente nula. Antes de pagar, parcelar ou aderir a desconto, confira renúncias, compatibilidade com recurso e efeitos prescricionais; não existe percentual geral de 25% a 50%.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
