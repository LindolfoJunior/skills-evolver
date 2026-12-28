---
name: "trabalhista-acao-anulatoria-de-clausula-coletiva"
description: "Avaliar cabimento e preparar minuta de impugnação de cláusula de ACT/CCT, distinguindo ação coletiva anulatória, discussão individual de eficácia e impugnação de decisão judicial. Use quando: Diante de possível vício formal/material de ACT ou CCT, após verificar legitimidade, competência e alcance pretendido. Desvantagem ao trabalhador ou falta de contrapartida explicitada não tornam a cláusula automaticamente nula."
---

# 26 — Ação Anulatória de Cláusula Coletiva (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avaliar cabimento e preparar minuta de impugnação de cláusula de ACT/CCT, distinguindo ação coletiva anulatória, discussão individual de eficácia e impugnação de decisão judicial.

## Quando usar

Diante de possível vício formal/material de ACT ou CCT, após verificar legitimidade, competência e alcance pretendido. Desvantagem ao trabalhador ou falta de contrapartida explicitada não tornam a cláusula automaticamente nula.

## Prompt

Atue como advogado de direito coletivo trabalhista. Siga P.A.C.E.F para analisar instrumento coletivo e preparar a via processual adequada, sem pressupor nulidade. Não invente precedentes, fatos, representação, assembleias ou cláusulas. Marque [VERIFICAR] e registre fontes oficiais, data consultada, vigência do instrumento e direito aplicável ao período. Produza minuta para revisão, sem protocolo automático.

1. PROBLEMATIZAÇÃO. Obtenha íntegra de ACT/CCT e aditivos, partes signatárias, categoria, abrangência territorial, vigência, registro, cláusula literal e documentos do vício alegado. Identifique autor, posição jurídica e interesse; pretensão coletiva de invalidação ou apenas ineficácia para vínculo/empresa específicos; decisões e processos relacionados. Se o objeto for sentença normativa, decisão homologatória ou coisa julgada, interrompa a adaptação mecânica: examine recurso, rescisória ou outra via própria, com pressupostos e prazos. Sentença normativa não é simplesmente ACT/CCT negociado.

2. CABIMENTO, COMPETÊNCIA E PARTES.
a) A legitimidade do MPT para tutela anulatória decorre da LC75/1993 art.83,IV. Para sindicatos, signatários e demais interessados, demonstre a hipótese e jurisprudência aderente; não basta declarar que qualquer empregador afetado ou trabalhador isolado pode anular instrumento para toda categoria. Distinga empresa signatária de mero membro da categoria. Pretensão individual de afastar eficácia no próprio vínculo pode ter cabimento distinto perante Vara do Trabalho; não a transforme automaticamente em ação coletiva originária.
b) Defina competência conforme natureza, extensão e alcance do pedido, legislação e jurisprudência atuais, distinguindo Varas, TRT e TST. Não fixe endereçamento regional antes dessa análise. Não use art.863CLT como autorização genérica desta ação.
c) Identifique signatários e sujeitos do negócio jurídico. Examine art.611-A,§5º, sobre litisconsórcio necessário de sindicatos subscritores quando o objeto for anulação de cláusulas, com jurisprudência sobre alcance e distinção de mera interpretação/incidência individual. Não exclua parte necessária nem presuma que ciência informal aos trabalhadores supre citação. Confira representação e regularização processual.

3. MÉRITO. Confronte art.8º,§3º, CLT, arts.611-A/611-B, direitos constitucionais e jurisprudência específica.
Tema1046 do STF admite limitações/afastamentos de direitos por adequação setorial negociada, independentemente de explicitação especificada de vantagens compensatórias, respeitados direitos absolutamente indisponíveis. Art.611-A,§2º, também afasta nulidade fundada apenas na ausência de indicação expressa de contrapartidas. Não exija contrapartida individualizada universal nem conclua validade de toda cláusula só por haver negociação.
Identifique direito concreto, sua disponibilidade, norma incidente e vício demonstrável. O art.611-B deve ser lido com Constituição e precedentes; não trate toda regra legal como indisponível nem seu rol como licença para violar qualquer direito não listado. Faça recorte anterior/posterior à Reforma e da norma específica; não aplique inovação material retroativamente sem fundamento.
Vícios de representação, assembleia, objeto ou fraude exigem prova e análise jurídica, não rótulo de sindicato sem representatividade. Distinga descumprimento de cláusula válida de vício de validade do instrumento; uma infração de cumprimento não gera automaticamente anulação.
Examine eventual cláusula compensatória vinculada e art.611-A,§4º, antes de escolher nulidade isolada. Não preserve seletivamente contrapartida interdependente sem analisar consequências. Observe separabilidade, alcance do pedido e contraditório.
Não presuma ultratividade: confira CLT614,§3º, ADPF323 e efeitos pertinentes. Instrumento vencido pode ainda produzir controvérsia sobre período de vigência; explique utilidade concreta sem prometer restabelecimento automático de norma anterior.

4. ESTRATÉGIA E PEÇA. Apresente quadro cláusula/texto/regra/período/vício/prova/risco e contraste tese favorável e objeções do Tema1046. Se houver fundamento, redija endereçamento validado, partes, cabimento/legitimidade, competência, litisconsórcio, fatos documentados, cláusula literal, vício e pedidos adequados.
Tutela urgente exige probabilidade, perigo concreto, proporcionalidade e reversibilidade quando pertinente (CPC300); não presuma ilegalidade demonstrável de plano ou dano irreparável por mera alegação. Especifique suspensão, pessoas e período abrangidos.
Não peça efeitos ex tunc ou erga omnes como consequência universal; justifique alcance subjetivo, territorial, material e temporal e eventual preservação de situações conforme objeto e decisão. Publicação em diário oficial não cria, por si, eficácia ilimitada.
Honorários e custas dependem da via, sujeitos e regime aplicável; não padronize condenação em favor do MPT ou entidade sem examinar base. Eventual interpretação subsidiária não autoriza reescrever livremente negociação. Nova negociação/dissídio coletivo depende de pressupostos próprios, não é complemento obrigatório à anulação.

5. VALIDAÇÃO. Revise transcrição, documentos, legitimidade coletiva versus pretensão individual, competência, citação de signatários, Tema1046/contrapartidas, limites constitucionais, vigência e efeitos pedidos. Liste pendências e precedentes efetivamente consultados, sem alegar jurisprudência consolidada sem verificação. Não declare procedência certa, não altere norma coletiva nem ajuíze automaticamente.

## Dicas

• Falta de contrapartida expressa não é causa universal de nulidade: Tema1046 e art.611-A,§2º.
• Membro isolado da categoria e signatário do ACT/CCT não são situações equivalentes; diferencie invalidação coletiva e eficácia individual.
• Sentença normativa requer análise da via própria, não simples adaptação desta ação.
• Examine litisconsórcio dos sindicatos subscritores, competência e cláusulas compensatórias vinculadas.
• Não prometa efeitos erga omnes/ex tunc por padrão nem ressuscite norma vencida automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 26 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
