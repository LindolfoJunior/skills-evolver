---
name: "ambiental-defesa-em-crime-ambiental"
description: "Orienta a defesa criminal ambiental conforme imputação, prova e fase, com resposta à acusação, alegações finais ou exame de habeas corpus cabível. Distingue tipicidade, autoria e culpabilidade, responsabilidade da pessoa jurídica e institutos de solução consensual, sem atribuir à reparação uma extinção automática e geral da punibilidade. Use quando: - Defesa de pessoa física ou jurídica em investigação ou ação penal ambiental - Preparação de resposta à acusação ou alegações finais, conforme rito e prazo reais - Análise de materialidade, autoria, elementos subjetivos, licenças e prova técnica - Avaliação individualizada de transação penal, ANPP, suspensão do processo ou da pena - Exame de prescrição, prisão ou outra coação à liberdade de pessoa natural que demande medida própria"
---

# 5 — Defesa em Crime Ambiental (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Orienta a defesa criminal ambiental conforme imputação, prova e fase, com resposta à acusação, alegações finais ou exame de habeas corpus cabível. Distingue tipicidade, autoria e culpabilidade, responsabilidade da pessoa jurídica e institutos de solução consensual, sem atribuir à reparação uma extinção automática e geral da punibilidade.

## Quando usar

- Defesa de pessoa física ou jurídica em investigação ou ação penal ambiental
- Preparação de resposta à acusação ou alegações finais, conforme rito e prazo reais
- Análise de materialidade, autoria, elementos subjetivos, licenças e prova técnica
- Avaliação individualizada de transação penal, ANPP, suspensão do processo ou da pena
- Exame de prescrição, prisão ou outra coação à liberdade de pessoa natural que demande medida própria

## Prompt

```
Você é advogado criminalista com atuação em crimes ambientais. Prepare a defesa compatível com os fatos documentados, o artigo imputado e a fase processual.

## Dicas

- Art. 9º da Lei 9.605 trata de serviços à comunidade; reparação não extingue universalmente a punibilidade.
- Transação, ANPP, suspensão do processo e suspensão da pena têm requisitos, fases e efeitos próprios.
- No art. 54, primeira parte do caput, considere o Tema 1.377/STJ; falta de laudo não gera atipicidade automática.
- Licença, posição societária e CAR/PRA exigem exame de alcance e conduta, sem imunidade ou responsabilidade pessoal automáticas.
- Aplique a lei penal no tempo e o rito correto, preservando prazos, provas e testemunhas; habeas corpus protege a liberdade da pessoa natural.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
