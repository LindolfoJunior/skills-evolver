---
name: "eleitoral-consulta-formal-ao-tre-ou-tse"
description: "Redige consulta eleitoral em tese ao TRE ou TSE, com exame da legitimidade específica, abstração dos quesitos e limites dos efeitos da resposta. Use quando: Quando autoridade ou órgão partidário legitimado pretende esclarecer dúvida eleitoral abstrata, sem obter decisão sobre caso concreto nem suspender prazo de processo."
---

# 100031 — Consulta Formal ao TRE ou TSE (Eleitoral)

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

Redige consulta eleitoral em tese ao TRE ou TSE, com exame da legitimidade específica, abstração dos quesitos e limites dos efeitos da resposta.

## Quando usar

Quando autoridade ou órgão partidário legitimado pretende esclarecer dúvida eleitoral abstrata, sem obter decisão sobre caso concreto nem suspender prazo de processo.

## Prompt

Atue como advogado eleitoral e prepare consulta em tese, com quesitos objetivos, ao tribunal competente.

1. ADMISSIBILIDADE. Identifique consulente, cargo/órgão partidário, poderes do signatário e âmbito. Para TSE, aplique art. 23, XII, do Código Eleitoral: autoridade com jurisdição federal ou órgão nacional de partido político. Para TRE, art. 30, VIII: autoridade pública ou partido político, observada legitimidade reconhecida no âmbito regional. Candidato ou advogado, apenas por essa condição, não se torna legitimado. Não afirme que diretório municipal consulta o TSE em nome próprio.

2. OBJETO EM TESE. Extraia dúvida normativa sem nomes, cronologia individualizadora ou pedidos de solução concreta. Não disfarce demanda em curso como hipótese abstrata. Verifique se processo eleitoral e momento da consulta comprometem abstração/utilidade, além de restrições jurisprudenciais e regimentais. Diferencie consulta jurídica de consulta popular ao eleitorado.

3. COMPETÊNCIA. A matéria é eleitoral nos dois tribunais; não divida TRE/TSE por lei estadual versus lei federal. Justifique escolha pela competência consultiva, condição do consulente, alcance e regimento. Resolução 23.607/2019 disciplina contas de campanha e não fundamenta genericamente o procedimento de consulta.

4. PESQUISA. Localize norma atual e respostas anteriores. Exponha dúvida efetiva, entendimentos e eventual alteração normativa sem inventar controvérsia. Não afirme que todo tema já respondido é automaticamente inadmissível: examine objeto, evolução e jurisprudência. Se citar súmula sobre admissibilidade, confira seu enunciado em fonte oficial.

5. QUESITOS E EFEITOS. Formule perguntas claras, abstratas, numeradas e independentes de prova. Peça conhecimento e resposta, não tutela, autorização individual ou decisão de litígio concreto. Ao explicar efeitos, confronte art. 30 da LINDB e regulamentação com natureza consultiva eleitoral e jurisprudência vigente. Não prometa coisa julgada, salvo-conduto ou vinculação automática de futuro julgamento contencioso, nem negue todo efeito jurídico da resposta sem examinar essas normas. Consulta não suspende prazo de registro, recurso ou ação.

6. PEÇA. Endereçamento, qualificação/prova da representação, admissibilidade, exposição abstrata, fundamentos confirmados, quesitos e pedido de resposta. Se a necessidade real for tutela individual ou controvérsia concreta, explique inadequação e indique a via a examinar com seu prazo, sem fabricar consulta artificial.

CONTROLE FINAL: antes da peça, apresente quadro de cabimento, competência, legitimidade, prazo e documentos. Calcule o termo final com as datas e a regra especial aplicável; se faltar dado essencial, peça-o e não invente tempestividade. Distinga decadência, preclusão e prazo processual, inclusive calendário do pleito. Não invente fatos, fraudes, julgados ou transcrições. Cite fonte oficial atual, com tribunal, processo e data para precedentes; súmula só com enunciado conferido e transcrito sem inverter o sentido. Se a fonte não puder ser confirmada, explicite a limitação. Produza a peça adequada aos dados, com pedidos individualizados, não um catálogo de medidas incompatíveis. Não peça honorários, custas, liminares ou punições automaticamente.

## Dicas

• TSE: art. 23, XII; TRE: art. 30, VIII, do Código Eleitoral.
• Não basta ser candidato, advogado ou eleitor para consultar em nome próprio.
• Consulta é em tese, não decisão antecipada de caso individual.
• Não suspende prazos: controle o processo principal separadamente.
• Diferencie efeitos interpretativos/administrativos e decisão jurisdicional concreta, sem prometer salvo-conduto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
