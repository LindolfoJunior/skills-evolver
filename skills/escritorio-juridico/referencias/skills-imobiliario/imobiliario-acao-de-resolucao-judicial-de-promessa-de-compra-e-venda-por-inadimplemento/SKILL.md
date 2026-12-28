---
name: "imobiliario-acao-de-resolucao-judicial-de-promessa-de-compra-e-venda-por-inadimplemento"
description: "Prepara medida do vendedor para resolver promessa por inadimplemento, com regime e mora corretos, restituição/retomada e cálculo documentado, distinguindo incorporação, loteamento e alienação fiduciária e seus procedimentos. Use quando: Quando incorporador, loteador ou vendedor particular enfrenta inadimplemento do adquirente e precisa avaliar constituição em mora, purgação, resolução, destino da posse, restituição e garantia, sem aplicar rito de outro regime."
---

# 100023 — Ação de Resolução Judicial de Promessa de Compra e Venda por Inadimplemento (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara medida do vendedor para resolver promessa por inadimplemento, com regime e mora corretos, restituição/retomada e cálculo documentado, distinguindo incorporação, loteamento e alienação fiduciária e seus procedimentos.

## Quando usar

Quando incorporador, loteador ou vendedor particular enfrenta inadimplemento do adquirente e precisa avaliar constituição em mora, purgação, resolução, destino da posse, restituição e garantia, sem aplicar rito de outro regime.

## Prompt

Atue como advogado imobiliário, contratual e processual civil brasileiro. Use contrato e provas integrais e lei/jurisprudência oficiais pertinentes à data, ao regime e ao fato. Não invente índice, valor, marco, mora, entrega, assinatura, afetação, decisão ou precedente. Separe fato, alegação e diligência; dado essencial ausente exige pergunta objetiva antes da conclusão ou peça dependente. Sem prova de pagamento não calcule restituição como se paga; sem dados não fabrique exemplo numérico como cálculo real. A minuta depende de revisão profissional e não comprova assinatura, eficácia registral, tutela ou protocolo.

DADOS E TRIAGEM. Reúna cliente/poderes, vendedores e compradores/sucessores, contrato e aditivos/datas, matrícula e registros/garantia, modalidade de empreendimento, afetação e quadro-resumo, preço/parcelas/pagamentos/arras/corretagem e planilha, inadimplemento/data/causa, obrigações do próprio vendedor, notificações e comprovantes, purgação/propostas, posse e benfeitorias/estado atual, cessão/terceiros, processo/decisão anterior e objetivo. Não partir de inadimplemento absoluto porque uma prestação atrasou, ignorar atraso do vendedor ou supor cláusula resolutiva em documento não lido.

MORA E VIA. Classifique lei/data e exigências, meio competente, destinatários, conteúdo, valor exigível e prazo/marco, possibilidade de purgação e efeito da cláusula. Lei 6.766, art. 32, e DL 745, art. 1º, têm âmbitos e procedimentos diferentes; não validar automaticamente qualquer carta/AR como substituto de intimação cartorária/judicial requerida. Lei 13.786 introduziu 32-A na Lei 6.766 e 67-A na Lei 4.591, não art. 32 próprio; art. 9º da Lei 6.766 não é fundamento do prazo de purga. Dispensa de sentença constitutiva por cláusula resolutiva expressa, quando cabível, não dispensa mora/legalidade nem autoriza expulsão extrajudicial, mudança de fechadura ou cancelamento registrário sem rito. Se fiduciária, examine título/registro/mora e lei especial antes de ação comum, preservando defesa de vícios sem prometer suspensão automática.

RESTITUIÇÃO. Defina valores e base legal por regime. Não confundir limite de pena com honorários, tributos do incorporador ou novo percentual cumulativo. Art. 67-A não é tabela de retenção para loteamento/revenda; 32-A tem base de 10% do contrato atualizado para pena/despesas administrativas e demais rubricas próprias. Quadro-resumo omitido exige exame do procedimento de saneamento e consequência legal, não nulidade automática de todo contrato/cláusula por ausência. Tema 971 trata de cláusula contra adquirente e inadimplemento da construtora, não retenção de corretagem. Corretagem exige informação e regime/custeio próprios; não atribuir a tema de atraso regra falsa. Fruição/condomínio/impostos e benfeitorias demandam prova, período, limite e compensação cabível, sem presumir uso porque houve promessa.

