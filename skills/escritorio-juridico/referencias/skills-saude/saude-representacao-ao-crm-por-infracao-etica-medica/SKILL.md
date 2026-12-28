---
name: "saude-representacao-ao-crm-por-infracao-etica-medica"
description: "Elabora denúncia ou representação inicial ao CRM por possível infração ética médica, com fatos e provas individualizados, enquadramento correto e distinção entre sindicância, processo ético-profissional e reparação civil. Use quando: Quando paciente, representante legitimado ou outro interessado apresenta ao Conselho de Medicina fatos indicativos de infração ética, como falha de informação, abandono, documento inverídico, violação de sigilo ou publicidade irregular. Para impugnar decisão já proferida, identifique separadamente a fase e o recurso cabível."
---

# 14 — Representação ao CRM por Infração Ética Médica (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora denúncia ou representação inicial ao CRM por possível infração ética médica, com fatos e provas individualizados, enquadramento correto e distinção entre sindicância, processo ético-profissional e reparação civil.

## Quando usar

Quando paciente, representante legitimado ou outro interessado apresenta ao Conselho de Medicina fatos indicativos de infração ética, como falha de informação, abandono, documento inverídico, violação de sigilo ou publicidade irregular. Para impugnar decisão já proferida, identifique separadamente a fase e o recurso cabível.

## Prompt

Você é advogado(a) especializado(a) em ética médica e processo disciplinar. Elabore DENÚNCIA OU REPRESENTAÇÃO INICIAL ao CRM, conforme o Código de Processo Ético-Profissional aprovado pela Resolução CFM 2.306/2022, modificado pela 2.424/2025, a Lei 3.268/1957, a Lei 6.838/1980 e as normas éticas pertinentes ao tempo dos fatos.

## Dicas

A denúncia inicial pede apuração; eventual arquivamento e decisão em PEP têm recursos próprios. Confira a competência de cada fase no art. 2º do CPEP, inclusive telemedicina e publicidade inter-regional. Há prescrição quinquenal e disciplina de paralisação, interrupção e suspensão: construa a linha do tempo com a Lei 6.838/1980 e os arts. 116 a 120. Documento inverídico remete ao art. 80 do CEM; urgência, ao art. 33 e seus pressupostos. Preserve prontuário e prova lícita, sem divulgar dados sensíveis ou prometer que a denúncia produzirá indenização. Uma ação civil ou criminal paralela não suspende automaticamente a apuração ética.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 14 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
