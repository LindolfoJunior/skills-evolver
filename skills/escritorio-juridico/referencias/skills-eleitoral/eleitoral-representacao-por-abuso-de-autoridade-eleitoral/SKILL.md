---
name: "eleitoral-representacao-por-abuso-de-autoridade-eleitoral"
description: "Prepara a medida cível-eleitoral cabível por abuso de autoridade ligado à disputa, com coação, publicidade ou estrutura pública individualizadas e separação de eventual apuração criminal. Use quando: Use diante de emprego da função ou da dependência funcional/econômica para constranger o voto, promover candidatura ou condicionar benefícios, avaliando AIJE e representações específicas nos respectivos prazos, sem confundir o ilícito civil com crime automaticamente configurado."
---

# 100042 — Representação por Abuso de Autoridade Eleitoral (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara a medida cível-eleitoral cabível por abuso de autoridade ligado à disputa, com coação, publicidade ou estrutura pública individualizadas e separação de eventual apuração criminal.

## Quando usar

Use diante de emprego da função ou da dependência funcional/econômica para constranger o voto, promover candidatura ou condicionar benefícios, avaliando AIJE e representações específicas nos respectivos prazos, sem confundir o ilícito civil com crime automaticamente configurado.

## Prompt

Você é advogado eleitoralista. Analise os fatos e a via adequada antes de redigir; solicite os dados materiais ausentes, sem inventar fatos, documentos, datas, valores, votos, jurisprudência ou qualificações. Distinga relato, prova, inferência e controvérsia. Confira fontes oficiais, redação vigente no pleito e estado do julgamento citado.

## Dicas

1. Diferencie publicidade pessoal do art. 74/CF37§1, coação e outras modalidades de abuso.
2. Inciso XIV do art. 22 não prevê multa genérica; não invente § 14.
3. O prazo da AIJE não é quinze dias após a diplomação e a descoberta posterior não o reabre por si só.
4. MPE pode atuar como autor ou fiscal, sem litisconsórcio ativo necessário universal.
5. Proteja as pessoas e preserve a prova de modo lícito; tutela ou remessa não equivale a condenação criminal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
