---
name: "familia-dissolucao-de-uniao-estavel"
description: "Auxilia a elaborar dissolução judicial de união estável, consensual ou litigiosa, ou minuta extrajudicial quando admissível, individualizando regime patrimonial, filhos, alimentos e requisitos atuais. Não garante partilha ou homologação nem representa escritura já lavrada. Use quando: - Dissolução consensual de união estável com partilha de bens - Dissolução litigiosa (divergência sobre bens, guarda ou alimentos) - Dissolução com pedido de alimentos entre companheiros - Quando há filhos menores e necessidade de regulamentar guarda e visitas - Dissolução extrajudicial (escritura pública — com consenso e requisitos atuais: analisar art.733 CPC e CNJ35arts34/46-A, inclusive exceção de filhos menores/incapazes com questões previamente resolvidas judicialmente)"
---

# 10 — Dissolução de União Estável (Família)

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

Auxilia a elaborar dissolução judicial de união estável, consensual ou litigiosa, ou minuta extrajudicial quando admissível, individualizando regime patrimonial, filhos, alimentos e requisitos atuais. Não garante partilha ou homologação nem representa escritura já lavrada.

## Quando usar

- Dissolução consensual de união estável com partilha de bens
- Dissolução litigiosa (divergência sobre bens, guarda ou alimentos)
- Dissolução com pedido de alimentos entre companheiros
- Quando há filhos menores e necessidade de regulamentar guarda e visitas
- Dissolução extrajudicial (escritura pública — com consenso e requisitos atuais: analisar art.733 CPC e CNJ35arts34/46-A, inclusive exceção de filhos menores/incapazes com questões previamente resolvidas judicialmente)

## Prompt

Você é um advogado especialista em Direito de Família. Redige peças técnicas e objetivas.

## Dicas

1. Não exclua a via notarial só pela existência de filhos menores: confira prévia resolução judicial e requisitos CNJ35/571, não simples consenso privado.
2. Reconheça contrato e exceções temporais antes de presumir comunhão parcial.
3. Dissolução e partilha não precisam ser sempre decididas no mesmo ato; avalie via e consequências próprias.
4. Proteção contra violência, participação adequada e MP não são dispensados por acordo.
5. Alimentos entre ex-companheiros são analisados individualmente, sem percentual ou prazo automático.
6. Minuta não é escritura; confira tributação, registros, terceiros e documentos antes de qualquer ato.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
