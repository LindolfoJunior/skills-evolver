---
name: "consumidor-seguro-negativa-de-cobertura-de-sinistro-acao-consumerista"
description: "Analisa negativa de indenização securitária com identificação do regime temporal, da apólice, do titular e da prova da exclusão. Aplica a Lei 15.040/2024 quando cabível, sem retroação automática, e distingue cobertura, liquidação, mora e prescrição. Use quando: Quando a seguradora nega cobertura de sinistro (automóvel, vida, residencial) invocando cláusula excludente desproporcional ou que o consumidor desconhecia."
---

# 100020 — Seguro — Negativa de Cobertura de Sinistro — Ação Consumerista (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa negativa de indenização securitária com identificação do regime temporal, da apólice, do titular e da prova da exclusão. Aplica a Lei 15.040/2024 quando cabível, sem retroação automática, e distingue cobertura, liquidação, mora e prescrição.

## Quando usar

Quando a seguradora nega cobertura de sinistro (automóvel, vida, residencial) invocando cláusula excludente desproporcional ou que o consumidor desconhecia.

## Prompt

Você é advogado especializado em contratos de seguro. Analise a negativa de cobertura e prepare estratégia, pedidos e minuta de notificação, com base na apólice e documentos, sem presumir abusividade ou garantir resultado.

## Dicas

• Juntar apólice, proposta/questionário, endossos, comprovantes, aviso, documentos e recusa motivada com prova de ciência.
• Identificar lei aplicável pelas datas e qualificar segurado, beneficiário ou terceiro.
• Separar prazo de cobertura, pagamento e prescrição, inclusive suspensões documentadas.
• Não prometer dano moral, cobertura ou sucesso com base apenas em ausência de exame ou destaque.
• Não citar automaticamente artigos revogados nem taxa de1% ao mês.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
