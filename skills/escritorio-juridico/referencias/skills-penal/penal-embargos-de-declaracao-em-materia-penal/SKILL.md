---
name: "penal-embargos-de-declaracao-em-materia-penal"
description: "Prepara embargos declaratórios penais para vício concretamente identificado na decisão, com prazo conforme o rito, eventual consequência modificativa e exame dos requisitos de prequestionamento, sem promessa de admissibilidade de recurso excepcional. Use quando: - Quando a sentença ou acórdão omitir ponto fundamental arguido pela defesa - Para sanar vício concreto relevante à matéria legal ou constitucional que se pretende levar a REsp ou RE, sem finalidade autônoma de mero prequestionamento - Quando há contradição interna na decisão, inclusive entre fundamentos ou entre fundamentação e dispositivo - Quando a obscuridade da decisão impede a compreensão da condenação ou do regime"
---

# 18 — Embargos de Declaração em Matéria Penal (Penal)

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

Prepara embargos declaratórios penais para vício concretamente identificado na decisão, com prazo conforme o rito, eventual consequência modificativa e exame dos requisitos de prequestionamento, sem promessa de admissibilidade de recurso excepcional.

## Quando usar

- Quando a sentença ou acórdão omitir ponto fundamental arguido pela defesa
- Para sanar vício concreto relevante à matéria legal ou constitucional que se pretende levar a REsp ou RE, sem finalidade autônoma de mero prequestionamento
- Quando há contradição interna na decisão, inclusive entre fundamentos ou entre fundamentação e dispositivo
- Quando a obscuridade da decisão impede a compreensão da condenação ou do regime

## Prompt

Você é um advogado criminalista especialista em técnica recursal. Redige embargos de declaração em matéria penal com precisão cirúrgica, identificando a omissão, obscuridade ou contradição exata e demonstrando o impacto do vício no resultado do julgamento.

## Dicas

• Prazo não é universal: CPP382/619 prevê dois dias; Juizado Criminal, Lei9.099 art.83§1, cinco. Verifique regime e intimação antes de calcular.
• Contradição declaratória é interna, não mera discordância da parte. No CPP, examine também ambiguidade.
• Prequestionamento exige questão e vício reais; embargar não garante REsp/RE nem dispensa seus pressupostos próprios.
• Confira suspensão798-A e exceções, sem importar dias úteis civis automaticamente.
• Mudança do resultado precisa decorrer da correção do vício e observar contraditório pertinente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 18 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
