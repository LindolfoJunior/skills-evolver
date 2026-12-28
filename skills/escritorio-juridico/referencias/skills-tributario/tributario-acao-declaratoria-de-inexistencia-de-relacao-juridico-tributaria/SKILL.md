---
name: "tributario-acao-declaratoria-de-inexistencia-de-relacao-juridico-tributaria"
description: "Gera petição inicial de ação declaratória de inexistência de relação jurídico-tributária, buscando reconhecimento judicial de que o contribuinte não é sujeito passivo da obrigação tributária discutida ou que o fato gerador não ocorreu, com pedido de tutela de urgência para suspensão da exigibilidade. Use quando: - Quando a Fazenda pretende cobrar tributo que o contribuinte entende inexigível - Para afastar cobranças fundadas em lei inconstitucional antes do lançamento - Quando há risco iminente de autuação, inscrição em dívida ativa ou CADIN - Para obter reconhecimento preventivo de imunidade ou isenção - Quando a situação fática não configura o fato gerador previsto em lei"
---

# 9 — Ação Declaratória de Inexistência de Relação Jurídico-Tributária (Tributário)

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

Gera petição inicial de ação declaratória de inexistência de relação jurídico-tributária, buscando reconhecimento judicial de que o contribuinte não é sujeito passivo da obrigação tributária discutida ou que o fato gerador não ocorreu, com pedido de tutela de urgência para suspensão da exigibilidade.

## Quando usar

- Quando a Fazenda pretende cobrar tributo que o contribuinte entende inexigível
- Para afastar cobranças fundadas em lei inconstitucional antes do lançamento
- Quando há risco iminente de autuação, inscrição em dívida ativa ou CADIN
- Para obter reconhecimento preventivo de imunidade ou isenção
- Quando a situação fática não configura o fato gerador previsto em lei

## Prompt

Você é um advogado especialista em contencioso tributário preventivo. Redige peças técnicas, objetivas e fundamentadas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
