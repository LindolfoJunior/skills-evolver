---
name: "tributario-formulacao-de-consulta-tributaria"
description: "Gera petição de consulta tributária formal à Receita Federal do Brasil (COSIT), SEFAZ estadual ou Secretaria Municipal de Fazenda, apresentando situação de fato concreta e dúvida legítima sobre a interpretação da legislação tributária aplicável, com análise dos requisitos de eficácia e dos efeitos específicos previstos na legislação do ente competente, sem prometer suspensão geral da exigibilidade. Use quando: - Quando há dúvida genuína sobre a interpretação de norma tributária aplicável ao negócio - Para obter posição oficial da Fazenda antes de tomar decisão negocial relevante - Para obter os efeitos legalmente previstos de consulta eficaz, observados momento de apresentação, matéria, exceções e limites, sem usar a consulta como suspensão genérica do crédito - Quando há lacuna normativa ou conflito entre normas aplicáveis - Para planejamento tributário seguro com respaldo da autorid..."
---

# 24 — Formulação de Consulta Tributária (Tributário)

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

Gera petição de consulta tributária formal à Receita Federal do Brasil (COSIT), SEFAZ estadual ou Secretaria Municipal de Fazenda, apresentando situação de fato concreta e dúvida legítima sobre a interpretação da legislação tributária aplicável, com análise dos requisitos de eficácia e dos efeitos específicos previstos na legislação do ente competente, sem prometer suspensão geral da exigibilidade.

## Quando usar

- Quando há dúvida genuína sobre a interpretação de norma tributária aplicável ao negócio
- Para obter posição oficial da Fazenda antes de tomar decisão negocial relevante
- Para obter os efeitos legalmente previstos de consulta eficaz, observados momento de apresentação, matéria, exceções e limites, sem usar a consulta como suspensão genérica do crédito
- Quando há lacuna normativa ou conflito entre normas aplicáveis
- Para planejamento tributário seguro com respaldo da autoridade fazendária

## Prompt

Você é um advogado especialista em processo administrativo tributário e consultas à Fazenda Pública. Redige peças técnicas, objetivas e fundamentadas na legislação vigente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 24 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
