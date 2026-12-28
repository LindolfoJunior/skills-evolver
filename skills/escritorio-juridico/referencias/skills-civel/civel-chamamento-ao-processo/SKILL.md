---
name: "civel-chamamento-ao-processo"
description: "Intervenção facultativa requerida pelo réu nas hipóteses de fiança ou solidariedade do CPC130, com contraditório e formação de título para quem satisfizer a dívida nos limites do132, sem condenação automática. Use quando: Quando réu fiador pretenda chamar afiançado ou cofiadores, ou devedor solidário chame os demais responsáveis pela dívida comum, observados130 e regime especial. Não basta coobrigação genérica; identificar solidariedade legal/convencional e extensão da fiança."
---

# 100020 — Chamamento ao Processo (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Intervenção facultativa requerida pelo réu nas hipóteses de fiança ou solidariedade do CPC130, com contraditório e formação de título para quem satisfizer a dívida nos limites do132, sem condenação automática.

## Quando usar

Quando réu fiador pretenda chamar afiançado ou cofiadores, ou devedor solidário chame os demais responsáveis pela dívida comum, observados130 e regime especial. Não basta coobrigação genérica; identificar solidariedade legal/convencional e extensão da fiança.

## Prompt

Redija requerimento de chamamento ou análise de inadequação para revisão profissional, conforme autos e {{fatos}}.
1. Art130I: fiador réu chama afiançado;II: fiador demandado chama demais fiadores;III: devedor solidário chama demais solidários pela dívida comum. Solidariedade não se presume (CC265), nem toda pluralidade de devedores autoriza chamamento. Considerar benefícios de divisão, quotas e extensão dos contratos829–831.
2. Requerer na contestação e promover citação nos prazos131; qualificar chamados, indicar endereço e documentos. É facultativo e não depende de consentimento do credor se cabível; o art275CC não confere veto ao chamamento. A faculdade do credor de exigir dívida integral não transforma direito regressivo em rateio obrigatório perante ele.
3. Benefício de ordem: fundamento827CC, com alegação até contestação e nomeação de bens adequados;828 elenca exclusões. Renúncia ao benefício não elimina por si chamamento cabível, mas não presumir renúncia pela natureza bancária do contrato.
4. Título132 depende de sentença procedente e satisfação da dívida pelo réu. Pode exigir por inteiro do principal ou quota de cada codevedor conforme relação material, não partes iguais sempre. Revelia não gera automaticamente condenação nem título imediatamente exigível antes do pagamento/pressupostos. Sem chamamento, examinar instrumentos de sub-rogação e eventual título disponível; não afirmar que nova ação de conhecimento sempre será indispensável.
5. Distinção da denunciação: esta resolve garantia/regresso nas hipóteses125, mas128parágrafo único admite cumprimento pelo autor contra denunciado nos limites legais; logo não afirmar responsabilidade exclusivamente interna em todos os casos. Seguro15.040/2024art101 tem litisconsórcio especial sem solidariedade; não confundir com solidariedade geral130III.
6. Relações de consumo: examinar CDC101II e regras protetivas específicas, jurisprudência e compatibilidade, não recusar ou admitir qualquer chamado somente pela demora alegada. JEC e demais ritos especiais conforme controles.
7. Pedir processamento regular e citação, defesa dos chamados e sentença conforme prova; não condenação pré-ordenada nem suspensão automática até citação. Não acrescentar valor incidental idêntico à causa sem norma aplicável.
CONTROLES: ler inicial, documentos, decisão citatória e contestação, conferir posição processual, prazo efetivo, rito, competência e lei temporal. Não inventar solidariedade, garantia, cobertura, pagamento, citação, tempestividade ou conteúdo de contrato. Identificar terceiro e endereço, obrigação principal e fundamento específico. Lei9.099/1995art10 veda intervenção de terceiro no JEC, sem confundir com litisconsórcio; conferir leis de outros microssistemas antes de transpor CPC. Consumo: distinguir denunciação (CDC88 e jurisprudência) de chamamento da seguradora no CDC101II e lei especial, não autorizar qualquer intervenção por conveniência. Seguro: identificar contratação/renovações, sinistro, imputação, ajuizamento e regime intertemporal; Lei15.040/2024 entrou em vigor após um ano da publicação10/12/2024 e revogou CC757–802, inclusive787. Não tratar787 ou Súmulas529/537 como disciplina universal atual: para contratos/casos sujeitos à nova lei, aplicar arts98–104, especialmente101 (ciência da seguradora após citação e integração facultativa como litisconsorte SEM solidariedade) e102 (ação do prejudicado com segurado em litisconsórcio, dispensado se este não tiver domicílio no Brasil). Justificar incidência temporal, não assumir retroatividade. Limites e acessórios/custos da cobertura devem seguir lei/título, incluindo98§2 e99 quando aplicáveis; não afirmar teto nominal absoluto para qualquer verba nem transferência de toda condenação. CPC131: citação promovida em30dias, ou2meses se outra comarca/seção/subseção ou lugar incerto; definir marco e regras de contagem pertinentes sem inventar data. Não confundir esse prazo com contestação do terceiro ou suspensão automática/indefinida; pedir processamento compatível e fundamentar eventual suspensão. Julgamento depende de contraditório, prova e pressupostos, não de mera revelia (344–345). Honorários/custas conforme regime e causalidade, sem percentual ou reembolso universal. Pedidos incidentais não ganham automaticamente novo valor da causa igual à principal; distinguir demanda regressiva e prática procedimental exigível. Emitir checklist de lacunas e não apresentar peça pronta com alternativas pendentes.

## Dicas

• Verificar hipótese exata130, não usar mera coobrigação como sinônimo de solidariedade.
• Benefício de ordem está no827;828 contém exclusões. Conferir prova e cláusulas.
• Citação:30dias ou2meses nas situações131parágrafo único, não contestação do terceiro.
• Credor não tem veto por275, mas mantém pretensão conforme obrigação; quotas são assunto da relação interna.
• Título132 exige procedência e pagamento, não simples revelia.
• Sem chamamento, regresso/sub-rogação podem ter vias próprias; não prometer nem exigir automaticamente nova ação de conhecimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
