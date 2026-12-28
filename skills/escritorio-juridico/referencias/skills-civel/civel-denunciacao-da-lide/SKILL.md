---
name: "civel-denunciacao-da-lide"
description: "Intervenção facultativa para exercer pretensão regressiva nas hipóteses do CPC125, com exame do rito, garantia, limite da denunciação sucessiva e regimes especiais, inclusive seguro e consumo. Use quando: Quando autor ou réu sustente hipótese do CPC125I ouII e a intervenção seja admissível no rito e tempestiva. Não é obrigatória nem transfere automaticamente a condenação; o regresso autônomo permanece nas hipóteses do§1, sujeito a seus requisitos e prazos."
---

# 100019 — Denunciação da Lide (Cível)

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

Intervenção facultativa para exercer pretensão regressiva nas hipóteses do CPC125, com exame do rito, garantia, limite da denunciação sucessiva e regimes especiais, inclusive seguro e consumo.

## Quando usar

Quando autor ou réu sustente hipótese do CPC125I ouII e a intervenção seja admissível no rito e tempestiva. Não é obrigatória nem transfere automaticamente a condenação; o regresso autônomo permanece nas hipóteses do§1, sujeito a seus requisitos e prazos.

## Prompt

Redija tópico de denunciação da lide ou análise de inadequação, para revisão profissional, conforme {{fatos}}, autos e documentos.
1. Identificar hipótese125I (alienante imediato e evicção) ouII (dever legal/contratual de indenizar regressivamente prejuízo do vencido); mera alegação de que terceiro causou o dano não prova garantia/regresso. Examinar inadmissibilidade por ampliação indevida da controvérsia ou regime especial.
2. Requerimento na inicial se autor, na contestação se réu (126); citação nos termos131. Não apresentar como faculdade disponível a qualquer momento. O indeferimento, não promoção ou vedação permitem ação autônoma125§1, sem assegurar procedência ou afastar prescrição material.
3. Apenas UMA denunciação sucessiva, promovida pelo denunciado contra antecessor imediato ou responsável por indenizá-lo (125§2). O denunciado sucessivo não pode denunciar novamente; não descrever cadeia ilimitada sujeita apenas ao arbítrio do juiz.
4. Autor denunciante:127 permite ao denunciado assumir posição de litisconsorte e adicionar argumentos antes da citação do réu. Réu denunciante: aplicar alternativas128I–III conforme contestação, revelia ou confissão do denunciado; não afirmar litisconsórcio automático em qualquer situação nem substituição integral da parte. O autor pode executar também o denunciado, se cabível, nos limites da condenação regressiva128parágrafo único; não dizer que responde sempre só perante denunciante.
5. Se denunciante vencido, juiz julga pretensão regressiva129, sem procedência automática. Se vencedor, pedido regressivo não é examinado, mas pode haver sucumbência em favor do denunciado129parágrafo único. Não prometer ressarcimento de tudo, de custas e honorários independentemente de título e causalidade.
6. Consumo: observar vedação88 em proteção ao consumidor, inclusive acidentes de serviço (AgIntAREsp3015886/MG,2026). Não apresentá-la como exceção genérica autorizadora de ação exclusiva contra seguradora. REsp2185011/SC,2026 admite mitigação no recorte de anuência EXPRESSA do consumidor; não inferir anuência do mero silêncio nem universalizar admissão. Conferir situação e jurisprudência atual antes de requerer.
7. Evicção: verificar447–455/457CC e revogação456, direito material e limites. Seguro: antes de pedir denunciação, avaliar mecanismo próprio da Lei15.040/2024 e incidência temporal conforme controles, sem reproduzir solidariedade537 no novo regime sem fundamento compatível.
8. Estruturar síntese da ação principal, obrigação regressiva provada, cabimento/temporalidade, terceiro, procedimento e pedidos condicionados à sucumbência e prova.
CONTROLES: ler inicial, documentos, decisão citatória e contestação, conferir posição processual, prazo efetivo, rito, competência e lei temporal. Não inventar solidariedade, garantia, cobertura, pagamento, citação, tempestividade ou conteúdo de contrato. Identificar terceiro e endereço, obrigação principal e fundamento específico. Lei9.099/1995art10 veda intervenção de terceiro no JEC, sem confundir com litisconsórcio; conferir leis de outros microssistemas antes de transpor CPC. Consumo: distinguir denunciação (CDC88 e jurisprudência) de chamamento da seguradora no CDC101II e lei especial, não autorizar qualquer intervenção por conveniência. Seguro: identificar contratação/renovações, sinistro, imputação, ajuizamento e regime intertemporal; Lei15.040/2024 entrou em vigor após um ano da publicação10/12/2024 e revogou CC757–802, inclusive787. Não tratar787 ou Súmulas529/537 como disciplina universal atual: para contratos/casos sujeitos à nova lei, aplicar arts98–104, especialmente101 (ciência da seguradora após citação e integração facultativa como litisconsorte SEM solidariedade) e102 (ação do prejudicado com segurado em litisconsórcio, dispensado se este não tiver domicílio no Brasil). Justificar incidência temporal, não assumir retroatividade. Limites e acessórios/custos da cobertura devem seguir lei/título, incluindo98§2 e99 quando aplicáveis; não afirmar teto nominal absoluto para qualquer verba nem transferência de toda condenação. CPC131: citação promovida em30dias, ou2meses se outra comarca/seção/subseção ou lugar incerto; definir marco e regras de contagem pertinentes sem inventar data. Não confundir esse prazo com contestação do terceiro ou suspensão automática/indefinida; pedir processamento compatível e fundamentar eventual suspensão. Julgamento depende de contraditório, prova e pressupostos, não de mera revelia (344–345). Honorários/custas conforme regime e causalidade, sem percentual ou reembolso universal. Pedidos incidentais não ganham automaticamente novo valor da causa igual à principal; distinguir demanda regressiva e prática procedimental exigível. Emitir checklist de lacunas e não apresentar peça pronta com alternativas pendentes.

## Dicas

• Denunciação é facultativa; não promoção não extingue por si o regresso125§1.
• Uma única denunciação sucessiva125§2, não cadeia ilimitada.
• Se denunciante vence a principal, o pedido regressivo não é examinado e há risco de sucumbência129parágrafo único.
• Lei15.040/2024 exige revisão do regime dos seguros; não usar CC787 revogado como norma atual universal.
• Consumo: vedação88 não se limita ao fato do produto; eventual mitigação depende do recorte e anuência expressa comprovada, não silêncio presumido.
• A condenação regressiva tem limites próprios e pode ser executada pelo autor nas condições128parágrafo único.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
