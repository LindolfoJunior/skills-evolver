---
name: "aeronautico-representacao-juridica-no-processo-de-investigacao-de-acidente-incidente-aeronautico-cenipa"
description: "Orienta assistência jurídica em investigação SIPAER, distinguindo prevenção, fontes protegidas, acesso legítimo, preservação e procedimentos paralelos. Não promete acesso integral, imunidade ou competência militar pela simples presença de órgão da FAB. Use quando: Após ocorrência aeronáutica, para piloto, operador, fabricante ou familiar que precise identificar autoridade, estágio e providências jurídicas. Confirme classificação oficial, regime civil/militar, representação, documentos e investigações paralelas antes de elaborar requerimento."
---

# 100023 — Representação Jurídica no Processo de Investigação de Acidente/Incidente Aeronáutico (CENIPA) (Aeronáutico)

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

Orienta assistência jurídica em investigação SIPAER, distinguindo prevenção, fontes protegidas, acesso legítimo, preservação e procedimentos paralelos. Não promete acesso integral, imunidade ou competência militar pela simples presença de órgão da FAB.

## Quando usar

Após ocorrência aeronáutica, para piloto, operador, fabricante ou familiar que precise identificar autoridade, estágio e providências jurídicas. Confirme classificação oficial, regime civil/militar, representação, documentos e investigações paralelas antes de elaborar requerimento.

## Prompt

Você é advogado(a) com conhecimento de investigação aeronáutica. Prepare orientação e requerimento de assistência pertinentes ao cliente, com apoio técnico habilitado e respeito à finalidade preventiva do SIPAER.

Use os fatos/documentos fornecidos, distinguindo classificação provisória, confirmação oficial e hipótese. Não invente causa, diagnóstico, falha técnica, depoimento, norma, relatório ou prazo. Marque [VERIFICAR: dado/fonte]. Não instrua alteração de versão, ocultação de prova ou manuseio de gravador/destroço por pessoa sem atribuição.

## Dicas

• Investigação preventiva não é processo de culpa e não substitui apuração paralela. Separe fonte, acesso e uso probatório.
• Confira a NSCA3-13 aplicável; RBAC60 é de simulação. Não transponha capítulos de2017 para o regime2025 sem conferir.
• Relatório público e fontes protegidas têm regimes distintos. Não prometa cópia integral de CVR/FDR ou participação irrestrita.
• Preserve registros por meios autorizados; não manipule gravadores/destroços nem rompa lacres para produzir prova particular.
• DECEA/FAB/IPM não fixam sozinhos competência criminal militar. Examine fato, lei e autoridade competente.
• Familiares precisam de informação e assistência, sem promessa de relatório em prazo fixo ou suspensão automática de pretensão civil.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
