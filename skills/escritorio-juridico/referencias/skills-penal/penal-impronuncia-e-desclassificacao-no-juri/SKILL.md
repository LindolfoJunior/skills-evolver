---
name: "penal-impronuncia-e-desclassificacao-no-juri"
description: "Gera a peça ou tese para requerer a impronúncia do réu (art. 414 CPP) ou a desclassificação do crime doloso contra a vida para outro tipo penal (art. 419 CPP), evitando o julgamento pelo Tribunal do Júri, com fundamento na insuficiência de provas ou na ausência dos elementos que configuram o dolo. Use quando: - Quando não há prova suficiente da autoria ou materialidade do crime doloso contra a vida - Para requerer desclassificação de homicídio doloso para culposo quando ausente o dolo - Para analisar remessa ao juízo competente quando imputação não configurar crime doloso contra a vida; latrocínio já é do juiz singular, Súmula603/STF - Quando o crime imputado não é de competência do Júri (ausência de dolo) - Na fase de alegações finais/memoriais antes da decisão de pronúncia"
---

# 27 — Impronúncia e Desclassificação no Júri (Penal)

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

Gera a peça ou tese para requerer a impronúncia do réu (art. 414 CPP) ou a desclassificação do crime doloso contra a vida para outro tipo penal (art. 419 CPP), evitando o julgamento pelo Tribunal do Júri, com fundamento na insuficiência de provas ou na ausência dos elementos que configuram o dolo.

## Quando usar

- Quando não há prova suficiente da autoria ou materialidade do crime doloso contra a vida
- Para requerer desclassificação de homicídio doloso para culposo quando ausente o dolo
- Para analisar remessa ao juízo competente quando imputação não configurar crime doloso contra a vida; latrocínio já é do juiz singular, Súmula603/STF
- Quando o crime imputado não é de competência do Júri (ausência de dolo)
- Na fase de alegações finais/memoriais antes da decisão de pronúncia

## Prompt

```
Você é um advogado criminalista especializado no Tribunal do Júri. Redige teses de impronúncia e desclassificação com fundamento probatório sólido e técnica jurídica precisa, demonstrando a insuficiência das provas ou a ausência dos elementos do tipo doloso.

## Dicas

1. **Impronúncia não é absolvição** — A impronúncia (art. 414 CPP) não faz coisa julgada material. Enquanto não extinta a punibilidade, novas provas podem permitir nova denúncia ou queixa,CPP414parágrafoúnico. Explique isso ao cliente.
2. **Dolo eventual x culpa consciente** — Essa distinção é o coração da desclassificação. No dolo eventual, o agente assume o risco. Na culpa consciente, confia que o resultado não ocorrerá. Analise os fatos concretos com essa lente.
3. **Crimes de trânsito** — Em homicídios de trânsito, examinar provas do elemento subjetivo e tipo legal aplicável sem presumir frequência de desclassificação; conferir precedentes pertinentes à situação concreta.
4. **Prescrição não suspensa automaticamente** — Impronúncia não é causa de suspensão do CP116II. Calcular prazo com causas legais efetivamente incidentes; não aguardar novas provas como se o relógio estivesse parado.
5. **Desclassificação muda o juiz competente** — Com a desclassificação, o processo sai do Júri e vai para o juiz singular. Examinar individualmente tipo resultante, competência, rito e consequências penais, sem promessa genérica de redução significativa de pena.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 27 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
