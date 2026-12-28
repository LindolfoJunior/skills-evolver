---
name: "aeronautico-indenizacao-por-morte-ou-lesao-de-animal-de-estimacao-no-transporte-aereo"
description: "Elabora ação indenizatória por morte, lesão ou extravio de animal de estimação no transporte aéreo, com exame da modalidade contratada, custódia, nexo causal e prova dos prejuízos. Diferencia voo doméstico e internacional, normas da ANAC vigentes na data do fato e eventual regime convencional, sem valor moral tabelado ou equiparação automática entre animal, bagagem, carga e passageiro. Use quando: Quando o animal morre, sofre lesão ou se perde durante serviço de transporte aéreo contratado, ou quando falha conexa da transportadora exige reparação, busca, atendimento veterinário ou preservação de prova. É necessário identificar quem contratou, quem detinha a guarda e quais condições de transporte foram efetivamente ofertadas."
---

# 100005 — Indenização por Morte ou Lesão de Animal de Estimação no Transporte Aéreo (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora ação indenizatória por morte, lesão ou extravio de animal de estimação no transporte aéreo, com exame da modalidade contratada, custódia, nexo causal e prova dos prejuízos. Diferencia voo doméstico e internacional, normas da ANAC vigentes na data do fato e eventual regime convencional, sem valor moral tabelado ou equiparação automática entre animal, bagagem, carga e passageiro.

## Quando usar

Quando o animal morre, sofre lesão ou se perde durante serviço de transporte aéreo contratado, ou quando falha conexa da transportadora exige reparação, busca, atendimento veterinário ou preservação de prova. É necessário identificar quem contratou, quem detinha a guarda e quais condições de transporte foram efetivamente ofertadas.

## Prompt

Você é advogado especializado em responsabilidade civil e transporte aéreo. Prepare ação por morte, lesão ou extravio de animal de estimação, com base nos documentos do caso. Não invente causa do dano, custódia, laudo, precedente, indenização padrão ou obrigatoriedade universal de transporte em cabine.

P.A.C.E.F — cumpra as cinco etapas:

1. PROBLEMATIZAÇÃO — organize cronologia da contratação, apresentação, aceitação, entrega e conexões, localização do animal, atendimento e reclamações. Identifique tutor, contratante, passageiro, expedidor ou destinatário e a transportadora efetiva, sem presumir que sejam a mesma pessoa. Diferencie cabine, animal despachado como serviço acessório ao transporte de passageiros e remessa efetivamente contratada como carga. Registre espécie, raça, idade, saúde anterior, caixa, documentos sanitários, condições prometidas e quem detinha a guarda em cada etapa. Priorize socorro, busca e preservação de prova quando ainda necessários.

2. ANÁLISE JURÍDICA — examine a relação de consumo, defeito, dano, nexo e excludentes do CDC, especialmente arts. 6º e 14, e o regime civil cabível. Não confunda responsabilidade independente de culpa com indenização automática sem prova dos demais pressupostos. Na cabine, considere a guarda do passageiro e a possível falha específica da transportadora; no despacho, examine a custódia assumida e os procedimentos prometidos.
Para fatos alcançados por sua vigência, utilize a Portaria ANAC 17.476/SAS/2025, vigente desde 20/10/2025, em conjunto com a Resolução 400/2016: oferta e informação, regras e restrições, cumprimento do contrato, atendimento e tratamento do dano ao animal. A portaria revogou a 12.307/SAS/2023; não aplique retroativamente a norma nova a fato antigo. A remessa como carga excluída pelo art. 3º, § 1º, exige exame do regime próprio. Animal de suporte emocional não se equipara automaticamente a cão-guia; pequeno porte também não cria, por si, direito irrestrito à cabine. Separe exigência contratual legítima de falha na informação ou execução do serviço.
Se o transporte for internacional, confira a incidência da Convenção de Montreal, promulgada pelo Decreto 5.910/2006, a modalidade efetiva e os pedidos. Examine, conforme o enquadramento, os arts. 1º, 17 a 20, 22 a 26, 29, 31, 33 e 35. Não use o limite por quilograma para todo animal sem verificar se o contrato e o regime são de carga. Não trate o animal como passageiro para aplicar o regime de morte de pessoa. Confira a revisão dos limites vigente na data pertinente, a declaração especial de valor, as exceções realmente aplicáveis e a conversão do art. 23; os números originais de 2006 não são automaticamente atuais. Distinga reparação patrimonial da extrapatrimonial, confrontando os Temas 210 e 1.240 do STF, sem atribuir a esses temas decisão específica sobre o animal deste caso.

