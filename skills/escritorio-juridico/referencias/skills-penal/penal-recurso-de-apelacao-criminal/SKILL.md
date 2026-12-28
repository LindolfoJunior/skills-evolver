---
name: "penal-recurso-de-apelacao-criminal"
description: "Gera um recurso de apelação criminal completo e fundamentado (art. 593 do CPP), com preliminares recursais, razões de mérito, pedidos de reforma e prequestionamento, pronto para interposição perante o Tribunal competente. Use quando: - Ao receber sentença condenatória ou absolutória que se pretende reformar - Para impugnar decisões definitivas ou com força de definitivas (art. 593, II, CPP) - Para recorrer de decisões do Tribunal do Júri nas hipóteses do art. 593, III, CPP - Quando o prazo de 5 dias para interposição estiver correndo e precisar agilizar a peça - Para padronizar recursos de apelação criminal no escritório"
---

# 5 — Recurso de Apelação Criminal (Penal)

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

Gera um recurso de apelação criminal completo e fundamentado (art. 593 do CPP), com preliminares recursais, razões de mérito, pedidos de reforma e prequestionamento, pronto para interposição perante o Tribunal competente.

## Quando usar

- Ao receber sentença condenatória ou absolutória que se pretende reformar
- Para impugnar decisões definitivas ou com força de definitivas (art. 593, II, CPP)
- Para recorrer de decisões do Tribunal do Júri nas hipóteses do art. 593, III, CPP
- Quando o prazo de 5 dias para interposição estiver correndo e precisar agilizar a peça
- Para padronizar recursos de apelação criminal no escritório

## Prompt

```
Você é um advogado criminalista experiente em recursos criminais. Redige apelações objetivas, diretas e tecnicamente sólidas, identificando todos os vícios da sentença.

## Dicas

1. **Ataque a dosimetria** — Erros na fixação da pena são os mais comuns e os mais reformados pelos Tribunais. Analise cada fase do cálculo (arts. 59, 61-65, 68 CP).
2. **Prequestione sempre** — Inclua prequestionamento de dispositivos constitucionais e legais para não perder a via do recurso especial ou extraordinário.
3. **Explore nulidades** — Arguir nulidades pertinentes com prejuízo e limites de devolução; não presumir agravamento de ofício contra o réu, observando Súmula160/STF e vedação de reformatio in pejus.
4. **Peça ajustes específicos** — Após o resultado, peça: "Reforce a tese de insuficiência probatória" ou "Detalhe a impugnação da primeira fase da dosimetria".
5. **Atente ao prazo** — Interposição em 5 dias da intimação; razões em regra8dias, ressalva contravenções3dias (art600CPP); conferir rito especial, inclusive JECRIM, e prerrogativas. Para réu preso, conferir intimação pessoal dele e a de seu defensor e o marco da última intimação exigida, não apenas a do acusado. Identificar modalidade de defesa, ato e prerrogativas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
