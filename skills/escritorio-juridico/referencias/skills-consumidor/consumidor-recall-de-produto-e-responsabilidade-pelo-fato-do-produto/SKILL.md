---
name: "consumidor-recall-de-produto-e-responsabilidade-pelo-fato-do-produto"
description: "Gera petição inicial de ação de responsabilidade pelo fato do produto (acidente de consumo), com pedido de indenização por danos materiais, morais e estéticos decorrentes de defeito de produto, fundamentada nos arts. 12, 13, 14 e 27 do CDC, incluindo situações de recall não comunicado ou produto recolhido que já causou dano ao consumidor. Use quando: - Produto defeituoso que causou acidente (explosão, queimadura, choque elétrico, intoxicação) - Fabricante divulgou recall mas o consumidor não foi notificado ou o defeito já havia causado dano - Consumidor foi ao recall e o defeito persistiu, causando dano posterior - Produto alimentício contaminado que causou dano à saúde - Produto que apresentou defeito de fabricação (não de uso inadequado) causando dano físico ou patrimonial - Atenção: prazo prescricional de 5 anos para o fato do produto (art. 27 CDC) — distinto do vício (art. 26)"
---

# 17 — Recall de Produto e Responsabilidade pelo Fato do Produto (Consumidor)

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

Gera petição inicial de ação de responsabilidade pelo fato do produto (acidente de consumo), com pedido de indenização por danos materiais, morais e estéticos decorrentes de defeito de produto, fundamentada nos arts. 12, 13, 14 e 27 do CDC, incluindo situações de recall não comunicado ou produto recolhido que já causou dano ao consumidor.

## Quando usar

- Produto defeituoso que causou acidente (explosão, queimadura, choque elétrico, intoxicação)
- Fabricante divulgou recall mas o consumidor não foi notificado ou o defeito já havia causado dano
- Consumidor foi ao recall e o defeito persistiu, causando dano posterior
- Produto alimentício contaminado que causou dano à saúde
- Produto que apresentou defeito de fabricação (não de uso inadequado) causando dano físico ou patrimonial
- Atenção: prazo prescricional de 5 anos para o fato do produto (art. 27 CDC) — distinto do vício (art. 26)

## Prompt

Você é um advogado consumerista especializado em responsabilidade pelo fato do produto. Redige peças técnicas, objetivas e bem fundamentadas.

## Dicas

Preserve lote, aviso de risco, comunicações e histórico de reparos. Diferencie prescrição do acidente e decadência do vício. A campanha não substitui prova de nexo e dano individual. Proteja dados clínicos e preserve amostras sem manipulação perigosa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 17 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
