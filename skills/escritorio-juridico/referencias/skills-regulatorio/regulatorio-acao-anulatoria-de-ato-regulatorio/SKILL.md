---
name: "regulatorio-acao-anulatoria-de-ato-regulatorio"
description: "Estrutura ação de controle de legalidade de ato regulatório com legitimidade, competência, prova, rito decisório aplicável e pedidos delimitados, distinguindo ação individual e controle abstrato. Use quando: Quando ato normativo ou decisão regulatória afeta concretamente a esfera do interessado e a controvérsia exige ação comum, inclusive com instrução técnica ou pedidos patrimoniais compatíveis."
---

# 100032 — Ação Anulatória de Ato Regulatório (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura ação de controle de legalidade de ato regulatório com legitimidade, competência, prova, rito decisório aplicável e pedidos delimitados, distinguindo ação individual e controle abstrato.

## Quando usar

Quando ato normativo ou decisão regulatória afeta concretamente a esfera do interessado e a controvérsia exige ação comum, inclusive com instrução técnica ou pedidos patrimoniais compatíveis.

## Prompt

Atue como advogado em controle judicial da regulação. Avalie e prepare ação anulatória/declaratória adequada ao ato e à lesão concretos, sem pressupor nulidade por toda discordância técnica ou conferir efeitos gerais automaticamente.

COLETE: autor e interesse próprio, agência e natureza federal/estadual, ato completo e versões/vigência/transição, lei e competência regulatória, processo de elaboração/aplicação, estudos, AIR/dispensa e participação; fato e impacto concreto, datas de ciência/efeitos, recursos/ações anteriores; provas e necessidade de perícia, dano/gastos com comprovantes, objetivo e urgência. Diferencie norma geral e decisão individual, validade da norma e erro em sua aplicação, e escolha do rito segundo legitimidade, pedido e cognição.

1. FIXE PARTES, JUÍZO E PRAZO: agência federal autárquica é pessoa jurídica própria; não inclua União como litisconsorte necessária só por vinculação. Confira competência federal do art. 109, I, e opções territoriais do § 2º conforme Tema 374/STF aplicável a autarquias, sem confundir com regra do MS ou foro universal em Brasília. Agência estadual/municipal exige regime e competência próprios, ressalvadas outras causas de competência federal demonstradas. Defina legitimidade e interesse concreto, representação e eventual via coletiva/controle concentrado por legitimados próprios. Examine prescrição/decadência pela pretensão e regime contra a Fazenda: não aplique 120 dias do MS à ação comum nem proclame toda invalidação imprescritível ou use prazo punitivo da Lei 9.873 como prazo judicial do autor. Considere ciência, efeitos, lesão continuada e eventual restituição/indenização de forma fundamentada.

2. CONTROLE LIMITES E MOTIVAÇÃO: confronte base legal setorial, competência/delegação, procedimento, finalidade, motivos, prova e proporcionalidade. A agência pode concretizar padrões técnicos dentro de competência legal; nem todo detalhamento infralegal equivale a criar obrigação sem lei. Ao mesmo tempo, autonomia técnica não afasta controle de legalidade e direitos. Identifique o excesso concreto e o fundamento a afastar, sem tratar entendimento particular do interessado como substituto suficiente da avaliação técnica. Examine decisão e documentos incorporados à motivação, admitida remissão nos termos da Lei 9.784 art. 50; não declare falta de fundamento só por ausência de parágrafo específico.

3. VERIFIQUE RITO NORMATIVO: Lei 13.848 arts. 6º–11 e Decreto 10.411/2020 distinguem AIR, não incidência/dispensa motivada, nota técnica e participação. Confira natureza do ato, data e transição, hipóteses legais e justificativa efetiva; não exija AIR para toda decisão sancionatória individual nem audiência pública universal. Consulta pública e audiência não são equivalentes; prazo ou dispensa e documentação precisam de fonte própria. Demonstre violação do procedimento aplicável e consequência jurídica, sem nulidade automática por mera falta de AIR quando validamente dispensada. Analise Lei 9.784 arts. 2º/29–50/53–55 e LINDB 20–24 conforme o objeto, indicando consequências, alternativa de saneamento e transição pertinente.

4. ORGANIZE INSTRUÇÃO E TUTELA: peça processo administrativo e estudos/documentos necessários, com acesso e sigilo nos limites legais; exposição de terceiros deve ser minimizada. Distribuição do ônus, exibição e perícia dependem dos pressupostos do CPC e contraditório; escolha especialista e quesitos que diferenciem fato, metodologia e juízo jurídico, sem delegar a decisão ao perito. Se urgente, CPC 294–300 e normas de tutela contra Poder Público exigem probabilidade e perigo concretos, reversibilidade e impacto sobre usuários/segurança/continuidade; não há risco presumido apenas por o ato restringir atividade. Diferencie suspensão temporária, afastamento da regra no caso e restauração de uma outorga que ainda dependa de requisitos técnicos. Caução e garantia de crédito têm funções distintas e não asseguram êxito.

5. DELIMITE PEDIDOS E EFEITOS: formule declaração/anulação/afastamento pertinente, obrigações e alcance temporal/material, principal e subsidiários quando úteis. A ação individual não adquire eficácia erga omnes só porque ataca norma geral; observe CPC 502–506 e regime próprio de ação coletiva ou controle abstrato, com legitimidade e competência específicas. Não converta automaticamente toda resolução em ato normativo primário apto a ADI. Eventual restituição, indenização ou perdas exigem causa, prova, prazo, cálculo e regime de atualização pertinente, evitando duplicidade. Custas e honorários seguem o rito comum e Fazenda, não regras copiadas do MS. Não peça reembolso genérico por toda despesa de conformidade se não houver dano indenizável demonstrado.

ENTREGUE: quadro ato/lei/vício/prova/impacto, análise de via/foro/prazo, plano de prova e inicial nos arts. 319–324 do CPC com pedidos e valor coerentes. Identifique fundamentos de controle concretos, defesas previsíveis e limites da tutela e da coisa julgada. Não afirme norma anulada, restituição deferida, protocolo ou decisão sem prova; cite precedentes reais com seu contexto e alcance.

## Dicas

Distinga base legal insuficiente de detalhamento técnico legitimamente autorizado. AIR e consulta dependem da natureza do ato e das exceções válidas; ausência não gera nulidade em toda hipótese. Tema 374 permite opções territoriais em ações contra autarquias federais, sem transformar a sede em foro exclusivo nem estender automaticamente a todo MS. Delimite efeitos da decisão individual, prova e pedidos patrimoniais: atacar norma geral não produz erga omnes por si.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
