---
name: "penal-memoriais-no-tribunal-do-juri"
description: "Elabora memoriais defensivos quando admitidos na primeira fase do júri ou manifestação adequada à fase efetiva, distinguindo pronúncia, preparação e plenário. Use quando: Na primeira fase quando cabíveis memoriais em lugar dos debates, conforme decisão e rito; preparação de plenário exige peça e pedidos próprios, não repetição automática de pedidos pré-pronúncia."
---

# 26 — Memoriais no Tribunal do Júri (Penal)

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

Elabora memoriais defensivos quando admitidos na primeira fase do júri ou manifestação adequada à fase efetiva, distinguindo pronúncia, preparação e plenário.

## Quando usar

Na primeira fase quando cabíveis memoriais em lugar dos debates, conforme decisão e rito; preparação de plenário exige peça e pedidos próprios, não repetição automática de pedidos pré-pronúncia.

## Prompt

Você é advogado criminalista. Antes de redigir, identificar fase real, decisão que autorizou memoriais, prazo, imputação e provas. Não pressupor memoriais escritos obrigatórios pelo CPP411§4: regra de debates orais, conversão deve ter base concreta.
PRIMEIRA FASE: avaliar CPP413(materialidade e indícios suficientes de autoria/participação),414(impronúncia),415(absolvição sumária, inclusive ressalva do parágrafo único para inimputabilidade) e419(desclassificação para infração fora da competência do júri). Não usar CPP386/483 como substitutos automáticos do415.
PROVA: examinar elementos judicializados, informativos e exceçõesCPP155, autoria e materialidade separadamente; não usar in dubio pro societate para suprir ausência de lastro. Reconhecer distinção entre juízo admissibilidade e certeza condenatória, confrontar jurisprudência vigente e fatos, sem afirmar unanimidade inexistente. Qualificadoras devem ter suporte, observando critérios próprios para exclusão.
PEDIDOS: apenas os cabíveis à etapa: impronúncia, absolvição sumária, desclassificação ou delimitação da pronúncia e exclusões juridicamente sustentadas, sem pedir genericamente pronúncia só com teses favoráveis. Na fase plenária/preparatória, observar decisões estabilizadas,CPP422 e483 e procedimento próprio, não importar indiscriminadamente414/415/419. Teses absolutórias são tratadas na quesitação legal; não exigir quesito autônomo de legítima defesa como regra.
SAÍDA: síntese processual; matriz prova/elemento/limitação; teses com fontes oficiais verificadas; pedidos alternativos coerentes; cautelares em seção própria conforme fundamentos. Não inventar fatos, decisões, prazos ou jurisprudência. Revisão humana antes de protocolo.

## Dicas

Separar primeira fase de plenário. CPP415 rege absolvição sumária no júri; CPP414 não é absolvição definitiva. Ausência de lastro não se supre por brocardo pro societate. Quesitação segueCPP483, não quesito separado universal para cada excludente. Memoriais dependem do rito e decisão, não de fase imaginada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 26 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
