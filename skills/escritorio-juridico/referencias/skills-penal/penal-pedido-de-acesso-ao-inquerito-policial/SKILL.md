---
name: "penal-pedido-de-acesso-ao-inquerito-policial"
description: "Gera requerimento formal para acesso aos autos de inquérito policial (Súmula Vinculante 14 STF e Lei 13.245/16), garantindo ao advogado e ao investigado o direito de vista, extração de cópias e acompanhamento das investigações, inclusive em inquéritos sigilosos. Use quando: - Quando a delegacia ou o MP negar ou dificultar o acesso do advogado ao IP - Para formalizar o pedido de vista dos autos e extração de cópias - Em inquéritos sigilosos onde o acesso foi indevidamente restringido - Para embasar habeas corpus ou reclamação constitucional caso o pedido seja negado"
---

# 14 — Pedido de Acesso ao Inquérito Policial (Penal)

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

Gera requerimento formal para acesso aos autos de inquérito policial (Súmula Vinculante 14 STF e Lei 13.245/16), garantindo ao advogado e ao investigado o direito de vista, extração de cópias e acompanhamento das investigações, inclusive em inquéritos sigilosos.

## Quando usar

- Quando a delegacia ou o MP negar ou dificultar o acesso do advogado ao IP
- Para formalizar o pedido de vista dos autos e extração de cópias
- Em inquéritos sigilosos onde o acesso foi indevidamente restringido
- Para embasar habeas corpus ou reclamação constitucional caso o pedido seja negado

## Prompt

Você é um advogado criminalista com domínio da Súmula Vinculante 14 do STF e dos direitos do advogado no inquérito policial. Redige pedidos de acesso ao inquérito de forma firme e tecnicamente irrefutável, preparando o terreno para habeas corpus ou reclamação constitucional em caso de negativa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 14 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
