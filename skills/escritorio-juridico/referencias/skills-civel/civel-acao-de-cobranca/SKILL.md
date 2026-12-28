---
name: "civel-acao-de-cobranca"
description: "Gera petição inicial de ação de cobrança de dívida líquida, certa e exigível, com fundamento nos arts. 319 a 321 do CPC/2015 e nos arts. 389, 394, 395, 397, 402 e 406 do CC/2002, incluindo juros moratórios, correção monetária, multa contratual e honorários advocatícios. Use quando: - Para cobrar dívida decorrente de contrato (empréstimo, prestação de serviços, compra e venda, locação) - Quando a dívida é certa (valor definido) e exigível (vencida) - Quando adequada a cognição para reconhecer/exigir a obrigação; havendo título executivo, comparar execução e opção pelo conhecimento permitida pelo art. 785 CPC - Quando não há como usar monitória (ausência de prova escrita — skill 25) - Para cobrar honorários advocatícios e outras obrigações de pagar"
---

# 21 — Ação de Cobrança (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera petição inicial de ação de cobrança de dívida líquida, certa e exigível, com fundamento nos arts. 319 a 321 do CPC/2015 e nos arts. 389, 394, 395, 397, 402 e 406 do CC/2002, incluindo juros moratórios, correção monetária, multa contratual e honorários advocatícios.

## Quando usar

- Para cobrar dívida decorrente de contrato (empréstimo, prestação de serviços, compra e venda, locação)
- Quando a dívida é certa (valor definido) e exigível (vencida)
- Quando adequada a cognição para reconhecer/exigir a obrigação; havendo título executivo, comparar execução e opção pelo conhecimento permitida pelo art. 785 CPC
- Quando não há como usar monitória (ausência de prova escrita — skill 25)
- Para cobrar honorários advocatícios e outras obrigações de pagar

## Prompt

Você é um advogado civilista especialista em direito das obrigações. Redige ações de cobrança objetivas, com fundamentação sólida no CC/2002 e CPC/2015, demonstrando com clareza a origem da dívida, o inadimplemento e os valores devidos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 21 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
