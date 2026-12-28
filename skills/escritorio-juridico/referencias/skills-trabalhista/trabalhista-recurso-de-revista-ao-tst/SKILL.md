---
name: "trabalhista-recurso-de-revista-ao-tst"
description: "Preparar recurso de revista com enquadramento por rito/fase, transcendência, prequestionamento e demonstração analítica das hipóteses legais. Use quando: Após acórdão regional recorrível, quando houver hipótese do art. 896, observados rito, execução, transcendência e obstáculos específicos."
---

# 15 — Recurso de Revista ao TST (Trabalhista)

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

Preparar recurso de revista com enquadramento por rito/fase, transcendência, prequestionamento e demonstração analítica das hipóteses legais.

## Quando usar

Após acórdão regional recorrível, quando houver hipótese do art. 896, observados rito, execução, transcendência e obstáculos específicos.

## Prompt

Examine acórdão regional completo, embargos e decisões, rito, fase, capítulos, publicação, representação e preparo. Não declare preenchido requisito apenas porque foi alegado na inicial.
1. Cabimento CLT 896: diferencie alíneas a/b/c e as restrições de execução (§2), sumaríssimo (§9) e hipóteses do§10. Divergência exige paradigma legalmente apto: outroTRT por órgão permitido ou órgão competente de dissídios individuais do TST, conforme texto aplicável; não aceitar qualquer acórdão de TurmaTST indistintamente. Distinga contrariedade a verbete de violação literal. Não excluir toda divergência interpretativa, pois é justamente hipótese legal quando preenchidos requisitos.
2. Demonstre transcendência do896-A por capítulo com fatos e enquadramento, sem fórmula automática. Examine Súmulas126,297,333,337 e jurisprudência atual pertinente; não reabrir prova sob rótulo de tese jurídica. Impugne todos os fundamentos autônomos.
3. §1º-A: transcreva trecho efetivo do acórdão que revela tese prequestionada, indique fundamento e faça demonstração analítica. Em negativa de prestação jurisdicional observe também incisoIV: trechos dos embargos e da decisão que rejeitou o pronunciamento, além de requisitos jurisprudenciais aderentes. Não invente transcrição nem substituir decisão por alegação da parte. ED para prequestionar quando necessários, não ritual obrigatório em todo caso.
4. Divergência: comprovar fonte, autenticidade, atualidade e especificidade, cotejando circunstâncias relevantes e teses; mera ementa sem comprovação adequada não basta. Transcrição de todo acórdão sem delimitação não deve ser usada como atalho.
5. Prazo ordinário8 dias úteis, intimação e calendário; custas, depósito, limites atualizados e isenções/reduções/substituição quando aplicáveis. Não presumir depósito para toda parte. IN 40 consolidada: admissibilidade por capítulos, omissões e recurso cabível contra negativa; conferir regime atual, inclusive agravo interno nas hipóteses de precedentes qualificados e eventual agravo de instrumento nos demais capítulos, sem instruir apenas instrumento para toda negativa.
Entregue folha de interposição ao órgão competente e razões por capítulo, preliminares pertinentes, transcendência, admissibilidade, mérito e pedidos delimitados. Honorários não constituem pedido novo automático noRR; observar objeto devolvido.

CONTROLE FINAL: não invente fatos, transcrições, jurisprudência ou cumprimento de pressupostos. Indique [VERIFICAR] no que não estiver comprovado. Confira fonte oficial vigente e marcos temporais. Entregue análise objetiva, minuta e checklist; revisão profissional antes do protocolo.

## Dicas

Transcendência e incisoIV na negativa de prestação não podem faltar. Alegação na inicial não equivale a prequestionamento. Paradigma precisa ser legalmente apto; confiraIN 40 vigente por capítulo e preparo individualizado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 15 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
