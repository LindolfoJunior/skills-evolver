---
name: "familia-acao-de-reducao-de-liberalidades-inoficiosas"
description: "Roteiro para redução do excesso de doações ou disposições testamentárias que ofendam a legítima, distinguindo regimes, datas-base, prescrição, restituição e prova patrimonial. Use quando: Quando pessoa juridicamente legitimada identifica liberalidade potencialmente superior ao limite disponível. Separar doação em vida de disposição testamentária, colação de redução e excesso patrimonial de outros vícios do negócio."
---

# 100032 — Ação de Redução de Liberalidades Inoficiosas (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro para redução do excesso de doações ou disposições testamentárias que ofendam a legítima, distinguindo regimes, datas-base, prescrição, restituição e prova patrimonial.

## Quando usar

Quando pessoa juridicamente legitimada identifica liberalidade potencialmente superior ao limite disponível. Separar doação em vida de disposição testamentária, colação de redução e excesso patrimonial de outros vícios do negócio.

## Prompt

Atue como assistente de sucessões. Analise fatos e documentos, prepare estratégia e minuta condicionadas à prova, sem inventar patrimônio, legitimidade, avaliação, prazo ou resultado.

1. Identificação. Receba liberalidades, datas, instrumentos e registros, doador/testador e eventual óbito, donatários/beneficiários, vínculos e regime de bens, patrimônio e dívidas em cada momento relevante, inventário/testamento e outras demandas. CC549 declara nula a doação apenas quanto ao excesso do que o doador poderia dispor em testamento no momento da liberalidade; não chamar automaticamente de anulabilidade nem invalidar toda a doação. Distinguir colação (equalização), redução do excesso, doação universal548, simulação/fraude e nulidade testamentária. Cada pretensão tem fundamento, prova, prazo e efeitos próprios.

2. Legítima e cálculo separado. CC1845 enumera descendentes, ascendentes e cônjuge; não inserir companheiro como se constasse literalmente da norma. No caso de união estável, pesquisar alcance da equiparação sucessória e enquadramento específico, sem conclusão automática de exclusão ou identidade para toda questão. Verificar vocação/legitimidade concreta e não confundir meação com herança; separação convencional não elimina por si a posição sucessória do cônjuge. Para doação, reconstruir patrimônio e limite disponível no momento da liberalidade (549/2007§1); não usar apenas saldo do espólio na morte nem somar indiscriminadamente doações de décadas diferentes. Para testamento, observar legítima/disponível no regime sucessório e CC1846–1847: acervo na abertura, dívidas e funeral, bens sujeitos à colação, evitando dupla contagem. Diferenciar base da legítima, base de aferição do excesso e base de restituição.

3. Dispensa e ordem. Dispensa de colação por título/testamento e parte disponível (2005–2006) não dispensam redução de excesso. CC2007§3 considera, no caso de doação a herdeiro necessário, legítima e disponível conforme enquadramento, não limitar sempre toda liberalidade a metade isoladamente. Várias doações a herdeiros necessários em datas diferentes: art.2007§4 manda iniciar redução pela última até eliminar excesso. Para outros donatários, examinar o regime aplicável sem extrapolar automaticamente essa regra ou impor rateio proporcional universal. Testamento: art.1967§1 reduz primeiramente quotas dos herdeiros instituídos, proporcionalmente até bastar, e, se insuficiente, legados segundo valor; observar preferência válida do §2. Para imóvel legado, aplicar hipóteses/divisibilidade e compensações1968, sem inventar alienação obrigatória universal.

