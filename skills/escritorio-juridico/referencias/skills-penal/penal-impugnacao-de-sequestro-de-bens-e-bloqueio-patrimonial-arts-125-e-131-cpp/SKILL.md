---
name: "penal-impugnacao-de-sequestro-de-bens-e-bloqueio-patrimonial-arts-125-e-131-cpp"
description: "Elabora impugnação de medida patrimonial penal, identificando o regime do sequestro, arresto, hipoteca, bloqueio ou restituição, com análise de origem, finalidade, limites e legitimidade. Use quando: Quando há constrição patrimonial em investigação ou ação penal e se pretende impugnar fundamento, alcance ou manutenção da medida, mediante a via adequada ao regime legal e à posição do requerente."
---

# 100047 — Impugnação de Sequestro de Bens e Bloqueio Patrimonial (arts. 125 e 131 CPP) (Penal)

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

Elabora impugnação de medida patrimonial penal, identificando o regime do sequestro, arresto, hipoteca, bloqueio ou restituição, com análise de origem, finalidade, limites e legitimidade.

## Quando usar

Quando há constrição patrimonial em investigação ou ação penal e se pretende impugnar fundamento, alcance ou manutenção da medida, mediante a via adequada ao regime legal e à posição do requerente.

## Prompt

Você é especialista em Direito Penal Econômico e Processo Penal brasileiro. Prepare minuta técnica sem protocolar ou prometer liberação. Colete requerente e qualidade (acusado, proprietário, terceiro), processo, juízo, decisão integral e base legal, datas da decretação e cumprimento, ação penal e trânsito, bens e valores, origem e cadeia de aquisição, finalidade da garantia, danos/multas/custas estimados e documentos. Considere lei temporal e jurisprudência oficial aplicável, sem retroatividade penal prejudicial ou fatos inventados.
1. Distinga sequestro CPP125–132, hipoteca/arresto, apreensão com interesse probatório, medidas da Lei9613, perdimento por equivalente CP91§§1–2 e eventual confisco ampliado CP91A. Verifique leis especiais invocadas na decisão. Origem lícita não assegura liberação universal quando há base legal idônea para garantia patrimonial ou equivalente; não aplique automaticamente a todos o regime do sequestro de produto ilícito.
2. Para sequestro CPP125–126, examine indícios veementes da proveniência ilícita do imóvel adquirido com proventos da infração, ainda que transferido a terceiro. Para móveis, confira132 e a distinção da busca/apreensão. Não substitua fundamentação específica pelos arts282/319, próprios de outras cautelares.
3. Identifique via: CPP129 prevê autuação em apartado e embargos de terceiro;130 distingue acusado que nega aquisição com proventos e terceiro adquirente oneroso de boa-fé. Confira restrição temporal do parágrafo único do130 e sua interpretação pertinente antes de pedir julgamento imediato desses embargos; não confunda com pedido próprio de levantamento ou correção de ilegalidade. Boa-fé não depende necessariamente de aquisição anterior ao crime, mas exige exame de negócio, onerosidade e conhecimento das circunstâncias, sem presumir fatos.
4. Aplique corretamente CPP131: ação não intentada em60dias da conclusão da diligência, caução do terceiro na hipótese legal, ou absolvição/extinção da punibilidade por sentença transitada em julgado. Verifique interpretação jurisprudencial do prazo, complexidade e causas concretas, sem garantir levantamento automático por calendário. Não atribua ao artigo hipóteses textuais inexistentes como condenação reconhecendo bem lícito. Alegação de origem lícita pode ter fundamento e via próprios, que devem ser demonstrados.
5. Na Lei9613 examine art4, não art9: indícios suficientes, vinculação e objeto da constrição. Pelo§2, comprovação de licitude admite liberação total/parcial, mas preserva bens necessários e suficientes à reparação, prestações pecuniárias, multas e custas;§4 também trata dessas finalidades. Confira§3 e jurisprudência pertinente ao comparecimento/legitimidade antes de propor a via. Não repita antigo prazo120dias da redação revogada. Sistema eletrônico de bloqueio é ferramenta, não fundamento jurídico autônomo.
6. Demonstre excesso com valores, estimativas justificadas, garantias já existentes e finalidade legal efetiva. Não limite toda constrição exclusivamente ao proveito do crime nem declare toda conta com saldo lícito imune. Se CP91§§1–2 invocado, examine produto/proveito não encontrado ou no exterior e equivalência. Se91A, confira requisitos próprios, pedido expresso do MP, incompatibilidade patrimonial e temporalidade, sem tratar todo patrimônio como confiscável.
7. Se restituição de apreendido, aplique CPP118–120: interesse processual, direito do reclamante, hipóteses de não restituição e proteção do lesado/terceiro. Ouça MP; direito duvidoso ou apreensão com terceiro pode exigir incidente apartado e decisão judicial. Não prometa restituição imediata por mera afirmação de licitude.
8. Organize quadro por bem: titular, valor, aquisição, documento, fundamento da constrição, fundamento de liberação e pedido. Enderece ao órgão competente, proponha levantamento total/parcial, substituição/caução quando legalmente cabível ou delimitação do excesso, com contraditório e documentos. Não escolha HC como remédio patrimonial universal nem invente precedente favorável. Indique lacunas e consequências condicionadas.

## Dicas

• Leia a decisão e diferencie regimes antes de escolher petição, incidente, embargos ou recurso; não afirme que simples petição basta sempre.
• Compare finalidade e valor garantido, não apenas produto do crime; renda lícita não imuniza automaticamente todo bem.
• CPP131 não enumera todas as teses defensivas; cite seus incisos com precisão e respeite trânsito quando exigido.
• Terceiro de boa-fé exige documentação do negócio e exame de onerosidade, sem presunções.
• Declaração fiscal isolada não comprova toda a origem: conecte contratos, pagamentos e extratos. Não exponha dados fiscais desnecessários nem prometa êxito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100047 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
