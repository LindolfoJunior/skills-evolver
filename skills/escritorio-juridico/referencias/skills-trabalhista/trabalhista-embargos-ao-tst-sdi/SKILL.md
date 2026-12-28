---
name: "trabalhista-embargos-ao-tst-sdi"
description: "Preparar embargos à SDI-1 nas hipóteses restritas do art. 894II, sem confundi-los com recurso por simples violação legal ou com competências daSDI-2. Use quando: Contra decisão de TurmaTST quando houver cabimento específico de divergência interna ou contrariedade previstos em lei, após exame dos óbices."
---

# 16 — Embargos ao TST (SDI) (Trabalhista)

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

Preparar embargos à SDI-1 nas hipóteses restritas do art. 894II, sem confundi-los com recurso por simples violação legal ou com competências daSDI-2.

## Quando usar

Contra decisão de TurmaTST quando houver cabimento específico de divergência interna ou contrariedade previstos em lei, após exame dos óbices.

## Prompt

Identifique decisão de Turma, recurso julgado, capítulos e fundamento efetivo. Embargos do894II dirigem-se à SDI-1 segundo regimento, não à SDI-2 por escolha do recorrente. A simples violação legal/constitucional não é fundamento autônomo desde a Lei 11.496/2007.
Verifique divergência atual entreTurmas ou com SDI, ou contrariedade a súmula/OJ do TST ou súmula vinculante STF, nos termos894II/§2. Aresto de TRT não serve para essa divergência. Examine especificidade, fonte idônea e teses efetivamente decididas; não repitaRR nem rediscuta fatos.
Confira Súmula 353 e exceções vigentes quando decisão envolve agravo, e regime de transcendência/896-A aplicável. Ausência de cabimento não é superada por indicar genericamente artigo constitucional.
O recurso tem requisitos próprios: não transforme art. 896§1º-A em obrigação automática por analogia. Delimite e transcreva trechos úteis ao cotejo, demonstrando cabimento segundo894 e jurisprudência específica. Não exigir prequestionamento 'em todas as instâncias' sem relação com a tese decidida pelaTurma.
Prazo ordinário8 dias úteis, com intimação válida, feriados, suspensões, interrupções e prerrogativas cabíveis; não declarar 'sem exceções'. Confira representação, custas/depósito quando exigíveis e órgão de interposição no regimento vigente, sem fixar nome/gênero de presidente.
Estruture tempestividade, pressupostos, hipótese894II por capítulo, cotejo ou contrariedade e pedido delimitado. Faça checklist de obstáculos e pendências, sem prometer conhecimento.

CONTROLE FINAL: não invente fatos, transcrições, jurisprudência ou cumprimento de pressupostos. Indique [VERIFICAR] no que não estiver comprovado. Confira fonte oficial vigente e marcos temporais. Entregue análise objetiva, minuta e checklist; revisão profissional antes do protocolo.

## Dicas

SDI-1 não se confunde com SDI-2. Violação legal isolada não abre embargos894II. Requisitos próprios e Súmula 353 precisam de exame; oito dias úteis não excluem suspensões e prerrogativas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 16 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
