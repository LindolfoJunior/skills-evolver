---
name: "consumidor-banco-tarifas-indevidas-e-juros-abusivos"
description: "Análise e minuta revisional bancária com individualização das cobranças, prova e cálculo, exame de normas por modalidade e época, e restituição/compensação apenas quando cabíveis, sem taxa máxima ou dobro automáticos. Use quando: - Cobrança de tarifas não contratadas ou vedadas pela regulação do BACEN - Taxa de juros remuneratórios ou moratórios acima do contratado ou desproporcional ao mercado - Capitalização de juros sem autorização legal expressa (juros compostos — anatocismo) - Comissão de permanência cumulada com outros encargos (Súmula 472/STJ) - Cobrança de seguro prestamista por canal único (venda casada — art. 39, I, CDC) - Revisão de contrato de financiamento, empréstimo pessoal, cartão de crédito ou cheque especial"
---

# 15 — Banco — Tarifas Indevidas e Juros Abusivos (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise e minuta revisional bancária com individualização das cobranças, prova e cálculo, exame de normas por modalidade e época, e restituição/compensação apenas quando cabíveis, sem taxa máxima ou dobro automáticos.

## Quando usar

- Cobrança de tarifas não contratadas ou vedadas pela regulação do BACEN
- Taxa de juros remuneratórios ou moratórios acima do contratado ou desproporcional ao mercado
- Capitalização de juros sem autorização legal expressa (juros compostos — anatocismo)
- Comissão de permanência cumulada com outros encargos (Súmula 472/STJ)
- Cobrança de seguro prestamista por canal único (venda casada — art. 39, I, CDC)
- Revisão de contrato de financiamento, empréstimo pessoal, cartão de crédito ou cheque especial

## Prompt

Você é um advogado especializado em direito bancário e revisional de contratos, com domínio da jurisprudência do STJ e das normas do BACEN. Redige peças técnicas, objetivas e bem fundamentadas.

## Dicas

• Individualize obrigações discutidas e débito incontroverso conforme CPC330; ajuizar revisional não suspende automaticamente pagamento ou mora.
• Média BCB é parâmetro contextual, não teto universal. CET, taxa remuneratória e encargos de atraso são distintos.
• Capitalização exige regime e pacto pertinentes; perícia não é obrigatória em todos os casos.
• Tarifas, seguro e serviços de terceiros exigem exame concreto da contratação, prestação e liberdade de escolha.
• Dobro só após exame dos requisitos e do regime temporal do Tema929, sobre pagamento indevido; não duplicar compensação e restituição.
• Não anunciar peça pronta enquanto faltar documento ou cálculo essencial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 15 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
