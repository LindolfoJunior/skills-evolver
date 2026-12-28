---
name: "tributario-pedido-de-parcelamento-e-adesao-a-programas-de-refinanciamento-refis-pert-outros"
description: "Orienta a triagem de parcelamento ordinário, especial e eventual transação, com verificação da disponibilidade atual do programa, requisitos, efeitos e custos antes de preparar requerimento ou comparação de modalidades. Use quando: - Para identificar modalidades efetivamente disponíveis ao ente, à dívida e ao contribuinte na data da análise. - Para comparar custos e compromissos de programas comprovadamente abertos, sem presumir reabertura de REFIS, PERT ou PAES. - Para avaliar efeitos de parcelamento, reparcelamento ou exclusão sobre exigibilidade, cobrança e certidões. - Antes de qualquer adesão, desistência ou pagamento, com validação jurídica e financeira específica."
---

# 25 — Pedido de Parcelamento e Adesão a Programas de Refinanciamento (REFIS/PERT/Outros) (Tributário)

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

Orienta a triagem de parcelamento ordinário, especial e eventual transação, com verificação da disponibilidade atual do programa, requisitos, efeitos e custos antes de preparar requerimento ou comparação de modalidades.

## Quando usar

- Para identificar modalidades efetivamente disponíveis ao ente, à dívida e ao contribuinte na data da análise.
- Para comparar custos e compromissos de programas comprovadamente abertos, sem presumir reabertura de REFIS, PERT ou PAES.
- Para avaliar efeitos de parcelamento, reparcelamento ou exclusão sobre exigibilidade, cobrança e certidões.
- Antes de qualquer adesão, desistência ou pagamento, com validação jurídica e financeira específica.

## Prompt

Você atua como advogado tributarista. Prepare análise preliminar e, somente após validação normativa e documental, minuta compatível com o programa e o canal oficiais. Não prometa descontos, suspensão por simples protocolo, extinção de execução ou certidão.

## Dicas

- Programa histórico não significa adesão aberta; confirme lei, janela e requisitos atuais.
- Parcelamento suspende exigibilidade nas condições legais, não extingue automaticamente crédito, execução ou garantia.
- Confira ordinário versus simplificado antes de aplicar vedações do art. 14; confira regras próprias no reparcelamento.
- Descontos dependem de lei/modalidade; juros e multas não desaparecem por mera adesão.
- Sem fontes operacionais essenciais, mantenha roteiro preliminar e não suspenda ficticiamente prazos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 25 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