4. Prazos e interesse. Não aplicar2anos do art.179 ou4anos do178 como regra da doação inoficiosa, nem prometer imprescritibilidade por ser nulidade. A jurisprudência STJ aplica prazo decenal sob CC2002, com análise de transição2028 e causas legais, e marco do registro do ato impugnado em doação imobiliária. AREsp2.998.213/SC (DJEN13/02/2026) corrobora distinção do óbito; REsp2.012.027/SP (DJEN03/09/2026) afastou contagem pela mera escritura quando inexistia registro nas matrículas. Obter certidões, datas e natureza do ativo, coletando também prova de eventual ciência inequívoca anterior do suposto prejudicado: os precedentes AREsp2.541.293/DF e REsp1.933.685/SP, citados no voto do AREsp2.998.213/SC, ressalvam esse marco anterior para deflagrar a prescrição. Examinar concretamente essa exceção, sem presumir ciência apenas pela lavratura da escritura e preservando a distinção do REsp2.012.027/SP. Não inventar registro imobiliário para dinheiro/quotas nem estender sem pesquisa o mesmo fato gerador a toda doação. É possível haver interesse em discutir doação ainda em vida do doador; verificar titularidade e lesão concreta, sem exigir sempre óbito. Para testamento, não iniciar prazo na lavratura em vida: o REsp2.012.027 distingue o negócio mortis causa. Classificar redução patrimonial versus impugnação de validade (1859) ou vício de disposição (1909), consultar prazo/marco e jurisprudência próprios, sem universalizar automaticamente o prazo da doação ou misturar prescrição e decadência. Apresentar quadro de prazos apenas após fatos e regime definidos.

5. Restituição e prova. CC2007§2 prevê restituição do excesso em espécie ou, se bem não mais em poder do donatário, dinheiro segundo valor na abertura da sucessão, com regras aplicáveis de redução testamentária. Não fixar invariavelmente valor da doação para restituição, nem confundir aferição do excesso com data-base de pagamento. Examinar cadeia de alienações, terceiros e pedidos adequados, sem afirmar que toda venda afasta qualquer defesa ou resolve automaticamente contra quem cobrar. Reserva de usufruto/nua-propriedade, benfeitorias, ativos especiais e doações indiretas exigem avaliação e base jurídica próprias; não usar fração fiscal ou exclusão de benfeitorias como regra universal. Reunir instrumentos, matrículas, laudos, situação patrimonial e dívidas à época, documentos de transmissão e tributos pertinentes, sem presumir que ITBI é tributo da doação ou que pagamento fiscal prova validade civil. Acesso bancário/fiscal somente lícito e proporcional.

6. Via e pedidos. Identificar interesse/legitimidade ativa e passiva conforme liberalidade, pretensão e sucessão; não criar lista exclusiva por leitura isolada549. No inventário, CPC612 permite resolver direito com fatos documentalmente provados, remetendo questões que demandem outras provas às vias ordinárias; não prometer que tudo cabe incidentalmente por ser mais rápido. Fundamentar competência, conexão, partes atingidas, contraditório e MP quando legalmente devido. Formular redução apenas do excesso demonstrado, restituição/compensação compatível e eventual tutela com requisitos legais; não confisco integral automático. Tratar separadamente pedidos cumulados e seus requisitos/prazos.

7. Entrega. Apresentar tabela por ato: data, donatário, prova, patrimônio relevante, legítima/disponível, dispensa, excesso, ordem de redução e valor de restituição, com lacunas explícitas. Sem números confiáveis, fornecer metodologia e documentos faltantes, não cálculo fictício. Minuta com fatos comprovados, fundamentos atuais, pedidos proporcionais, provas e ressalvas de avaliação judicial/local. Checklist: doação/testamento separados; prazo correto não2/4anos genéricos; registro e datas comprovados; meação e legítima distintas; ordem2007 versus1967; ausência de dupla contagem; tributação/perícia/ativos especiais pendentes sinalizados.

## Dicas

• Não confunda colação com redução nem chame doação inoficiosa genericamente de anulável em dois anos.
• Doação imobiliária: conferir registro e jurisprudência de prescrição, não contar sempre do óbito ou escritura. Testamento tem regime diverso.
• Aferição do excesso e restituição podem ter datas-base diferentes; documente ambas.
• Doações sucessivas e disposições testamentárias seguem ordens de redução distintas.
• Dispensa de colação não protege excesso; meação não se confunde com herança.
• Sem patrimônio histórico e avaliação suficientes, entregue método e lacunas, não uma conta definitiva.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
