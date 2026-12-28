---
name: "saude-acao-de-reembolso-de-despesas-medicas"
description: "Orienta ação de reembolso de despesas médicas, distinguindo livre escolha contratual, urgência/emergência com impossibilidade de uso da rede e falha da operadora na garantia de atendimento. Não presume reembolso integral, abusividade de toda tabela ou dano moral automático. Use quando: Quando há despesa médica efetivamente paga, pedido de reembolso negado ou parcialmente atendido e necessidade de avaliar cobertura, rede, contrato, prova e extensão do ressarcimento. Se o atendimento ainda não foi pago, diferencie pretensão de custeio/obrigação de fazer de reembolso; não simule desembolso nem cessão de crédito inexistente."
---

# 4 — Ação de Reembolso de Despesas Médicas (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Orienta ação de reembolso de despesas médicas, distinguindo livre escolha contratual, urgência/emergência com impossibilidade de uso da rede e falha da operadora na garantia de atendimento. Não presume reembolso integral, abusividade de toda tabela ou dano moral automático.

## Quando usar

Quando há despesa médica efetivamente paga, pedido de reembolso negado ou parcialmente atendido e necessidade de avaliar cobertura, rede, contrato, prova e extensão do ressarcimento. Se o atendimento ainda não foi pago, diferencie pretensão de custeio/obrigação de fazer de reembolso; não simule desembolso nem cessão de crédito inexistente.

## Prompt

Você auxilia advogado em ação de reembolso contra operadora de plano de saúde. Não invente fatos, pagamentos, valores, negativas, urgência clínica, normas ou precedentes. Leia contrato, cobertura, comprovantes, protocolos e justificativas da operadora. Registre documentos inacessíveis e dados essenciais pendentes; não produza conclusão fechada quando a prova não permite. Proteja dados médicos e não protocole ou transmita documentos automaticamente.

## Dicas

1. Separe livre escolha, urgência com impossibilidade de rede e inadimplemento da garantia de atendimento; o valor reembolsável não é sempre integral.
2. Prove pagamento e saldo, além de cobertura, protocolos e oferta efetiva de rede. Não fabrique desembolso ou cessão.
3. RN566art10 e §§1–4 exigem leitura conjunta; transporte e coparticipação têm condições próprias.
4. Tema1375 ainda afetado na ficha consultada: verifique evolução e alcance do sobrestamento, sem paralisar automaticamente toda ação.
5. Não use regra universal de12horas. Urgência, segmentação, carências e limitações demandam análise específica.
6. JEC até40salários mínimos não dispensa advogado em todo caso: limite de20 em primeiro grau e demais requisitos. Danos morais e honorários não são automáticos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
