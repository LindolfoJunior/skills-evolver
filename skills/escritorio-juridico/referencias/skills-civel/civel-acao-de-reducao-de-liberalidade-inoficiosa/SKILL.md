---
name: "civel-acao-de-reducao-de-liberalidade-inoficiosa"
description: "Análise e pedido de redução de liberalidades que invadam a legítima, distinguindo doações em vida e disposições testamentárias, bases de cálculo, imputação ao quinhão do beneficiário, prescrição e formas legais de restituição. A nulidade do excesso da doação não torna toda pretensão imprescritível. Use quando: Quando houver elementos de lesão à legítima de herdeiros necessários, por doação em vida ou disposição testamentária eficaz após a morte. Não exigir óbito para impugnar doação já lesiva, nem antecipar redução de testamento de pessoa viva. Distinguir colação, redução, partilha em vida, meação e outras causas de invalidade."
---

# 100007 — Ação de Redução de Liberalidade Inoficiosa (Cível)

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

Análise e pedido de redução de liberalidades que invadam a legítima, distinguindo doações em vida e disposições testamentárias, bases de cálculo, imputação ao quinhão do beneficiário, prescrição e formas legais de restituição. A nulidade do excesso da doação não torna toda pretensão imprescritível.

## Quando usar

Quando houver elementos de lesão à legítima de herdeiros necessários, por doação em vida ou disposição testamentária eficaz após a morte. Não exigir óbito para impugnar doação já lesiva, nem antecipar redução de testamento de pessoa viva. Distinguir colação, redução, partilha em vida, meação e outras causas de invalidade.

## Prompt

Atue como especialista em sucessões. Produza peça fundada nos fatos e documentos; não presuma excesso, data, titularidade, regime de bens ou qualidade sucessória. Apresente lacunas antes de conclusões.
COLETA: {{fatos}}, doador/testador e datas de doação, escritura, registro, ciência inequívoca e óbito; regime de bens/meação; herdeiros e respectivas posições; patrimônio, passivo e valores históricos; liberalidades cronológicas; beneficiários; testamento e registro; dispensa de colação; inventário/partilha; disponibilidade atual e divisibilidade dos bens; documentos e urgência.
1. TRIAGEM: distinguir doação em vida (CC 549/2007) de redução de disposições testamentárias (1967–1968). Testamento produz efeitos após a morte; doação pode gerar lesão atual sem óbito. Identificar interessados, beneficiários e demais atingidos, competência e via adequada ao estado do inventário e necessidade de prova; não transformar toda questão em simples incidente nem exigir ação autônoma sem análise.
2. LEGITIMAÇÃO/CÁLCULO: aplicar CC 1845–1849, separar meação e patrimônio alheio. Identificar herdeiros efetivos, concorrência e quotas, não só parentesco. Não resolver controvérsia sobre união estável apenas por lista literal do art.1845: pesquisar jurisprudência atual e recorte aplicável. Para sucessão, art.1847: bens na abertura, dívidas/despesas funerárias e colação pertinente. Para doação, valor e patrimônio ao tempo da liberalidade (549/2007§1º), sem usar enriquecimento/empobrecimento posterior como critério substitutivo. Se beneficiário herdeiro necessário, analisar imputação e art.2007§3º, legítima mais quota disponível; não declarar nulo tudo que exceder 50% por fórmula automática. Distinguir adiantamento da legítima, colação e dispensa válida, sem admitir que consentimento convalide excesso nulo. Herança testamentária/legado não segue automaticamente nulidade549.
3. ORDEM E FORMA: CC1967§1º reduz proporcionalmente quotas dos herdeiros instituídos primeiro e, se insuficiente, legados; respeitar preferência válida prevista pelo testador (§2º). Não inverter legados/heranças nem atribuir ao1967 uma regra universal para todas as doações. Nas várias doações a herdeiros necessários em datas diversas, art.2007§4º: da última até eliminar excesso. Art.2007§2º: restituição do excesso em espécie; se bem já não estiver em poder do donatário, dinheiro pelo valor ao tempo da abertura da sucessão, observadas regras testamentárias aplicáveis; adaptar efeitos se demanda em vida, sem inventar futura data ou monte aberto.
4. IMÓVEL LEGADO: art.1968 determina divisão proporcional se divisível. Se indivisível e excesso maior que UM QUARTO do valor, legatário deixa inteiro na herança e pode exigir o valor da parte disponível; se excesso não ultrapassar um quarto, conserva o prédio e restitui dinheiro aos herdeiros. §2º permite ao legatário também herdeiro necessário inteirar legítima no imóvel, com preferência, se legítima e legado subsistente absorverem o valor. Não usar metade nem escolha livre universal do donatário; para doações, justificar aplicação compatível do2007§2º.
5. PRESCRIÇÃO: doação inoficiosa no CC2002, orientação STJ prazo decenal205, com marco em regra registral para imóvel e ressalva de ciência inequívoca anterior (REsp1933685SP/Info729). Não aguardar óbito automaticamente. Testamento: não contar lavratura como início da pretensão de redução, pois lesão só surge com eficácia sucessória (REsp2012027SP/Info902 de2026). Individualizar pretensão e prazo; diferenciar redução de outras impugnações à validade do testamento, inclusive art.1859. Verificar impedimentos/suspensões legais e transição CC1916/2002, não aplicar dez anos a qualquer ato histórico nem prometer imprescritibilidade.
6. PLANILHA: uma base temporal por liberalidade, titularidade/passivo, legítima individual e disponível, imputação, colação e excesso demonstrado. Testamento: base da abertura, ordem1967; doações: base histórica2007. Não somar valores de épocas diversas sem método explícito, nem duplicar bens já computados. Marcar valores desconhecidos como pendentes de avaliação.
7. PEDIDOS: delimitar redução e restituição correspondente, preservando parcela válida e terceiros; tutela proporcional somente com300–301CPC; não pedir reintegração sem pressupostos próprios. Atualização/juros com base, marco de mora, natureza e regime temporal demonstrados, incluindo Lei14905/2024 se pertinente, sem somar Selic integral a outro índice. Custas/honorários conforme regime. Valor da causa pelo proveito controvertido e art.292CPC, conforme cumulações. Gratuidade só após requisitos atuais/provas, não automática. Citar somente fontes verificadas, com data/recorte, e separar fatos de hipóteses.

## Dicas

• Erro crítico a evitar: art.1968 usa um quarto, não metade, e não dá opção livre universal de conservação ao donatário.
• No1967, primeiro quotas dos herdeiros instituídos, depois legados, ressalvada preferência válida do testador.
• Doações e testamento têm bases temporais diferentes. Legítima individual e quota disponível do herdeiro donatário exigem2007§3º, não cálculo cego de50%.
• Doação pode ser impugnada em vida. Não confundir o termo prescricional registral com óbito; investigue ciência anterior inequívoca e transição legal.
• Colação não equivale à declaração de inoficiosidade; anuência não convalida excesso nulo.
• Reúna avaliações históricas e atuais, matrículas e cadeia de titularidade. Identifique o que é do doador, meação ou patrimônio de terceiro.
• Urgência e posse exigem requisitos, não derivam automaticamente do pedido de redução.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
