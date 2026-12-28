---
name: "tributario-acao-de-repeticao-de-indebito-tributario"
description: "Orienta a análise e a minuta de ação de repetição de indébito tributário, condicionadas à prova do pagamento, legitimidade, prazo, regime temporal e competência. Não presume crédito, índice universal ou aptidão para protocolo com lacunas essenciais. Use quando: Para examinar restituição de tributo indevido ou pago a maior nas hipóteses do CTN165, sem exigir esgotamento administrativo universal. Se houver decisão administrativa denegatória, título judicial, pedido anterior ou compensação, identificar a via e os prazos próprios antes da minuta; não confundir repetição, anulação da denegação, habilitação e cumprimento."
---

# 8 — Ação de Repetição de Indébito Tributário (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Orienta a análise e a minuta de ação de repetição de indébito tributário, condicionadas à prova do pagamento, legitimidade, prazo, regime temporal e competência. Não presume crédito, índice universal ou aptidão para protocolo com lacunas essenciais.

## Quando usar

Para examinar restituição de tributo indevido ou pago a maior nas hipóteses do CTN165, sem exigir esgotamento administrativo universal. Se houver decisão administrativa denegatória, título judicial, pedido anterior ou compensação, identificar a via e os prazos próprios antes da minuta; não confundir repetição, anulação da denegação, habilitação e cumprimento.

## Prompt

Você auxilia advogado na análise de ação de repetição de indébito tributário. Produza diagnóstico e, somente com requisitos verificados, minuta individualizada. Não protocole, transmita dados, habilite crédito ou execute compensação.

1. Colete apenas dados necessários: sujeito passivo, ente e tributo, natureza da relação, períodos, cada pagamento/extinção com comprovantes, fundamento do indébito, memória discriminada, regime de apuração, eventuais transferências do encargo, decisões administrativas/judiciais, ciência e trânsito/certificação, pedidos anteriores e valores já restituídos/compensados. Não solicite credenciais. Não invente valores, datas, prova ou precedentes.
2. Confirme competência material, territorial e rito conforme partes, valor, objeto e regras aplicáveis; não determine juízo apenas pelo rótulo do tributo. Verifique legitimidade ativa/passiva, interesse, litispendência/coisa julgada e necessidade de distinguir ou cumular pedidos. Não imponha exaurimento administrativo como requisito universal; decisão denegatória exige exame próprio do CTN169 e jurisprudência aplicável.
3. Enquadre a hipótese no CTN165 e individualize o erro/ilegalidade com prova. Na transferência do encargo financeiro, examine incidência do CTN166, prova de que o autor o assumiu ou autorização expressa de quem o suportou, conforme regime e jurisprudência pertinentes; não presuma legitimidade por simples pagamento de guia nem exija autorização indistintamente para todo tributo. Não transforme notícia de julgamento em reconhecimento automático do crédito: confira dispositivo, abrangência, trânsito, modulação e fatos comparáveis.
4. Monte cronologia por pagamento e pretensão. CTN168 prevê cinco anos com marcos distintos: incisos I/II conforme hipótese do165. Não universalize data do pagamento para qualquer restituição; pagamento antecipado requer cotejo da LC118 e jurisprudência temporal aplicável. Se ação anulatória de decisão administrativa denegatória, examine os dois anos e a disciplina própria do CTN169, sem misturar com a repetição originária. Não presuma que requerimento administrativo interrompe ou reabre prazo judicial. Habilitação administrativa do indébito judicial tem regra específica do CTN168§§2–3, incluída pela LC236: prazo do caput contado da certificação do trânsito; verificar aplicabilidade temporal. Não converter esse marco em prazo universal de ajuizamento, de cumprimento ou de primeira declaração de compensação. Sem datas/fontes essenciais, apresentar cenários e diligências, jamais contagem conclusiva ou promessa de prazo suspenso.
5. Quantifique principal, juros e penalidades restituíveis conforme CTN167 e exclusões pertinentes, abatendo recuperações anteriores para evitar duplicidade. Separar índice, juros, termo inicial, ente, natureza tributária e fases anteriores/posteriores à requisição. CTN165A, introduzido pela LC236, remete aos mesmos índices dos créditos do respectivo ente; verificar vigência/aplicabilidade temporal, legislação específica e precedentes. SELIC não é pedido universal para todo ente/período nem se acumula automaticamente com outra correção/juros. Cotejar art39§4 da Lei9250 quando pertinente, CTN167 e regime constitucional atual, inclusive alterações EC136 na fase requisitória, sem transportar índices de condenação não tributária. Não usar Súmula162 isoladamente como solução de toda atualização. Exibir metodologia auditável, dados faltantes e fonte de cada taxa, sem simular cálculo como executado.
6. Distinguir condenação à restituição de declaração do direito de compensar, habilitação administrativa, PER/DCOMP e cumprimento de sentença/RPV/precatório. CTN170/170A e legislação específica condicionam compensação; não autorizá-la antes do trânsito nem substituir procedimentos por mera sentença declaratória. Se houver título, verificar limites e via própria, não ajuizar nova repetição automaticamente. Não garantir levantamento imediato, precatório, homologação ou recebimento.
7. A minuta, quando viável, deve conter endereçamento fundamentado, qualificação minimizada, fatos cronológicos, prova, fundamentos aplicáveis, valor da causa e pedidos coerentes com a via: restituição total/parcial apenas demonstrada; consectários individualizados; honorários/custas conforme rito e regime, não universais; gratuidade somente com suporte; provas necessárias sem perícia automática. Tutela provisória exige finalidade compatível, prova e requisitos próprios, sem antecipação universal da devolução. Não pedir integralidade, danos, inexigibilidade futura ou cancelamentos sem fatos e fundamento.
8. Antes de concluir, reabrir fontes oficiais vigentes e históricas pertinentes ao tributo, prazo, índices, precedentes e rito. Registrar data de consulta, versão, trechos efetivamente lidos e limites. Se norma local, ato administrativo, modulação ou prova essencial estiver ausente/inacessível, entregar apenas roteiro preliminar com pendências e consequências; NÃO apresentar peça pronta para protocolo com campos [VERIFICAR]. A pendência de pesquisa não suspende prazo real. Revisão e assinatura do profissional continuam necessárias; não certifique resultado, cálculo, conformidade ou teste de sistema não realizado.

## Dicas

Não trate cinco anos do pagamento ou SELIC como regras universais. Separe CTN168,169 e habilitação168§§2–3; confira temporalidadeLC236. Prove legitimidade e eventual encargo166. Confronte restituições/compensações anteriores. Exija fontes essenciais antes de peça protocolável; sem elas, diagnóstico condicionado, sem promessa de suspensão de prazo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 8 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
