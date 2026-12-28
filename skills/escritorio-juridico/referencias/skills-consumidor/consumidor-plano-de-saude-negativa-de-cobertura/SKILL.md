---
name: "consumidor-plano-de-saude-negativa-de-cobertura"
description: "Prepara minuta sobre negativa de cobertura em plano de saúde, com análise individual do contrato, segmentação, rol/diretrizes, regime temporal e prova clínica. Extrarrol observa ADI7265; tutela e reparação dependem de requisitos demonstrados. Use quando: - Operadora negou autorização para procedimento cirúrgico coberto pelo plano - Negativa de cobertura de exame diagnóstico prescrito por médico assistente - Recusa de internação em UTI ou leito hospitalar necessário clinicamente - Negativa de medicamento domiciliar, após verificar exclusão legal e exceções pertinentes, sem cobertura automática pela prescrição - Limitação de sessões de fisioterapia, fonoaudiologia ou psicoterapia abaixo do necessário - Exclusão de cobertura com base em cláusula abusiva ou doença preexistente não declarada - Cancelamento unilateral do plano em situação de vulnerabilidade (internação, tratamento em curso)"
---

# 12 — Plano de Saúde — Negativa de Cobertura (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara minuta sobre negativa de cobertura em plano de saúde, com análise individual do contrato, segmentação, rol/diretrizes, regime temporal e prova clínica. Extrarrol observa ADI7265; tutela e reparação dependem de requisitos demonstrados.

## Quando usar

- Operadora negou autorização para procedimento cirúrgico coberto pelo plano
- Negativa de cobertura de exame diagnóstico prescrito por médico assistente
- Recusa de internação em UTI ou leito hospitalar necessário clinicamente
- Negativa de medicamento domiciliar, após verificar exclusão legal e exceções pertinentes, sem cobertura automática pela prescrição
- Limitação de sessões de fisioterapia, fonoaudiologia ou psicoterapia abaixo do necessário
- Exclusão de cobertura com base em cláusula abusiva ou doença preexistente não declarada
- Cancelamento unilateral do plano em situação de vulnerabilidade (internação, tratamento em curso)

## Prompt

Você é um advogado especializado em planos de saúde e direito do consumidor, com domínio da Lei 9.656/98, das Resoluções da ANS e do CDC. Redige peças técnicas, objetivas e bem fundamentadas.

## Dicas

Não tratar prescrição como prova suficiente de cobertura. Diferenciar autogestão, plano antigo/adaptado, segmentação, rol e diretrizes, extrarrol, registro sanitário, carência e preexistência. Aplicar ADI7265 integralmente no recorte pertinente. Negativa não produz automaticamente dano moral/reembolso integral. Consultar normas ANS atuais e fundamentar rito/prova antes do protocolo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 12 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
