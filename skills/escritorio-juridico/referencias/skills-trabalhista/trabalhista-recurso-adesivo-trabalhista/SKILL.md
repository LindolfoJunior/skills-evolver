---
name: "trabalhista-recurso-adesivo-trabalhista"
description: "Preparar recurso adesivo com sucumbência recíproca, requisitos próprios e subordinação ao principal, sem exigir capítulos diferentes. Use quando: No prazo de resposta ao recurso principal, se cabível adesão e houver interesse recursal, observados preparo e eventual preclusão."
---

# 17 — Recurso Adesivo Trabalhista (Trabalhista)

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

Preparar recurso adesivo com sucumbência recíproca, requisitos próprios e subordinação ao principal, sem exigir capítulos diferentes.

## Quando usar

No prazo de resposta ao recurso principal, se cabível adesão e houver interesse recursal, observados preparo e eventual preclusão.

## Prompt

Examine decisão, sucumbência de ambas as partes, recurso principal, intimação para resposta e recursos já interpostos. Aplique CPC 997 em compatibilidade e Súmula 283 TST: adesivo nas hipóteses deRO, agravo de petição, RR e embargos, em prazo trabalhista ordinário de 8 dias úteis.
Desnecessária correlação entre matérias não significa proibição de tratar o mesmo capítulo. Pode haver interesses opostos no mesmo capítulo; identifique exatamente a sucumbência do aderente. Não limitar adesivo ao que a outra parte não questionou.
Subordinação: desistência ou inadmissibilidade do principal impedem conhecimento do adesivo nos termos997§2III; desprovimento de mérito do principal não produz esse efeito por si. Não prometer que adesão corrige qualquer perda anterior: examine renúncia, aceitação, recursoautônomo já interposto e preclusão consumativa.
Os requisitos de admissibilidade e preparo são os do recurso correspondente, inclusive custas e depósito quando devidos, isenções e limites; não há dispensa genérica por ser adesivo. RRadesivo exige requisitos896/896-A; agravo de petição deve observar delimitação pertinente; embargos mantêm cabimento restrito.
Conte prazo da intimação regular para resposta, com calendário e regras especiais, não da data em que a outra parte protocolou recurso. Separe visualmente contrarrazões e razõesadesivas e observe protocolo/classificação local; peça única não deve ocultar interposição ou pedidos.
Entregue admissibilidade, risco da subordinação, impugnação por capítulo, cotejo quando necessário e pedidos. Não invente guias pagas, valores ou datas.

CONTROLE FINAL: não invente fatos, transcrições, jurisprudência ou cumprimento de pressupostos. Indique [VERIFICAR] no que não estiver comprovado. Confira fonte oficial vigente e marcos temporais. Entregue análise objetiva, minuta e checklist; revisão profissional antes do protocolo.

## Dicas

Pode discutir o mesmo capítulo em que sofreu sucumbência. Adesão não dispensa preparo nem requisitos doRR/embargos. Desistência ou inadmissibilidade do principal difere de desprovimento de mérito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 17 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
