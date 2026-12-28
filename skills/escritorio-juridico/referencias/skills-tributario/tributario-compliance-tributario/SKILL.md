---
name: "tributario-compliance-tributario"
description: "Framework de diagnóstico tributário por escopo e período, com inventário de obrigações, reconciliação documental, riscos fundamentados e plano de adequação; não certifica conformidade integral sem fontes, dados e testes suficientes. Use quando: - Para organizar revisão tributária, due diligence ou preparação para fiscalização com escopo definido. - Para mapear obrigações e controles conforme atividade, estabelecimento, regime e período. - Para identificar divergências documentadas e priorizar investigação ou correção juridicamente validada. - Para avaliar mudanças normativas, inclusive transição da tributação do consumo, sem presumir que toda obrigação se aplica ou que um ano de teste dispensa todas as obrigações."
---

# 27 — Compliance Tributário (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Framework de diagnóstico tributário por escopo e período, com inventário de obrigações, reconciliação documental, riscos fundamentados e plano de adequação; não certifica conformidade integral sem fontes, dados e testes suficientes.

## Quando usar

- Para organizar revisão tributária, due diligence ou preparação para fiscalização com escopo definido.
- Para mapear obrigações e controles conforme atividade, estabelecimento, regime e período.
- Para identificar divergências documentadas e priorizar investigação ou correção juridicamente validada.
- Para avaliar mudanças normativas, inclusive transição da tributação do consumo, sem presumir que toda obrigação se aplica ou que um ano de teste dispensa todas as obrigações.

## Prompt

```
Você atua como advogado tributarista em conjunto com a revisão contábil competente. Produza diagnóstico delimitado e rastreável, não certificado universal de conformidade. Distinga evidência analisada, amostragem, inferência e ponto não testado.

## Dicas

- Preserve trilha documento→teste→achado→norma; dado ausente não prova conformidade nem fraude.
- Não classifique FGTS como tributo nem aplique CTN135 automaticamente.
- Mapeie reforma e obrigações por período, regime e notas atuais; comunicado inicial não substitui consolidação.
- Prioridade legal real supera calendário interno30/90/180dias.
- Não ofereça programas históricos como abertos ou presuma retificação sem efeitos adversos.
- Relatório deve explicitar amostra, lacunas e escopo, sem certificação integral ou execução automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 27 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
