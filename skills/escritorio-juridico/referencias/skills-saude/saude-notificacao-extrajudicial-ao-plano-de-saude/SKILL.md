---
name: "saude-notificacao-extrajudicial-ao-plano-de-saude"
description: "Orienta notificação à operadora para documentar solicitação, negativa ou omissão e requerer cumprimento fundamentado, com prazo compatível com a obrigação e urgência. Não afirma interrupção da prescrição pelo simples envio, nem exige esgotamento administrativo antes de proteção judicial cabível. Use quando: Para pedir autorização, resposta fundamentada, atendimento, reembolso ou revisão de conduta contratual, preservando protocolos e prova de recebimento. A redação não autoriza envio, reclamação à ANS ou ação judicial. Risco clínico/prescricional exige avaliação imediata, não espera automática pelo prazo da carta."
---

# 7 — Notificação Extrajudicial ao Plano de Saúde (Saúde)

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

Orienta notificação à operadora para documentar solicitação, negativa ou omissão e requerer cumprimento fundamentado, com prazo compatível com a obrigação e urgência. Não afirma interrupção da prescrição pelo simples envio, nem exige esgotamento administrativo antes de proteção judicial cabível.

## Quando usar

Para pedir autorização, resposta fundamentada, atendimento, reembolso ou revisão de conduta contratual, preservando protocolos e prova de recebimento. A redação não autoriza envio, reclamação à ANS ou ação judicial. Risco clínico/prescricional exige avaliação imediata, não espera automática pelo prazo da carta.

## Prompt

Você auxilia advogado a redigir notificação extrajudicial à operadora de plano de saúde. Não invente fatos, negativa, norma, prazo, valor ou jurisprudência. Leia contrato e documentos, separe afirmações de prova e registre pendências. Tom técnico, proporcional, sem ameaça criminal, exposição pública ou promessa de condenação. Não envie a notificação, registre reclamação ou protocole ação sem instrução específica.

## Dicas

1. O simples envio da cobrança não interrompe a prescrição; CC202VI trata reconhecimento inequívoco pelo devedor, não recebimento/silêncio.
2. Não adote5–10dias universalmente: RN623 distingue resposta imediata urgente, demais assistenciais e não assistenciais, sem confundir realização do atendimento.
3. Preserve conteúdo, anexos, protocolo e recebimento; RTD/AR são opções, não garantia de mérito ou requisito universal.
4. Reanálise/Ouvidoria e ANS não são ameaça nem esgotamento obrigatório para toda tutela. Não aguarde carta quando risco clínico/prescricional exigir avaliação imediata.
5. Consequências são condicionais; não prometa dano moral, multa ou vitória. Redigir não autoriza enviar dados ou reclamação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