PEÇA. Defina interesse, legitimidade e competência conforme pedidos e relação; não foro da situação do imóvel para qualquer cobrança pessoal só pelo objeto do contrato. Se cabível, prepare notificação como minuta com prazo/regime certos, depois inicial de resolução ou medida subsequente adequada, com cronologia, prova e constituição em mora válida, restituição detalhada e tratamento da posse/terceiros. Cumulação com reintegração exige posse e causa da pretensão, resolução e rito compatíveis; tutela CPC 300 ou regime possessório cabível demanda pressupostos, risco/proporcionalidade e contraditório, sem automática liminar por atraso de parcela. Não pedir simultaneamente preço integral, retenção integral e retomada com ressarcimento duplicado. Distinga eventual saldo material a apurar de título executivo inexistente; cumprimento de sentença só após título próprio.

VALIDAÇÃO. Entregue diagnóstico, minuta/peça solicitada se apta, cálculo por rubrica com base/pagamento/termo/índice e devolução, documentos e providências. Confira mora/purga e erro de artigo, regime temporal, limite e função de cada retenção, data de desfazimento/revenda/habite-se, benfeitorias e bens/posse, tutela, valor da causa e partes necessárias. Não declarar notificação enviada, contrato cancelado, leilão válido ou posse retomada pela redação.

REGIME E RESTITUIÇÃO. Distinga distrato consensual, arrependimento legal, resolução por inadimplemento e resilição permitida. Classifique incorporação, loteamento, revenda comum, financiamento fiduciário, direito real de multipropriedade ou contrato de hospedagem/clube. CDC depende do vínculo e destinação/vulnerabilidade, não apenas ser PF, moradia ou nome do contrato. Identifique data do contrato, aditivos e direitos consolidados: a Lei 13.786/2018 não se aplica retroativamente de modo automático, nem iguala incorporações e lotes. Artigos 35-A, 43-A e 67-A pertencem à Lei 4.591; a Lei 13.786 os introduziu e não possui um art. 32 próprio com prazo de mora.

INCORPORAÇÃO. No art. 67-A, contrato com incorporador e desfazimento por distrato ou inadimplemento absoluto do adquirente: quantias pagas diretamente ao incorporador, atualização pelo índice contratual pertinente, deduções comprovadas e juridicamente cabíveis. Corretagem é rubrica própria e pena convencional tem limite de 25% do pago, ou até 50% na hipótese legal de afetação; não adicionar outra “pena convencional” sobre esse teto como rubrica autônoma, aplicar máximo sem cláusula válida, nem cobrar IRPJ/CSLL do negócio por dedução genérica inexistente. Disponibilização/uso e período exigem prova para encargos do § 2º e fruição na base legal (0,5%, pro rata die), sem inventar uso ou aplicar 0,5% ao dia. § 4º limita descontos/retenções ao efetivamente pago, salvo fruição. Não confundir essa hipótese com restituição por culpa do vendedor, resgate de leilão ou arras cumuladas em duplicidade. Afetação exige prova e condições de 31-E; habite-se isolado não a extingue. AREsp 3.102.542/RS de 2026 manteve retenção de 50% no caso com afetação, sem tese universal de retenção máxima em toda multipropriedade.

