---
name: "tributario-regime-especial-de-tributacao"
description: "Roteiro de viabilidade de regime especial estadual ou municipal, distinguindo simplificação operacional de benefício fiscal material e condicionando eventual pedido à norma local, competência e regras temporais aplicáveis. Use quando: - Para investigar regime operacional ou cumprimento diferenciado de obrigações admitido pela legislação competente. - Para avaliar pedido que envolva ICMS ou ISS, identificando separadamente eventual incentivo ou redução de carga e seus requisitos. - Para operações em mais de uma jurisdição, sem presumir que ato de um ente unifica obrigações de outros. - Apenas como roteiro preliminar enquanto faltarem legislação local, ato autorizador, procedimento e evidências essenciais."
---

# 28 — Regime Especial de Tributação (Tributário)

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

Roteiro de viabilidade de regime especial estadual ou municipal, distinguindo simplificação operacional de benefício fiscal material e condicionando eventual pedido à norma local, competência e regras temporais aplicáveis.

## Quando usar

- Para investigar regime operacional ou cumprimento diferenciado de obrigações admitido pela legislação competente.
- Para avaliar pedido que envolva ICMS ou ISS, identificando separadamente eventual incentivo ou redução de carga e seus requisitos.
- Para operações em mais de uma jurisdição, sem presumir que ato de um ente unifica obrigações de outros.
- Apenas como roteiro preliminar enquanto faltarem legislação local, ato autorizador, procedimento e evidências essenciais.

## Prompt

```
Você atua como advogado tributarista. Primeiro examine viabilidade; não transforme conveniência operacional em direito a benefício. Produza minuta somente após confirmar fundamento e procedimento oficiais aplicáveis.

## Dicas

- Simplificação operacional e redução de carga não são sinônimos; examine efeitos e base legal.
- Não transplante regime de outra empresa ou jurisdição; validade depende de requisitos próprios.
- Confira norma local, convênio/ato e transição antes de propor benefício, prazo ou renovação.
- Não ofereça garantia ou acesso a dados como contrapartida automática.
- Sem fonte essencial, apenas roteiro preliminar, não peça pronta nem suspensão das obrigações atuais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 28 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
