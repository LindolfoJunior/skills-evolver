---
name: "tributario-impugnacao-de-auto-de-infracao"
description: "Gera peça de impugnação administrativa de auto de infração tributário federal (RFB/CARF), estadual ou municipal, com arguição de nulidades formais, defesa de mérito, impugnação de multa e pedido de cancelamento ou redução do crédito tributário lançado. Use quando: - Após lavratura de auto de infração pela Receita Federal, SEFAZ ou Prefeitura - Para exercer o contraditório administrativo antes da inscrição em dívida ativa - Quando há vícios formais no auto (falta de fundamentação, cerceamento de defesa) - Para contestar a base de cálculo, alíquota ou sujeição passiva - Para impugnar a multa de ofício (percentual e espécie conforme lei e época aplicáveis) e os juros SELIC aplicados"
---

# 17 — Impugnação de Auto de Infração (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera peça de impugnação administrativa de auto de infração tributário federal (RFB/CARF), estadual ou municipal, com arguição de nulidades formais, defesa de mérito, impugnação de multa e pedido de cancelamento ou redução do crédito tributário lançado.

## Quando usar

- Após lavratura de auto de infração pela Receita Federal, SEFAZ ou Prefeitura
- Para exercer o contraditório administrativo antes da inscrição em dívida ativa
- Quando há vícios formais no auto (falta de fundamentação, cerceamento de defesa)
- Para contestar a base de cálculo, alíquota ou sujeição passiva
- Para impugnar a multa de ofício (percentual e espécie conforme lei e época aplicáveis) e os juros SELIC aplicados

## Prompt

Você é um advogado especialista em processo administrativo tributário. Redige peças técnicas, objetivas e fundamentadas na legislação vigente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 17 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
