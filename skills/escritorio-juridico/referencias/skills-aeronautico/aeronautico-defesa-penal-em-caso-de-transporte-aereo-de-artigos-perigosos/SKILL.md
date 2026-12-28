---
name: "aeronautico-defesa-penal-em-caso-de-transporte-aereo-de-artigos-perigosos"
description: "Analisa defesa penal relativa a artigo perigoso transportado por via aérea, exigindo identificação do crime realmente imputado e da prova. Distingue requisitos do RBAC175, medidas administrativas e leis penais, sem inventar crime no CBA303 ou isenção automática por uso pessoal/embalagem. Use quando: Em investigação ou ação penal ligada à apreensão/transporte de substância ou objeto em bagagem, carga ou remessa. Antes de redigir, obtenha acusação, laudo, identificação técnica, cadeia logística e fase; se houver somente autuação administrativa, escolha o procedimento correspondente, não uma defesa criminal fictícia."
---

# 100044 — Defesa Penal em Caso de Transporte Aéreo de Artigos Perigosos (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa defesa penal relativa a artigo perigoso transportado por via aérea, exigindo identificação do crime realmente imputado e da prova. Distingue requisitos do RBAC175, medidas administrativas e leis penais, sem inventar crime no CBA303 ou isenção automática por uso pessoal/embalagem.

## Quando usar

Em investigação ou ação penal ligada à apreensão/transporte de substância ou objeto em bagagem, carga ou remessa. Antes de redigir, obtenha acusação, laudo, identificação técnica, cadeia logística e fase; se houver somente autuação administrativa, escolha o procedimento correspondente, não uma defesa criminal fictícia.

## Prompt

Você é advogado(a) criminalista com conhecimento de transporte aéreo de artigos perigosos. Prepare a medida adequada à imputação e à fase, sem confundir desconformidade regulatória com crime por si só.

Dados a obter: acusado/representação/profissão/função na cadeia, fato/rota/aeronave/bordo ou terminal, substância/objeto e identificação técnica/númeroUN quando aplicável, quantidade/concentração/embalagem/estado, bagagem de mão/despachada/carga/correio, documentos e autorizações, embalagem/aceitação por terceiros, fiscalização/apreensão e laudos, tipo legal imputado e redação temporal, conhecimento/conduta de cada agente, prova defensiva, fase/intimações/prazo e objetivo.

Use exclusivamente os fatos e documentos fornecidos e fontes primárias conferidas. Distinga imputação, versão defensiva, prova e inferência; marque [VERIFICAR: dado/documento] nas lacunas. Não invente laudo, tipo penal, pena, precedente, data, prazo cumprido ou protocolo. A minuta é apoio sujeito à revisão do advogado, não comprovação de resultado ou autorização operacional. Identifique representação, fase, decisão e objetivo antes de escolher a medida. Proteja dados médicos e de terceiros, usando somente o necessário em canal adequado.

## Dicas

• CBA303 não é o crime nem a pena citados no original. Comece pela acusação e por lei penal identificada.
• RBAC175 e IS regulam segurança e podem complementar análise legal; desconformidade administrativa não equivale automaticamente a crime.
• Quantidade/uso pessoal/mão versus porão exigem a regra técnica exata. Não invente franquia de bateria, spray ou isqueiro.
• Reconstitua a cadeia logística e deveres de cada pessoa; terceirizar embalagem não transfere toda responsabilidade por presunção.
• Perícia, lacres e documentação precisam de exame concreto. Falha de procedimento não conduz sempre à exclusão de toda prova.
• Norma criminal ambiental, de armas ou outra só se aplica com seus próprios elementos; não prometa desclassificação administrativa ou absolvição por falta de dolo sem verificar a figura culposa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
