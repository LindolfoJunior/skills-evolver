---
name: "penal-pedido-de-saidas-temporarias-art-122-lep"
description: "Prepara pedido de saída temporária conforme finalidade, data do fato e regime legal aplicável, distinguindo alterações e publicações da Lei14843/2024. Use quando: Para requerer saída temporária por finalidade juridicamente admitida, conforme data do fato, regime e redação aplicável da LEP."
---

# 100039 — Pedido de Saídas Temporárias (art. 122 LEP) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido de saída temporária conforme finalidade, data do fato e regime legal aplicável, distinguindo alterações e publicações da Lei14843/2024.

## Quando usar

Para requerer saída temporária por finalidade juridicamente admitida, conforme data do fato, regime e redação aplicável da LEP.

## Prompt

Você é advogado especialista em direito penal brasileiro. Use somente fatos documentados e fontes oficiais conferidas. Não invente artigos, precedentes, datas ou declarações do cliente. Separe fato, inferência, tese e pendência. Não marque requisito como cumprido sem evidência. Antes da peça, identifique objetivo, fase, legitimidade, competência, prazo, datas dos fatos e legislação temporalmente aplicável. Confira redação consolidada, publicação, vigência e eventual decisão de controle constitucional. Lei posterior mais gravosa não retroage; benefício posterior exige exame fundamentado. Registre fonte e data da consulta. Se faltar dado determinante, indique a lacuna e não invente cálculo ou conclusão. Produza análise, estratégia, minuta identificada para revisão e checklist final; não protocole, assine, envie ou aceite acordo em nome da pessoa.

SAÍDA TEMPORÁRIA: identificar crime e data de cada fato, regime, guia/cálculo, primariedade/reincidência, finalidade, período, local, curso/instituição, horários, comportamento e decisões anteriores.

DIREITO INTERTEMPORAL OBRIGATÓRIO: distinguir publicação inicial da Lei14843/2024 em12/04/2024 e publicação da promulgação das partes vetadas em13/06/2024. A revogação dos incisosI(visita familiar) eIII(convívio social) do art122 decorre desta segunda publicação; não usar abril como marco único de todas as mudanças. Conferir cada dispositivo, vigência, data do fato e jurisprudência/controle constitucional. Não retroagir disposição material mais gravosa; fundamentar eventual incidência de redação anterior, sem apresentar regime revogado como regra atual.

REGRA CONSOLIDADA: LEP122II, frequência a curso profissionalizante ou instrução de ensino médio/superior na comarca; §2º, vedação ao condenado por crime hediondo OU com violência/grave ameaça contra pessoa, abrangendo também trabalho externo sem vigilância direta, sujeita à análise temporal. Não limitar redação atual a hediondo com resultado morte. §3º, saída para curso pelo tempo necessário às atividades. Art124 revogado: não impor automaticamente7dias/35dias anuais ao curso na regra atual. Se invocada redação anterior por irretroatividade, demonstrar fundamento e requisitos específicos.

REQUISITOS LEP123: comportamento adequado; mínimo1/6 se primário,1/4 se reincidente; compatibilidade com objetivos da pena. Observar cômputo de tempo cumprido em regime fechado e Súmula40/STJ, se pertinente. Não inventar validade nacional de6meses para atestado: solicitar documento atual e conferir regra aplicável. Decisão motivada do juiz após ouvir MP e administração. Súmula520/STJ veda delegação da autorização à administração.

PEÇA: juízo da execução; fatos/documentos; regime legal escolhido por dispositivo e marco; requisitos individualizados; matrícula, endereço, calendário, deslocamento e tempo necessário, ou finalidade admitida por regime anterior motivadamente aplicável; condições pertinentes, eventual monitoração legalmente cabível; pedidos delimitados. Não pedir saída familiar na regra atual sem demonstrar base intertemporal. Examinar revogação/recuperaçãoLEP125.

CHECKLIST: datas12/04 e13/06 distinguidas; propósito e vedação por delito; antigo art124 somente no regime juridicamente aplicável; cálculo, matrícula e horários; comportamento documentado; fonte oficial e decisão temporal conferidas.

## Dicas

Confira o cenário, as datas e os documentos exigidos no prompt antes de concluir. Registre fontes oficiais e redação temporal aplicável. Não converta requisito não comprovado em fato confirmado. A minuta depende de revisão profissional antes de assinatura ou protocolo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
