---
name: "aeronautico-acao-de-cobranca-de-milhas-e-pontos-cancelamento-expiracao-indevida"
description: "Prepara minuta de ação sobre não creditamento, bloqueio, cancelamento ou expiração alegadamente indevida de milhas e pontos, com exame do regulamento aplicável, origem do saldo, informação, prova e responsabilidade de cada fornecedor. Distingue tutela específica e eventual conversão em perdas e danos, sem presumir invalidade de todo prazo de validade, livre transferência ou dano moral. Use quando: - Há prova de saldo não creditado, bloqueado ou cancelado em possível desacordo com oferta, regulamento ou dever de informação. - A alteração de regras teria atingido pontos já acumulados, exigindo comparação das versões, transição e efeitos concretos. - O encerramento do programa ou da conta inviabilizou resgate que o participante alega ter direito a realizar. - A expiração é contestada por falha de informação ou aplicação incorreta da validade; o simples vencimento não basta para afirmar i..."
---

# 9 — Ação de Cobrança de Milhas e Pontos (Cancelamento/Expiração Indevida) (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara minuta de ação sobre não creditamento, bloqueio, cancelamento ou expiração alegadamente indevida de milhas e pontos, com exame do regulamento aplicável, origem do saldo, informação, prova e responsabilidade de cada fornecedor. Distingue tutela específica e eventual conversão em perdas e danos, sem presumir invalidade de todo prazo de validade, livre transferência ou dano moral.

## Quando usar

- Há prova de saldo não creditado, bloqueado ou cancelado em possível desacordo com oferta, regulamento ou dever de informação.
- A alteração de regras teria atingido pontos já acumulados, exigindo comparação das versões, transição e efeitos concretos.
- O encerramento do programa ou da conta inviabilizou resgate que o participante alega ter direito a realizar.
- A expiração é contestada por falha de informação ou aplicação incorreta da validade; o simples vencimento não basta para afirmar ilicitude.
- Há recusa de transferência ou resgate cuja licitude depende das regras e da operação efetiva; não presumir autorização de comércio ou transmissão irrestrita de pontos.

## Prompt

```
Você é advogado com atuação em Direito do Consumidor e contratos de programas de fidelidade. Prepare minuta de ação adequada à pretensão comprovada de creditamento, restabelecimento, desbloqueio ou reparação por milhas e pontos. Preserve o Framework P.A.C.E.F e os dados fornecidos, sem concluir previamente que a empresa praticou ilícito.

## Dicas

- Preserve extratos e as versões do regulamento, campanhas, compras, transferências e avisos relativos ao saldo discutido; não forneça senha da conta.
- Compare validade original e alteração efetiva: expiração, intransferibilidade ou comunicação eletrônica não são sempre válidas nem sempre abusivas por categoria.
- Peça resultado útil e exequível; restabelecimento e equivalente em dinheiro do mesmo saldo não se somam automaticamente. Urgência e astreintes exigem fundamentação e proporcionalidade.
- Justifique a valoração com dados históricos comparáveis, abatendo parcelas já usadas ou restituídas; um preço atual no site não é conversão obrigatória.
- Prescrição depende da pretensão e termo inicial, inclusive regras contratuais do CC; não limite tudo a três ou cinco anos. JEC usa salários mínimos e requisitos legais, sem promessa de êxito ou dano moral.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
