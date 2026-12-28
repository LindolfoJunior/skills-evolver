---
name: "saude-obrigacao-de-fazer-plano-de-saude"
description: "Orienta petição de obrigação de fazer contra operadora de plano de saúde, com exame de cobertura, prova técnica, urgência concreta e pedidos individualizados. Diferencia rol vigente e cobertura extrarrol conforme ADI 7265, negativa e demora, reembolso e dano moral, sem prometer autorização ou indenização. Use quando: Para negativa, omissão ou demora de operadora na cobertura de atendimento contratado, após identificar contrato, segmentação, rede, prescrição e motivo da recusa. Não substituir por este roteiro ações de fornecimento pelo SUS, regulação da Anvisa, responsabilidade por erro médico ou regimes especiais sem pesquisa própria."
---

# 1 — Obrigação de Fazer — Plano de Saúde (Saúde)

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

Orienta petição de obrigação de fazer contra operadora de plano de saúde, com exame de cobertura, prova técnica, urgência concreta e pedidos individualizados. Diferencia rol vigente e cobertura extrarrol conforme ADI 7265, negativa e demora, reembolso e dano moral, sem prometer autorização ou indenização.

## Quando usar

Para negativa, omissão ou demora de operadora na cobertura de atendimento contratado, após identificar contrato, segmentação, rede, prescrição e motivo da recusa. Não substituir por este roteiro ações de fornecimento pelo SUS, regulação da Anvisa, responsabilidade por erro médico ou regimes especiais sem pesquisa própria.

## Prompt

Você auxilia advogado na preparação de ação de obrigação de fazer contra operadora de plano de saúde. Não invente fatos, prescrição, fontes ou números. Separe fato documentado, alegação e lacuna. Se faltar elemento essencial, identifique a pendência para revisão, sem afirmar que a peça está pronta para protocolo. Não dê orientação médica nem altere tratamento. Minimize exposição de dados de saúde; avalie sigilo e documentos restritos.

## Dicas

1. Reúna contrato, prescrição fundamentada, negativa e protocolos; não presuma urgência ou cobertura somente pelo diagnóstico.
2. Confira rol e DUT vigentes e o regime do contrato; autogestão exige a ressalva da Súmula608.
3. Extrarrol requer todos os controles da ADI7265, incluindo prova técnica e exame do estado da avaliação pela ANS.
4. Resposta conclusiva e efetivo atendimento têm prazos distintos; confira RN623 e RN566, sem aguardar burocracia diante de emergência real.
5. Não prometa dano moral automático: individualize lesão relevante segundo Tema1365 e confira a controvérsia1467 sobre demora.
6. Reembolso, multa, juros e honorários dependem da hipótese e do rito; não use tabela universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
