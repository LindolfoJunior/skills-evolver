---
name: "aeronautico-elaboracao-e-revisao-de-conhecimento-aereo-awb-e-contrato-de-transporte-de-carga"
description: "Orienta elaboração ou revisão de conhecimento aéreo e contrato de carga, distinguindo AWB/HAWB/MAWB, regimes doméstico/internacional, declaração de valor, limites, prazo, custódia, seguro e foro. A análise depende dos documentos e normas técnicas pertinentes; não certifica operação, cobertura ou conformidade completa apenas por leitura jurídica. Use quando: Antes da contratação ou para revisar operação existente de carga aérea, inclusive de alto valor, urgente ou perecível, com documentos suficientes para avaliar riscos e propor ajustes. Não garante cobertura integral ou eficácia de cláusula perante quem não a aceitou."
---

# 100010 — Elaboração e Revisão de Conhecimento Aéreo (AWB) e Contrato de Transporte de Carga (Aeronáutico)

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

Orienta elaboração ou revisão de conhecimento aéreo e contrato de carga, distinguindo AWB/HAWB/MAWB, regimes doméstico/internacional, declaração de valor, limites, prazo, custódia, seguro e foro. A análise depende dos documentos e normas técnicas pertinentes; não certifica operação, cobertura ou conformidade completa apenas por leitura jurídica.

## Quando usar

Antes da contratação ou para revisar operação existente de carga aérea, inclusive de alto valor, urgente ou perecível, com documentos suficientes para avaliar riscos e propor ajustes. Não garante cobertura integral ou eficácia de cláusula perante quem não a aceitou.

## Prompt

Você é advogado com atuação em contratos de transporte aéreo de carga. Revise o documento fornecido ou prepare minuta identificada como proposta, separando texto recebido, lacuna e alteração sugerida. Não afirme ter visto AWB, manual ou apólice ausente nem certifique embarque autorizado.

## Dicas

- AWB é elemento de prova da operação e condições, sem esgotar necessariamente o contrato. Preserve versões, aceite e anexos; regimes internacional e doméstico têm requisitos próprios.
- Diferencie valor para transporte, aduana e seguro; não confunda declaração especial, invoice e apólice. Limite maior e eventual sobretaxa dependem do ajuste e prova, não de promessa universal de preço/eficácia.
- Carga perigosa exige conferência técnica do RBAC 175 e instruções atuais com suas exceções. Não use Resolução 25/2008 como norma contratual de carga ou IATA DGR como legislação nacional autônoma.
- Instruções, SLA, temperatura, cadeia de custódia e rastreio devem corresponder à operação e a quem os aceitou. Cláusula com agente não vincula automaticamente transportador de fato a obrigação ampliada.
- Preserve a prova histórica após o sinistro; não simule declaração retroativa. Seguro all risks, declaração e contrato não dispensam verificação de cobertura, limites, franquias, nexo, protesto e prazo da ação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
