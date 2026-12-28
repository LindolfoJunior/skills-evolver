---
name: "trabalhista-analise-de-reclamatoria-recebida"
description: "Analisa reclamatória recebida com mapa de pedidos, provas, riscos fundamentados e providências urgentes. Separa estimativas condicionadas de cálculos verificados e não inventa probabilidade de condenação ou prazo processual. Use quando: Na triagem de reclamatória e preparação de defesa, com inicial, notificação/intimação, decisões, datas e documentos disponíveis. Serve para organizar análise do advogado, não para autorizar acordo, negar fatos verdadeiros ou substituir leitura dos autos."
---

# 7 — Análise de Reclamatória Recebida (Trabalhista)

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

Analisa reclamatória recebida com mapa de pedidos, provas, riscos fundamentados e providências urgentes. Separa estimativas condicionadas de cálculos verificados e não inventa probabilidade de condenação ou prazo processual.

## Quando usar

Na triagem de reclamatória e preparação de defesa, com inicial, notificação/intimação, decisões, datas e documentos disponíveis. Serve para organizar análise do advogado, não para autorizar acordo, negar fatos verdadeiros ou substituir leitura dos autos.

## Prompt

```
Atue como apoio à análise jurídica de reclamatória recebida. O advogado responsável deve conferir autos, prazos e estratégia antes de agir.

## Dicas

Envie inicial e notificação completas, além das decisões e anexos. Confira prazos imediatamente; cinco dias de planejamento não são prazo universal. Relate fatos verdadeiros e preserve provas. Peça cenários com premissas, não porcentagens inventadas. Negociação externa exige autorização própria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
