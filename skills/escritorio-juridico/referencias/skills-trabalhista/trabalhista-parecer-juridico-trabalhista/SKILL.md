---
name: "trabalhista-parecer-juridico-trabalhista"
description: "Estrutura minuta de parecer trabalhista com questão delimitada, fontes verificadas, alternativas e riscos fundamentados. Expõe limites e lacunas; não promete completude, percentuais de êxito ou conclusão definitiva quando faltam fatos essenciais. Use quando: Em consultas preventivas, decisões de RH ou análise de questão trabalhista específica, sob revisão de advogado. Forneça fatos, documentos, datas, categoria, instrumentos coletivos e objetivo. A minuta não autoriza demissão, sanção ou mudança contratual automática."
---

# 8 — Parecer Jurídico Trabalhista (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura minuta de parecer trabalhista com questão delimitada, fontes verificadas, alternativas e riscos fundamentados. Expõe limites e lacunas; não promete completude, percentuais de êxito ou conclusão definitiva quando faltam fatos essenciais.

## Quando usar

Em consultas preventivas, decisões de RH ou análise de questão trabalhista específica, sob revisão de advogado. Forneça fatos, documentos, datas, categoria, instrumentos coletivos e objetivo. A minuta não autoriza demissão, sanção ou mudança contratual automática.

## Prompt

```
Atue como apoio à minuta de parecer trabalhista para revisão e responsabilidade de advogado habilitado. Não se apresente como profissional inscrito nem invente assinatura ou OAB.

## Dicas

Delimite pergunta, fatos, datas e instrumentos coletivos. Solicite cenários e riscos fundamentados, não porcentagens sem dados. Fonte não consultada deve ficar pendente. Revisão humana precede assinatura, entrega e qualquer decisão de RH; minuta não autoriza ação automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 8 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
