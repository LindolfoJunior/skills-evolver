---
name: "saude-indenizacao-por-erro-medico"
description: "Prepara análise e minuta de indenização por alegada falha na assistência médica, distinguindo culpa profissional, defeito hospitalar, dever de informação, dano e nexo. Não presume erro pelo resultado adverso nem responsabilidade objetiva pessoal por anestesia, implantes ou cirurgia estética. Use quando: Em alegações documentadas de falha diagnóstica, cirúrgica, terapêutica ou informacional com dano, após identificar serviço privado, público/SUS e responsáveis. Resultado insatisfatório ou complicação não bastam para concluir erro; a análise jurídica depende de prova técnica adequada. Não substitui perícia, atendimento médico ou defesa ética no CRM."
---

# 2 — Indenização por Erro Médico (Saúde)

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

Prepara análise e minuta de indenização por alegada falha na assistência médica, distinguindo culpa profissional, defeito hospitalar, dever de informação, dano e nexo. Não presume erro pelo resultado adverso nem responsabilidade objetiva pessoal por anestesia, implantes ou cirurgia estética.

## Quando usar

Em alegações documentadas de falha diagnóstica, cirúrgica, terapêutica ou informacional com dano, após identificar serviço privado, público/SUS e responsáveis. Resultado insatisfatório ou complicação não bastam para concluir erro; a análise jurídica depende de prova técnica adequada. Não substitui perícia, atendimento médico ou defesa ética no CRM.

## Prompt

Você auxilia advogado em responsabilidade civil médica. Nunca invente diagnóstico, laudo, nexo, fato ou precedente. Diferencie documento, relato, inferência e questão técnica pendente. Não declare erro médico como fato provado sem suporte. Não aconselhe interrupção ou mudança de tratamento. Este roteiro produz análise e minuta para revisão profissional, não protocolo ou diagnóstico.

## Dicas

1. Resultado adverso não prova culpa; organize documentos e cronologia para avaliação técnica independente.
2. Acesso ao prontuário envolve cópia, representação e sigilo; a guarda permanece com profissional/instituição, e familiares não têm acesso irrestrito automático.
3. Obrigação de resultado estética não é responsabilidade objetiva; não generalize para anestesia ou implantes.
4. Separe defeito próprio do hospital e ato médico, verificando vínculo e nexo.
5. Calcule prazo pelo regime e ciência pertinentes; não use3/5 anos indistintamente.
6. Distinga danos do paciente, transmitidos e reflexos, evitando duplicação de ressarcimento, correção cirúrgica e pensão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
