---
name: "civel-tutela-cautelar-antecedente"
description: "Gera petição de tutela cautelar requerida antes do ajuizamento da ação principal, para assegurar o resultado útil de futura demanda, com fundamento nos arts. 305 a 310 do CPC/2015, incluindo a formulação do pedido principal nos mesmos autos e as hipóteses de cessação de eficácia, sem estabilização cautelar. Use quando: - Quando há urgência em assegurar prova ou direito antes que a ação principal seja ajuizada - Para arresto, sequestro, arrolamento de bens, registro de protesto, anotação em cadastro - Quando o atraso no ajuizamento da principal tornaria ineficaz a tutela definitiva - Para preservar provas ou situações fáticas antes que desapareçam"
---

# 10 — Tutela Cautelar Antecedente (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera petição de tutela cautelar requerida antes do ajuizamento da ação principal, para assegurar o resultado útil de futura demanda, com fundamento nos arts. 305 a 310 do CPC/2015, incluindo a formulação do pedido principal nos mesmos autos e as hipóteses de cessação de eficácia, sem estabilização cautelar.

## Quando usar

- Quando há urgência em assegurar prova ou direito antes que a ação principal seja ajuizada
- Para arresto, sequestro, arrolamento de bens, registro de protesto, anotação em cadastro
- Quando o atraso no ajuizamento da principal tornaria ineficaz a tutela definitiva
- Para preservar provas ou situações fáticas antes que desapareçam

## Prompt

Você é um advogado civilista especialista em tutelas de urgência e medidas cautelares. Redige petições de tutela cautelar antecedente com rigor técnico, demonstrando os requisitos legais e o nexo com a ação principal futura.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
