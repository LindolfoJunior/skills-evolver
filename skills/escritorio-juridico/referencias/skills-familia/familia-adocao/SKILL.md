---
name: "familia-adocao"
description: "Auxilia a preparar pedido de adoção ou habilitação, distinguindo criança/adolescente, unilateral, maior e post mortem, com avaliação de consentimentos, cadastro, estágio e proteção. Adoção internacional exige revisão especializada adicional; não garante deferimento. Use quando: - Adoção de menor por casal ou pessoa solteira (art. 42 ECA) - Adoção unilateral (adoção do filho do cônjuge/companheiro — art. 41, §1º ECA) - Adoção por pessoa que preencha idade do art.42 caput ECA;§1º veda adoção por ascendentes/irmãos - Adoção post mortem (art. 42, §6º ECA) - Adoção de maior de 18 anos (art.1.619 CC, aplicando ECA no que couber) - Pedido de habilitação prévia (art. 197-A ECA)"
---

# 11 — Adoção (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a preparar pedido de adoção ou habilitação, distinguindo criança/adolescente, unilateral, maior e post mortem, com avaliação de consentimentos, cadastro, estágio e proteção. Adoção internacional exige revisão especializada adicional; não garante deferimento.

## Quando usar

- Adoção de menor por casal ou pessoa solteira (art. 42 ECA)
- Adoção unilateral (adoção do filho do cônjuge/companheiro — art. 41, §1º ECA)
- Adoção por pessoa que preencha idade do art.42 caput ECA;§1º veda adoção por ascendentes/irmãos
- Adoção post mortem (art. 42, §6º ECA)
- Adoção de maior de 18 anos (art.1.619 CC, aplicando ECA no que couber)
- Pedido de habilitação prévia (art. 197-A ECA)

## Prompt

Você é um advogado especialista em Direito da Criança e do Adolescente e adoção. Redige peças técnicas e fundamentadas.

## Dicas

1. Não confunda habilitação, cadastro e sentença de adoção.
2. Irmãos:28§4º; nome:47§§5º–6º; efeitos:47§7º.
3. Abandono alegado ou falta de localização não dispensam automaticamente consentimento.
4. Guarda de fato não dispensa estágio por si só.
5. Diferencie maior capaz, criança e adoção internacional, sem transplantar procedimentos.
6. Prova de vínculo não substitui requisitos e proteção; revisão profissional e fontes específicas são indispensáveis.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
