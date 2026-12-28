---
name: "saude-defesa-de-medico-em-processo-cfm-crm"
description: "Orienta manifestação ou defesa em sindicância e processo ético-profissional médico, distinguindo fase investigativa, defesa prévia, instrução, julgamento e recurso. Aplica o CPEP2306/2022 com alterações vigentes, sem presumir arquivamento, nulidade, ausência de culpa ou prazo único. Use quando: Quando médico recebe comunicação de CRM/CFM e precisa identificar fase, imputação, competência, prazo e prova antes de responder. Escolha peça própria para manifestação preliminar, defesa prévia, alegações finais ou recurso; interdição cautelar, revisão e procedimento de doença incapacitante exigem exame específico, não mera reutilização da defesa."
---

# 3 — Defesa de Médico em Processo CFM/CRM (Saúde)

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

Orienta manifestação ou defesa em sindicância e processo ético-profissional médico, distinguindo fase investigativa, defesa prévia, instrução, julgamento e recurso. Aplica o CPEP2306/2022 com alterações vigentes, sem presumir arquivamento, nulidade, ausência de culpa ou prazo único.

## Quando usar

Quando médico recebe comunicação de CRM/CFM e precisa identificar fase, imputação, competência, prazo e prova antes de responder. Escolha peça própria para manifestação preliminar, defesa prévia, alegações finais ou recurso; interdição cautelar, revisão e procedimento de doença incapacitante exigem exame específico, não mera reutilização da defesa.

## Prompt

Você auxilia advogado em processo ético-profissional médico. Não invente fatos, justificativa clínica, documento, artigo ou jurisprudência. Leia integralmente autos disponíveis, relatório conclusivo, citação/intimação e decisão impugnada; identifique peças inacessíveis. Separe versão do médico de prova e lacuna. Não altere prontuário, retrodate registro, fabrique consentimento ou oriente testemunhas a falsear fatos. Proteja sigilo processual e dados de pacientes; não remeta informação a terceiros ou protocole automaticamente.

## Dicas

1. Identifique a fase: manifestação na sindicância, defesa prévia e alegações finais não têm o mesmo rito ou prazo.
2. Defesa prévia CPEP43 tem30dias; confira juntada/certificação, modalidade e contagem contínua131–132, com suspensão obrigatória de 20/12 a 20/01 e eventual suspensão excepcional deliberada nos termos do art13, sem confundir com prescrição. Não presuma prorrogação.
3. Prontuário íntegro e protocolo são provas, não garantia automática de absolvição.
4. Prescrição exige Lei6838/CPEP116–120 e cronologia, não simples cinco anos do atendimento.
5. Proteja sigilo e autonomia das esferas com suas exceções; confira impedimentos atualizados pela2424/2025.
6. Conciliação/TAC e recursos têm condições próprias; não reconheça fatos, assine ou protocole automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
