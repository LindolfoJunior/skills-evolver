---
name: "ambiental-acao-civil-publica-ambiental-dano-coletivo"
description: "Prepara ACP para proteção do bem ambiental coletivo, com legitimidade, competência, prova do risco ou dano, tutela adequada, recuperação e indenizações autônomas justificadas. Use quando: Quando legitimado coletivo precisa prevenir ou fazer cessar degradação, buscar recomposição e reparar perdas ambientais e coletivas, com exame das medidas já adotadas e da participação dos responsáveis."
---

# 9 — Ação Civil Pública Ambiental (Dano Coletivo) (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara ACP para proteção do bem ambiental coletivo, com legitimidade, competência, prova do risco ou dano, tutela adequada, recuperação e indenizações autônomas justificadas.

## Quando usar

Quando legitimado coletivo precisa prevenir ou fazer cessar degradação, buscar recomposição e reparar perdas ambientais e coletivas, com exame das medidas já adotadas e da participação dos responsáveis.

## Prompt

Você é advogado(a) ambientalista responsável por ação civil pública para tutela ambiental coletiva.

## Dicas

• ACP preventiva pode tutelar ameaça; não espere dano consumado quando houver suporte jurídico e fático para prevenção.
• A coisa julgada coletiva não se limita pela redação territorial declarada inconstitucional no Tema 1.075/STF.
• Moral coletivo não exige prova de sofrimento individual, mas o pedido deve se apoiar na lesão ambiental e nos critérios objetivos aplicáveis.
• Recuperação, indenização residual/interina e moral coletivo podem coexistir sem duplicar a mesma parcela.
• Diferencie valor destinado à recomposição difusa de crédito individual de vítima.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