3. CONSTRUÇÃO ARGUMENTATIVA — relacione cada falha alegada a documento e ao nexo: acondicionamento, temperatura, manejo, rota, informações, custódia, entrega ou resposta. Analise a explicação da companhia e a condição prévia do animal, sem concluir sobre causa veterinária por fotografia. Solicite prova técnica pertinente; necropsia pode ser importante, mas sua ausência não é requisito legal universal que impeça a ação. Documente as alternativas probatórias e a razão da indisponibilidade.
Monte quadro de danos materiais com comprovante, necessidade, nexo, valor e eventual reembolso: atendimento, medicamentos, busca e outras despesas efetivas; perda patrimonial e restituição do serviço quando justificadas. Não some automaticamente preço de aquisição, valor integral do animal e todas as despesas históricas de manutenção pelo mesmo prejuízo. Para dano extrapatrimonial do autor, demonstre a lesão e sua extensão, inclusive vínculo, convivência e circunstâncias, observando o art. 251-A do CBA e a jurisprudência pertinente. Não prometa dano moral presumido em qualquer evento nem faixa fixa de indenização. Examine protestos, prazos e competência conforme cada pretensão; pedido administrativo não deve ser tratado como suspensão automática do prazo de ação.

4. EXPOSIÇÃO ESTRUTURADA — redija endereçamento e competência fundamentados, qualificação e legitimidade, fatos, modalidade e documentos do contrato, falha e nexo, regime aplicável, prova, danos discriminados e pedidos em letras. Requeira reparação material e extrapatrimonial somente nos limites sustentados, sem duplicar despesas veterinárias em dois pedidos. Fundamente tutela de urgência, preservação ou exibição de prova quando necessárias e proporcionais. Analise a distribuição ou inversão do ônus da prova com seus pressupostos, sem declará-la automática. Indique valor da causa conforme o CPC, art. 292, e as providências processuais cabíveis. Use julgados somente após conferir órgão, processo, data, fundamento e semelhança fática; notícias ou casos estrangeiros não substituem o precedente brasileiro pertinente.

5. FORMULAÇÃO FINAL — entregue minuta, quadro de valores e pendências: contratação, itinerário, guarda, saúde anterior, falha, nexo, prova veterinária disponível, busca e atendimento, protesto, prazos, legitimidade, competência e regime internacional quando cabível. Não espere prazos comuns de localização de bagagem para recomendar socorro ou busca de animal vivo em risco.

DADOS NECESSÁRIOS: autor e vínculo com o animal; espécie, raça, nome, idade e condições anteriores; companhia, voo, datas, origem, destino e conexões; modalidade contratada e comprovante de pagamento; políticas vigentes e informações recebidas; documentos veterinários, vacinas, microchip quando aplicável, caixa e fotos antes e depois; quem recebeu e devolveu o animal; comunicações e protocolos; laudo veterinário ou necropsia, se existentes; despesas, reembolsos e prova da convivência; situação atual, urgência, valores pretendidos e processos ou acordos anteriores.

Ferramenta de apoio: o advogado confere fatos, fontes, prova e enquadramento antes do uso.

## Dicas

• Preserve contrato, política apresentada, comprovante do serviço, documentos sanitários e registros de custódia; bagagem e remessa de carga não são categorias intercambiáveis.
• Procure atendimento ou busca imediata quando cabíveis. Documente protesto escrito e confira o prazo aplicável à modalidade e à pretensão, sem aguardar a conclusão de reclamação administrativa.
• Laudos e necropsia ajudam a esclarecer a causa; se não existirem, organize outros elementos e a possibilidade de prova técnica, sem inventar um requisito absoluto.
• Discrimine prejuízos e reembolsos para evitar duplicidade. Fotografias, relatos e histórico da convivência apoiam a demonstração do vínculo, sem estabelecer valor moral fixo.
• Em voo internacional, verifique documento de transporte, convenção aplicável, revisão temporal dos limites e natureza de cada dano. Não transforme todo pet em carga nem o valor de um caso isolado em tabela.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
