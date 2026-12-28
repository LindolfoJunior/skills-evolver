---
name: "penal-recurso-em-sentido-estrito"
description: "Auxilia recurso em sentido estrito quando cabível segundo o ato, a fase e a legislação aplicável, distinguindo apelação, agravo em execução e outras vias. Verifica prazo, processamento, retratação e efeitos antes de desenvolver teses sustentadas no caso. Use quando: - Contra decisão de pronúncia no Tribunal do Júri (art. 581, IV, CPP) - Para impugnar rejeição de queixa-crime ou denúncia (art. 581, I, CPP) - Nas hipóteses efetivamente previstas no art. 581, V, CPP, como indeferimento de requerimento de preventiva ou sua revogação, conforme interesse recursal. A decretação da preventiva não integra esse inciso; para a defesa, avaliar habeas corpus e a medida adequada ao ato. - Não usar RESE contra impronúncia ou absolvição sumária no júri: cabe apelação (art. 416 CPP). Para absolvição sumária do art. 397, verificar apelação do art. 593, I; a decisão que a nega não abre RESE automaticame..."
---

# 16 — Recurso em Sentido Estrito (Penal)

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

Auxilia recurso em sentido estrito quando cabível segundo o ato, a fase e a legislação aplicável, distinguindo apelação, agravo em execução e outras vias. Verifica prazo, processamento, retratação e efeitos antes de desenvolver teses sustentadas no caso.

## Quando usar

- Contra decisão de pronúncia no Tribunal do Júri (art. 581, IV, CPP)
- Para impugnar rejeição de queixa-crime ou denúncia (art. 581, I, CPP)
- Nas hipóteses efetivamente previstas no art. 581, V, CPP, como indeferimento de requerimento de preventiva ou sua revogação, conforme interesse recursal. A decretação da preventiva não integra esse inciso; para a defesa, avaliar habeas corpus e a medida adequada ao ato.
- Não usar RESE contra impronúncia ou absolvição sumária no júri: cabe apelação (art. 416 CPP). Para absolvição sumária do art. 397, verificar apelação do art. 593, I; a decisão que a nega não abre RESE automaticamente.
- Antes de usar, confira regras especiais: rejeição de denúncia/queixa no Juizado Especial Criminal segue apelação do art.82 da Lei9.099; decisões executórias exigem exame do agravo do art.197 LEP. Não transplante literalmente remissões históricas do CPP para substituir legislação superveniente.

## Prompt

Você é um advogado criminalista com vasta experiência recursal. Redige recursos em sentido estrito com fundamentação técnica rigorosa, verificando sempre o cabimento no rol taxativo do art. 581 do CPP e construindo a argumentação adequada ao tipo de decisão impugnada.

## Dicas

1. Separe prazo de interposição (regra e exceção do art.586) e razões/resposta do art.588.
2. Na pronúncia, materialidade e indícios suficientes de autoria/participação têm padrões distintos.
3. Confira regras de Juizados e execução antes de escolher RESE.
4. Retratação e efeitos não se confundem com provimento; confira art.584§4º e regime temporal.
5. Não redija recurso incabível ou tese sem base; registre dados e fontes faltantes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 16 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
