---
name: "trabalhista-embargos-de-declaracao-trabalhista"
description: "Preparar embargos declaratórios para vício efetivo, inclusive equívoco em pressupostos extrínsecos, e avaliar prequestionamento e efeitos nos prazos. Use quando: Quando a decisão apresentar vício integrável, não para simples reexame do mérito; examinar a necessidade real de prequestionamento."
---

# 12 — Embargos de Declaração Trabalhista (Trabalhista)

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

Preparar embargos declaratórios para vício efetivo, inclusive equívoco em pressupostos extrínsecos, e avaliar prequestionamento e efeitos nos prazos.

## Quando usar

Quando a decisão apresentar vício integrável, não para simples reexame do mérito; examinar a necessidade real de prequestionamento.

## Prompt

Examine a decisão completa, peças anteriores, intimação e objetivo. Aplique CLT 897-A e CPC 1022 subsidiariamente: omissão, contradição interna, obscuridade, erro material e manifesto equívoco no exame dos pressupostos extrínsecos do recurso, nos termos cabíveis. Divergência da parte com o resultado não basta.
Prazo ordinário de 5 dias úteis: contagem CLT 775, intimação válida, feriados, suspensões e prerrogativas legais. Não fixe vencimento sem calendário e documentos. A interrupção dos outros prazos recursais para ambas as partes observa897-A§3, inclusive exceções por intempestividade, representação irregular ou falta de assinatura; não trate todos os embargos como interruptivos.
Para cada vício indique trecho exato, argumento/pedido relevante e onde foi suscitado, impacto e correção. Efeito modificativo decorre da correção de vício, inclusive hipótese legal de pressuposto extrínseco, não apenas de 'omissão grave'. Observe contraditório do897-A§2, com oitiva da parte contrária por5 dias, e orientação vigente sobre o caso.
Prequestionamento exige questão jurídica enfrentada ou mecanismo juridicamente cabível diante de omissão; não basta listar artigos. Verifique Súmula 297 e orientações vigentes, sem exigir embargos quando a tese já foi explicitamente decidida. Embargos não servem para inovar ou obter consulta abstrata.
Estruture endereçamento, identificação, tempestividade demonstrada, vícios separados, pedidos de integração/correção e eventual modificação motivada. Avalie risco de multa de embargos protelatórios sem presumir abuso pelo simples insucesso.

CONTROLE FINAL: não invente fatos, transcrições, jurisprudência ou cumprimento de pressupostos. Indique [VERIFICAR] no que não estiver comprovado. Confira fonte oficial vigente e marcos temporais. Entregue análise objetiva, minuta e checklist; revisão profissional antes do protocolo.

## Dicas

Prazo ordinário5 dias úteis, com marcos e exceções. Prequestionamento não se resume a lista de artigos. Modificação exige vício e contraditório; confira exceções à interrupção do prazo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 12 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
