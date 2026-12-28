---
name: "ambiental-licenciamento-ambiental-recurso-e-impugnacao"
description: "Elabora recurso ou pedido de revisão em licenciamento ambiental, distinguindo indeferimento, condicionantes, alteração, suspensão e cancelamento. Aplica o regime atual da Lei 15.190/2025, a transição e a LC 140/2011, com prova técnica e procedimento do ente competente. Use quando: - Diante de decisão administrativa sobre licença ou condicionante, com ciência e prazo identificados. - Para questionar exigência tecnicamente impertinente ou ilegal, com exame do estudo e do termo de referência. - Para revisar efeitos de alteração, suspensão ou cancelamento de licença. - Para avaliar renovação e eventual demora do órgão, sem presumir licença tácita nem prorrogação de pedido tardio."
---

# 3 — Licenciamento Ambiental — Recurso e Impugnação (Ambiental)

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

Elabora recurso ou pedido de revisão em licenciamento ambiental, distinguindo indeferimento, condicionantes, alteração, suspensão e cancelamento. Aplica o regime atual da Lei 15.190/2025, a transição e a LC 140/2011, com prova técnica e procedimento do ente competente.

## Quando usar

- Diante de decisão administrativa sobre licença ou condicionante, com ciência e prazo identificados.
- Para questionar exigência tecnicamente impertinente ou ilegal, com exame do estudo e do termo de referência.
- Para revisar efeitos de alteração, suspensão ou cancelamento de licença.
- Para avaliar renovação e eventual demora do órgão, sem presumir licença tácita nem prorrogação de pedido tardio.

## Prompt

Você é advogado(a) ambientalista responsável por preparar recurso ou revisão de ato de licenciamento ambiental.

## Dicas

1. Distinga recurso geral e revisão de condicionantes: os arts. 14 e 16 da Lei 15.190/2025 têm regras próprias.
2. Não use o anexo da Conama 237 como lista automática de EIA nem art. 8º como regra do estudo.
3. Requerimento de renovação antecedente em cento e vinte dias tem regime distinto de pedido após vencimento.
4. O silêncio não emite licença; avalie prazo, complementações e atuação supletiva.
5. Compare exigência e impacto com prova técnica, sem presumir direito adquirido a poluir ou supressão de toda condicionante sem texto legal literal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
