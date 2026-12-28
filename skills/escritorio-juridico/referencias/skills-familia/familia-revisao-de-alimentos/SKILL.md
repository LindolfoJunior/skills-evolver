---
name: "familia-revisao-de-alimentos"
description: "Gera petição inicial de ação de revisão de alimentos — para majoração ou redução — fundamentada no Código Civil (art. 1.699), CPC/2015 e súmulas do STJ, demonstrando a mudança de circunstâncias que justifica a alteração do valor. Use quando: - Avaliar majoração ou redução mediante mudança relevante comprovada nas necessidades ou recursos desde a última fixação. - Distinguir revisão judicial de simples aplicação do reajuste já previsto no título. - Novos filhos, nova família, inflação, desemprego, maioridade ou ingresso na universidade não determinam isoladamente alteração automática. - Examinar alimentos de filhos menores/maiores e ex-cônjuges segundo vínculo, título, prova e regime próprios."
---

# 19 — Revisão de Alimentos (Família)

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

Gera petição inicial de ação de revisão de alimentos — para majoração ou redução — fundamentada no Código Civil (art. 1.699), CPC/2015 e súmulas do STJ, demonstrando a mudança de circunstâncias que justifica a alteração do valor.

## Quando usar

- Avaliar majoração ou redução mediante mudança relevante comprovada nas necessidades ou recursos desde a última fixação.
- Distinguir revisão judicial de simples aplicação do reajuste já previsto no título.
- Novos filhos, nova família, inflação, desemprego, maioridade ou ingresso na universidade não determinam isoladamente alteração automática.
- Examinar alimentos de filhos menores/maiores e ex-cônjuges segundo vínculo, título, prova e regime próprios.

## Prompt

Você é um advogado especialista em Direito de Família. Redige peças técnicas e objetivas.

## Dicas

Comparar fatos e prova com o título vigente, distinguindo reajuste e revisão. Novos dependentes não geram redução automática. Não mudar pagamentos nem desconto em folha sem decisão. Revisar efeitos da Súmula621, rito especial, representação e MP antes do protocolo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 19 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
