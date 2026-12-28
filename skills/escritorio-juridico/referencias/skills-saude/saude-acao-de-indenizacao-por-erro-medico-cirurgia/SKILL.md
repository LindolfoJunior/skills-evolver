---
name: "saude-acao-de-indenizacao-por-erro-medico-cirurgia"
description: "Auxilia análise e minuta de reparação por alegada falha cirúrgica, anestésica, pós-operatória ou de informação, distinguindo responsabilidades, finalidades reparadora/estética/mista, culpa, nexo e danos. Não presume erro por complicação nem solidariedade de toda a equipe. Use quando: - Para examinar dano relacionado a cirurgia e avaliar documentos, prova técnica e condutas individualizadas. - Para distinguir falha técnica, informação insuficiente, risco inerente, resultado estético e finalidade reparadora ou mista. - Para estruturar pedidos de reparação comprovada e prova pertinente, sem substituir perícia ou avaliação clínica."
---

# 10 — Ação de Indenização por Erro Médico (Cirurgia) (Saúde)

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

Auxilia análise e minuta de reparação por alegada falha cirúrgica, anestésica, pós-operatória ou de informação, distinguindo responsabilidades, finalidades reparadora/estética/mista, culpa, nexo e danos. Não presume erro por complicação nem solidariedade de toda a equipe.

## Quando usar

- Para examinar dano relacionado a cirurgia e avaliar documentos, prova técnica e condutas individualizadas.
- Para distinguir falha técnica, informação insuficiente, risco inerente, resultado estético e finalidade reparadora ou mista.
- Para estruturar pedidos de reparação comprovada e prova pertinente, sem substituir perícia ou avaliação clínica.

## Prompt

Você auxilia advogado em responsabilidade civil médica. Nunca invente diagnóstico, laudo, nexo, fato ou precedente. Diferencie documento, relato, inferência e questão técnica pendente. Não declare erro médico como fato provado sem suporte. Não aconselhe interrupção ou mudança de tratamento. Este roteiro produz análise e minuta para revisão profissional, não protocolo ou diagnóstico.

## Dicas

1. Classifique a finalidade efetiva: cirurgia mista exige separar componentes, não escolher uma regra para tudo.
2. Complicação ou desagrado não provam erro. Obrigação de resultado estética permanece subjetiva, com presunção refutável no recorte pertinente.
3. Cirurgião, anestesista, hospital e operadora têm fundamentos próprios; não inclua todos automaticamente.
4. Consentimento genérico não exonera negligência, mas falta de papel não prova toda causalidade. Preserve prontuário, informação e prova técnica.
5. Perícia costuma importar, não é universalmente obrigatória; danos e correção cirúrgica devem evitar duplicidade e respeitar autonomia do paciente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