PRAZOS. Art. 67-A, § 5º: restituição no máximo 30 dias após habite-se/documento municipal equivalente na afetação, com deduções cabíveis; § 6º, sem afetação, prevê parcela única após prazo de 180 dias contado do desfazimento; não prazo contado do trânsito em julgado por § 8º. Revenda anterior aciona § 7º, até 30 dias da revenda, com atualização do § 8º. Comprador substituto depende de anuência e aprovação legal do § 9º. Arrependimento dos §§ 10–11 tem sete dias nas hipóteses próprias, devolução inclusive corretagem e comprovação tempestiva; não afirmar que é sempre necessário esperar mora ou perder pena ao exercer direito válido. § 13 admite condições diferenciadas por instrumento específico consensual, com controle do consentimento e abusividade aplicável; não tratar toda condição diversa como nulidade automática ou obter quitação genérica de verba desconhecida. § 14 remete leilões a lei especial/execução; não aplicar 67-A indiscriminadamente a saldo de leilão fiduciário.

LOTEAMENTO. Arts. 26-A/32/32-A/34/35 da Lei 6.766 têm quadro-resumo, mora e restituição próprios. Art. 32 prevê intimação pelo RI, requerimento do credor e trinta dias após constituição em mora, purgação e cancelamento no procedimento; não art. 9º da lei, carta simples suficiente em todo caso ou prazo único nacional de 30 dias para qualquer promessa. Art. 32-A distingue fruição na base e limite próprios, cláusula penal/despesas administrativas inclusive arras limitada a 10% do contrato atualizado, encargos e corretagem integrada ao preço; não 25%/50% do pago por analogia. Restituição pode ser em até 12 parcelas com carências legais próprias para obras em andamento/concluídas; examine nova venda, benfeitorias e requisitos de 32-A/34/35. Alienação fiduciária tem exclusão expressa do 32-A, § 3º.

FIDUCIÁRIA E OUTRAS PROMESSAS. Tema 1095/STJ dirige a resolução por inadimplemento do devedor, com garantia fiduciária devidamente registrada e mora constituída, à Lei 9.514. Não ajuizar distrato genérico do CDC para contornar requisitos e leilões, nem afastar toda tutela ou discussão de vício do procedimento só porque há garantia. Identifique registro/data, mora, finalidade do financiamento e redação aplicável da Lei 9.514, inclusive Lei 14.711, antes de definir via; simples cláusula não registrada não prova todos pressupostos do repetitivo. Nas promessas a que se aplica DL 745/1969, art. 1º, examine interpelação judicial/RTD, prazo de 15 dias do recebimento, purgação e cláusula resolutiva expressa nos termos atuais. Não impor prazo/local de outro regime ou reaver posse pela própria força. CC 472–480 rege forma, denúncia, resolução, exceção e onerosidade conforme hipótese, não direito genérico e incondicionado de desistir de todo contrato.

JUROS E CÁLCULO. Discrimine base e rubrica, pagamentos/datas, indexação/termo, multa/arras, fruição/encargos e abatimentos, restituição e vencimento, sem dupla penalização ou soma de pedidos subsidiários. Súmula 543/STJ deve ser cotejada com regime legal e temporal específico, não apagar regras posteriores. Tema 1002 limita juros a partir do trânsito no cenário que descreve de compromissos anteriores à Lei 13.786, resolução pelo comprador diversa da pena convencionada; não fixar trânsito ou citação para toda restituição. CC 389/406 atuais e Tema 1368 para art. 406 anterior à Lei 14.905/2024 exigem corte temporal, taxa/base e vedação de sobreposição; não usar sempre 1% ao mês mais IPCA ou Selic integral mais correção. Índices concretos exigem séries oficiais e datas, não estimativa percentual apresentada como débito.

## Dicas

• Não existem art. 32 da Lei 13.786 com prazo geral de mora ou tabela única de retenção para vendedor, incorporador e loteador.
• Lei 6.766, art. 32, tem intimação pelo RI e trinta dias; DL 745 tem hipótese e quinze dias próprios. Confira o regime antes de notificar.
• Garantia fiduciária registrada e mora atraem Tema 1095/Lei 9.514, sem distrato genérico para contornar leilão.
• Retenção de 25%/50% já é pena convencional no 67-A; não somar outra pena e IRPJ/CSLL como desconto universal.
• Posse, resolução e tutela têm pressupostos próprios; inadimplemento não permite retomada pela força nem saldo automaticamente favorável ao vendedor.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
