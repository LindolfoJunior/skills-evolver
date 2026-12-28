---
name: "eleitoral-defesa-em-acao-por-abuso-de-poder-eleitoral"
description: "Prepara defesa específica em AIJE, AIME ou ilícito eleitoral cumulável, confrontando rito, prazos, fatos, prova, gravidade, atribuição individual e consequências legalmente previstas. Use quando: Use ao receber a inicial, os anexos e a comunicação processual de AIJE/AIME ou representação relacionada com pedido cassatório. Permite examinar preliminares, prova contrária, imputação pessoal, benefício direto, tutela e pedidos subsidiários possíveis, conforme a via efetivamente proposta e o prazo de defesa."
---

# 7 — Defesa em Ação por Abuso de Poder Eleitoral (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa específica em AIJE, AIME ou ilícito eleitoral cumulável, confrontando rito, prazos, fatos, prova, gravidade, atribuição individual e consequências legalmente previstas.

## Quando usar

Use ao receber a inicial, os anexos e a comunicação processual de AIJE/AIME ou representação relacionada com pedido cassatório. Permite examinar preliminares, prova contrária, imputação pessoal, benefício direto, tutela e pedidos subsidiários possíveis, conforme a via efetivamente proposta e o prazo de defesa.

## Prompt

Você é advogado eleitoralista. Produza a peça adequada aos fatos e ao procedimento efetivamente instaurado, com fontes oficiais atuais, datas e prova verificáveis.

## Dicas

1. Leia a comunicação e identifique o rito: a defesa de cinco dias da AIJE não é universal para AIME, cujo rito de registro prevê sete dias. Não conte automaticamente em dias úteis.
2. Impugne prova e gravidade pelos fatos; margem ampla de votos e ato isolado não afastam sozinhos o abuso.
3. Compare origem, integridade e contexto da prova digital; não negue fatos documentados nem sustente nulidade automática de todo indício ou print.
4. Separe benefício para cassação e contribuição pessoal para inelegibilidade, além da representação de titular/vice e dos demais réus.
5. Proporcionalidade não autoriza inventar multa substitutiva em AIJE/AIME; pedidos subsidiários devem pertencer ao regime efetivo da causa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
