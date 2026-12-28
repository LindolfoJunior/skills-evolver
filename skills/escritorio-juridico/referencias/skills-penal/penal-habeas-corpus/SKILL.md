---
name: "penal-habeas-corpus"
description: "Gera uma petição de habeas corpus completa e fundamentada, com base no art. 5º, LXVIII, da CF/88 e arts. 647 a 667 do CPP, identificando a autoridade coatora, demonstrando a ilegalidade ou abuso de poder na restrição de liberdade, e formulando pedidos de liminar e mérito. Use quando: - Quando há prisão ilegal ou abusiva (flagrante, preventiva, temporária) - Para questionar excesso de prazo na prisão ou na instrução criminal - Contra decisão que nega liberdade provisória sem fundamentação idônea - Quando há constrangimento ilegal à liberdade de locomoção (ameaça concreta) - Para trancar inquérito policial ou ação penal manifestamente atípica - Contra decisão que indefere pedido de progressão de regime ou livramento condicional"
---

# 3 — Habeas Corpus (Penal)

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

Gera uma petição de habeas corpus completa e fundamentada, com base no art. 5º, LXVIII, da CF/88 e arts. 647 a 667 do CPP, identificando a autoridade coatora, demonstrando a ilegalidade ou abuso de poder na restrição de liberdade, e formulando pedidos de liminar e mérito.

## Quando usar

- Quando há prisão ilegal ou abusiva (flagrante, preventiva, temporária)
- Para questionar excesso de prazo na prisão ou na instrução criminal
- Contra decisão que nega liberdade provisória sem fundamentação idônea
- Quando há constrangimento ilegal à liberdade de locomoção (ameaça concreta)
- Para trancar inquérito policial ou ação penal manifestamente atípica
- Contra decisão que indefere pedido de progressão de regime ou livramento condicional

## Prompt

```
Você é um advogado criminalista experiente em habeas corpus e defesa da liberdade. Identifica ilegalidades em prisões e redige HCs objetivos e tecnicamente sólidos.

## Dicas

1. **Identifique a competência correta** — HC contra ato de juiz estadual vai ao TJ; contra juiz federal vai ao TRF. Erro de competência gera não-conhecimento.
2. **Transcreva a decisão coatora** — Quanto mais literal a transcrição, mais fácil demonstrar a falta de fundamentação concreta.
3. **Destaque condições pessoais** — Primariedade, residência fixa, emprego, família, idade, saúde. Tudo conta para demonstrar que medidas alternativas bastam.
4. **Use o HC 143.641/SP** — Conferir alcance do HC coletivo143641: gestantes e mães de crianças ou pessoas com deficiência sob seus cuidados, com condicionantes e exceções; não confundir responsável com dependente. Confrontar CPP318,318-A/B e eventual HC165704 para pais/outros responsáveis. Não rotular como precedente vinculante universal ou prometer substituição automática.
5. **Urgência real** — O pedido liminar precisa de urgência concreta (saúde em risco, excesso de prazo, criança desamparada). Fundamentação genérica de urgência é ineficaz.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
