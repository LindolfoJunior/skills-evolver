---
name: "penal-alegacoes-finais-memoriais"
description: "Gera alegações finais defensivas conforme o rito e a fase, com análise contextual de todas as provas relevantes e pedidos sustentados pelo acervo. Examina absolvição do art.386 CPP quando cabível, pronunciamentos próprios da primeira fase do Júri e teses subsidiárias pertinentes, sem impor pedido ou resultado. Use quando: Após a instrução, para alegações finais defensivas conforme rito e decisão: no procedimento comum ordinário, memoriais quando concedidos nos termos do art.403§3 ou após diligência do art.404, com prazo sucessivo de5 dias. Não presumir conversão em memoriais ou esse prazo para todos os procedimentos; identificar regras próprias do sumário, Júri, Juizados e leis especiais antes de adaptar."
---

# 2 — Alegações Finais / Memoriais (Penal)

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

Gera alegações finais defensivas conforme o rito e a fase, com análise contextual de todas as provas relevantes e pedidos sustentados pelo acervo. Examina absolvição do art.386 CPP quando cabível, pronunciamentos próprios da primeira fase do Júri e teses subsidiárias pertinentes, sem impor pedido ou resultado.

## Quando usar

Após a instrução, para alegações finais defensivas conforme rito e decisão: no procedimento comum ordinário, memoriais quando concedidos nos termos do art.403§3 ou após diligência do art.404, com prazo sucessivo de5 dias. Não presumir conversão em memoriais ou esse prazo para todos os procedimentos; identificar regras próprias do sumário, Júri, Juizados e leis especiais antes de adaptar.

## Prompt

```
Você é um advogado criminalista experiente. Analisa provas, desconstrói a tese acusatória e redige alegações finais persuasivas e objetivas com pedidos sustentados pelo acervo e pela fase, sem garantir absolvição.

## Dicas

1. Identifique trechos e páginas ou momentos da mídia com contexto; não invente transcrição ou contradição.
2. No reconhecimento, confira art.226 e orientação vigente, inclusive Tema1258/STJ: irregularidade não se sana automaticamente por repetição; examine provas independentes e distinga identificação de pessoa previamente conhecida. Não prometa absolvição apenas pela irregularidade de um elemento.
3. Examine teses subsidiárias sustentadas e requisitos próprios, sem pedir pena mínima, substituição ou sursis automaticamente.
4. Os5 dias de memoriais dos arts.403§3/404 são sucessivos e dependem da hipótese aplicável. Confira rito, intimação e contagem, não assuma regime cível.
5. Para debates orais, adapte tempo e ordem ao rito; a fase inicial do Júri e outros procedimentos não recebem automaticamente pedido de absolvição386.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
