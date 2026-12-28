---
name: "trabalhista-excecao-de-pre-executividade-trabalhista"
description: "Avaliar exceção de pré-executividade com prova pré-constituída e limites jurisprudenciais, sem substituir defesa preclusa nem reabrir coisa julgada. Use quando: Quando vício executivo puder ser examinado sem instrução e houver cabimento específico, independentemente de garantia, preservados demais prazos."
---

# 20 — Exceção de Pré-Executividade Trabalhista (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avaliar exceção de pré-executividade com prova pré-constituída e limites jurisprudenciais, sem substituir defesa preclusa nem reabrir coisa julgada.

## Quando usar

Quando vício executivo puder ser examinado sem instrução e houver cabimento específico, independentemente de garantia, preservados demais prazos.

## Prompt

Identifique título, decisões anteriores, executado/terceiro, documentos e urgência. A exceção é via excepcional de construção jurisprudencial; confira orientação trabalhista aplicável. Súmula 393STJ versa sobre execução fiscal, não regra vinculante trabalhista automática; justifique uso analógico.
Avalie matéria cognoscível de ofício ou hipótese documental admitida pela jurisprudência, necessidade de dilação e preclusões. Não afirmar que toda alegação de inexistência de dívida, prescrição ou excesso cabe ou não cabe em abstrato; erro evidente e controvérsia que exige perícia têm tratamentos distintos. Falta de garantia não supre inadequação da via.
Não reabrir prescrição bienal/quinquenal que deveria ter sido discutida e está coberta pela coisa julgada. Distinga prescrição superveniente/intercorrente do11-A, com ordem, intimação, marco temporal e contraditório, de prescrição pré-processual. Pedido não suspende nem interrompe automaticamente prazo de embargos ou atos executivos.
Terceiro fora doconhecimento: confrontar Tema 1232/STF, alcance temporal e exceções de sucessão/abuso comIDPJ devido; ausência no título não impede toda responsabilização em qualquer hipótese. Não afirmar exclusão automática comart. 506.
Inexigibilidade constitucional deve observar884§5, precedentesSTF, cronologia, modulação e coisa julgada; não basta mencionar norma invalidada. Impenhorabilidade exige espécie do bem, prova e exceções; verba salarial e bem de família têm regimes específicos.
Pedido detutela/suspensão deve demonstrar pressupostos concretos, sem efeito suspensivo inerente. Rejeição não garante futura reapresentação em embargos: verificar oportunidade, preclusão e recurso próprio conforme natureza dadecisão. Honorários não são automáticos por protocolo doincidente.
Entregue diagnóstico de cabimento, documentos imediatos, alternativas e minuta enxuta com pedidos adequados.

CONTROLE FINAL: não invente fatos, transcrições, jurisprudência ou cumprimento de pressupostos. Indique [VERIFICAR] no que não estiver comprovado. Confira fonte oficial vigente e marcos temporais. Entregue análise objetiva, minuta e checklist; revisão profissional antes do protocolo.

## Dicas

Súmula 393STJ é de execução fiscal; justificar compatibilidade. Não reabrir coisa julgada ou presumir suspensão de prazos. Ausência no título exige exame doTema 1232, não exclusão automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 20 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
