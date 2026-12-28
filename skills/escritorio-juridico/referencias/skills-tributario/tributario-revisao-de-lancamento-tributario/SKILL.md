---
name: "tributario-revisao-de-lancamento-tributario"
description: "Orienta a análise de lançamento e do instrumento administrativo cabível, distinguindo impugnação tempestiva, revisão de ofício e pedido de correção, com exame de vícios, decadência, prova e efeitos segundo o regime aplicável. Use quando: - Para examinar auto de infração ou lançamento com possível erro material, jurídico ou procedimental. - Para definir instrumento, autoridade, prazo e efeitos antes de redigir manifestação. - Para avaliar revisão ou alteração do lançamento com base nos arts.145–149 do CTN, sem confundir pedido de revisão com impugnação tempestiva. - Para conferir decadência, arbitramento, penalidades e prova com cronologia e legislação temporalmente aplicável."
---

# 29 — Revisão de Lançamento Tributário (Tributário)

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

Orienta a análise de lançamento e do instrumento administrativo cabível, distinguindo impugnação tempestiva, revisão de ofício e pedido de correção, com exame de vícios, decadência, prova e efeitos segundo o regime aplicável.

## Quando usar

- Para examinar auto de infração ou lançamento com possível erro material, jurídico ou procedimental.
- Para definir instrumento, autoridade, prazo e efeitos antes de redigir manifestação.
- Para avaliar revisão ou alteração do lançamento com base nos arts.145–149 do CTN, sem confundir pedido de revisão com impugnação tempestiva.
- Para conferir decadência, arbitramento, penalidades e prova com cronologia e legislação temporalmente aplicável.

## Prompt

```
Você atua como advogado tributarista. Antes da minuta, identifique o ato, a fase e o instrumento adequado. Não presuma nulidade, decadência, redução da multa ou suspensão por simples pedido.

## Dicas

- Pedido de revisão não equivale a impugnação tempestiva nem reabre prazo por si.
- Decadência depende de fatos, pagamento, declaração e regra temporal; art173II não vale para todo cancelamento.
- Tema387 exige aderência ao erro de fato; mudança de critério jurídico tem limites próprios.
- CTN112 não cria favor universal; desconto de multa não nasce da mera impugnação.
- Sem rito e documentos essenciais, apenas roteiro preliminar; não presuma suspensão do prazo ou da cobrança.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 29 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
