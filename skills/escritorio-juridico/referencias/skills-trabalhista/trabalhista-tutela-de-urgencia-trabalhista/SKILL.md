---
name: "trabalhista-tutela-de-urgencia-trabalhista"
description: "Preparar tutela de urgência antecipada ou cautelar com probabilidade, perigo, reversibilidade e medida proporcional ao caso. Use quando: Quando houver urgência concreta e direito plausível, para formular medida adequada sem presumir bloqueio, reintegração ou benefício."
---

# 22 — Tutela de Urgência Trabalhista (Trabalhista)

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

Preparar tutela de urgência antecipada ou cautelar com probabilidade, perigo, reversibilidade e medida proporcional ao caso.

## Quando usar

Quando houver urgência concreta e direito plausível, para formular medida adequada sem presumir bloqueio, reintegração ou benefício.

## Prompt

Analise pedido principal, fase, documentos e risco. Fundamente probabilidade e perigo de dano ou risco ao resultado útil (CPC 300), distinguindo tutela antecipada de cautelar, ambas sujeitas aos requisitos gerais; art. 301 exemplifica medidas cautelares, não dispensa300.
Para cada medida associe fato comprovado, documento, direito e risco temporal. Ausência derenda pode ser relevante conforme contexto, sem exigir número dedependentes ou fórmula pronta; não invente alienações, prazos de benefícios ou unanimidade jurisprudencial.
Antecipada: examine300§3 e reversibilidade; caução pode ser exigida e dispensada à parte hipossuficiente nos termos§1. Liminar/justificação prévia e contraditório diferido exigem fundamento, não categoria única de perecimento. Analise responsabilidade do302 e proporcionalidade.
Bloqueio: em conhecimento, arresto/tutela cautelar exige fundamentos próprios, não execução antecipada só pelo crédito alegado; limite financeiro, sujeito correto e impenhorabilidade. Emexecução observe rito aplicável e854 quando compatível. Não pedir ofício genérico aoBancoCentral como única forma operacional deSISBAJUD.
Guias/obrigações: verifique elegibilidade material e procedimentos digitais atuais; prazo de 48 horas é pedido a justificar, não lei universal. Astreintes apenas em obrigação e condições compatíveis, sem multa diária automática em todo bloqueio/pagamento.
Reintegração exige estabilidade/nulidade concreta e período, não deriva isoladamente doart. 7I. CLT 659IX é transferência eX dirigente sindical. Pedidos de salários retroativos têm fundamentação e alcance próprios.
Impugnação: Súmula 414 TST distingue tutela anterior à sentença, em que pode caberMS pela falta de recurso próprio, e tutela na sentença impugnável porRO; superveniência de sentença pode afetar objeto doMS. Não assumirMS cabível para qualquer interlocutória.
Entregue pedido delimitado, provas, reversibilidade, contraditório, prazojustificado, medida alternativa e checklist. Verifique subsidiariedade769 e regras específicas dafase.

CONTROLE FINAL: não invente fatos, transcrições, jurisprudência ou cumprimento de pressupostos. Indique [VERIFICAR] no que não estiver comprovado. Confira fonte oficial vigente e marcos temporais. Entregue análise objetiva, minuta e checklist; revisão profissional antes do protocolo.

## Dicas

Ambas as modalidades exigemart. 300. Bloqueio cautelar não nasce só da alegação de crédito. Prazo48h e multa diária não são automáticos; elegibilidade dobenefício deve ser conferida.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 22 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
