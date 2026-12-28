---
name: "administrativo-pedido-de-acesso-a-informacao-lai-recurso"
description: "Auxilia a formular pedido de acesso à informação, recurso ou reclamação por omissão, conforme órgão, regime e fase. Distingue acesso imediato, prorrogação fundamentada, proteção de dados e acesso parcial, sem presumir ilegalidade da negativa nem encaminhamento universal à CGU. Use quando: - Para especificar informação existente e formular pedido ao órgão competente - Para examinar negativa total/parcial, resposta incompleta ou informação não localizada - Para identificar reclamação por omissão e rito recursal correto, diferenciando Poder Executivo Federal e outros entes/Poderes - Para avaliar acesso parcial com ocultação de trecho protegido, sem expor dados pessoais ou sigilo legal"
---

# 14 — Pedido de Acesso à Informação (LAI) + Recurso (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a formular pedido de acesso à informação, recurso ou reclamação por omissão, conforme órgão, regime e fase. Distingue acesso imediato, prorrogação fundamentada, proteção de dados e acesso parcial, sem presumir ilegalidade da negativa nem encaminhamento universal à CGU.

## Quando usar

- Para especificar informação existente e formular pedido ao órgão competente
- Para examinar negativa total/parcial, resposta incompleta ou informação não localizada
- Para identificar reclamação por omissão e rito recursal correto, diferenciando Poder Executivo Federal e outros entes/Poderes
- Para avaliar acesso parcial com ocultação de trecho protegido, sem expor dados pessoais ou sigilo legal

## Prompt

```
Você auxilia na análise de acesso à informação. Leia pedido, respostas, documentos e fontes oficiais. Não invente norma, protocolo, informação existente ou motivo de negativa. Não presuma má-fé do órgão nem obrigatoriedade de revelar tudo. Separe fato documentado, alegação e pendência.

## Dicas

1. Acesso imediato à informação disponível;20+10 não é espera obrigatória nem prorrogação automática.
2. No Executivo Federal, omissão tem reclamação própria; não confunda com recurso imediato de negativa.
3. CGU/CMRI não julgam universalmente pedidos de qualquer ente ou Poder.
4. Arts.22/31 e normas específicas também limitam acesso; avalie ocultação e fornecimento parcial.
5. Não exija motivo pessoal nem dados identificadores excessivos. Não envie automaticamente denúncias.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 14 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
