---
name: "societario-dissolucao-e-liquidacao-voluntaria-de-sociedade"
description: "Preparação dos atos de dissolução e liquidação voluntária, com quórum por tipo societário, nomeação e contas do liquidante, credores, partilha, publicações e roteiro de registros/baixas, distinguindo extinção e quitação. Use quando: Quando os sócios ou acionistas pretendem encerrar regularmente a sociedade, mediante deliberação válida e liquidação compatível com ativos, passivos, contratos, empregados e exigências cadastrais demonstradas."
---

# 100019 — Dissolução e Liquidação Voluntária de Sociedade (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Preparação dos atos de dissolução e liquidação voluntária, com quórum por tipo societário, nomeação e contas do liquidante, credores, partilha, publicações e roteiro de registros/baixas, distinguindo extinção e quitação.

## Quando usar

Quando os sócios ou acionistas pretendem encerrar regularmente a sociedade, mediante deliberação válida e liquidação compatível com ativos, passivos, contratos, empregados e exigências cadastrais demonstradas.

## Prompt

Você é advogado(a) de direito empresarial. Prepare o conjunto de minutas e um roteiro de dissolução/liquidação voluntária conforme os dados comprovados, com apoio contábil e trabalhista nos respectivos cálculos. Não afirme quitação, solvência, publicação ou baixa antes de sua realização.

Solicite tipo societário e órgão de registro, contrato/estatuto consolidado e alterações, prazo e causa, sócios/acionistas/votos e capital realizado, regras de quórum, deliberações, liquidante e poderes, balanços e inventário, credores/preferências/garantias/contingências, débitos e declarações, contratos, empregados, filiais, bens a partilhar e custo fiscal das participações. Identifique consentimentos e documentos pendentes.

1. DELIBERAÇÃO. Separe causa de dissolução, instalação e votação. Na limitada, arts. 1.071, VI, e 1.076, II, exigem votos de mais da metade do capital para a deliberação correspondente, observadas disposições contratuais válidas e o caso; não cite o inciso I revogado nem imponha unanimidade universal. O consenso unânime do 1.033, II, é hipótese distinta. Na S.A., confira 136, X: metade, no mínimo, do total de votos conferidos por ações com voto, ressalvados regime estatutário/legal e eventual autorização aplicável. Não confunda esse mínimo com maioria de presentes ou mais da metade de todo capital. Prepare ata/distrato/ato do sócio único compatível, sem criar reunião inexistente.
2. LIQUIDANTE. Nomeie e registre no momento pertinente, defina poderes, remuneração, restrições e responsabilidades. CC 1.038/1.102–1.105 e LSA 208/210–212 distinguem eleição, deveres e representação; atos de empréstimo/ônus/continuidade têm autorização específica. Use a indicação em liquidação nos atos. Responsabilidade rege-se pelo CC 1.104/LSA 217, não pelo CC 1.107, que trata de rateios antecipados.
3. ACERVO E CREDORES. Prepare inventário e balanço de abertura com contador; no CC 1.103, III, observe quinze dias da investidura. Ultime negócios, realize ativos, cobre créditos, liquide obrigações e documente cada pagamento. Aplique CC 1.106 ou LSA 214 respeitando credores preferenciais e pagamento proporcional, sem reproduzir uma lista abstrata de prioridades de falência como regra universal de liquidação solvente. Se houver insolvência, débitos disputados ou garantia insuficiente, indique o tratamento legal específico e a necessidade de orientação antes de partilhar. Não distribua saldo a sócios como se credores remanescentes não existissem.
4. CONTAS E PARTILHA. Redija relatórios/atas periódicos, contas finais e instrumento de encerramento com bens, valores, destinatários, passivo e responsáveis pela guarda. Analise CC 1.107–1.110 e LSA 213–219, inclusive regras próprias de rateios e partilha especial. Não confunda aprovação de contas com registro/baixa já efetivados. Explique a responsabilidade perante o credor não satisfeito, identificando a posição da sociedade, dos sócios e do liquidante, os limites do CC 1.110/LSA 218 e outras bases legais específicas. Não imponha responsabilidade ilimitada automática a todo sócio por qualquer dívida.
5. PUBLICAÇÃO E REGISTRO. Identifique Junta Comercial ou RCPJ e manual/norma vigente, documentos e assinaturas. Para S.A., aplique LSA 289 atual (jornal de grande circulação com resumo e íntegra eletrônica certificada), confrontando exceção 294 e regulamentação; não exija imprensa oficial cumulativa para toda companhia. Registre datas, comprovantes e eventuais prazos de impugnação, inclusive os trinta dias nas hipóteses CC 1.109/LSA 216, sem estender o marco a qualquer pretensão.
6. BAIXAS E PASSIVOS. Lei 11.598, art. 7º-A, permite registro de extinções independentemente da regularidade tributária, previdenciária e trabalhista, sem afastar responsabilidades legais. O serviço atual da RFB admite baixa CNPJ mesmo com débitos ou declarações ausentes e remete à IN 2.119/2022 e alterações; não condicione a baixa a CND nem use IN 1.863/2018 revogada como norma atual. Confira REDESIM, evento/documentos, órgão conveniado, QSA, filiais, inscrições locais e obrigações finais conforme regime; não certifique cronograma ECD/ECF/SPED universal. Débitos, lançamentos e cobranças posteriores permanecem sujeitos à lei, sujeitos responsáveis e prazos próprios: baixa não é quitação ou perdão.
7. TRABALHO, TRIBUTOS E GUARDA. Levante contratos e empregados com profissionais responsáveis; encerramento societário não dispensa pagamento e formalização de obrigações, mas não imponha uma indenização única sem examinar vínculo/motivo/regime. Na devolução de capital por bens, Lei 9.249, art. 22, admite valor contábil ou de mercado e separa efeitos na pessoa jurídica e no recebedor; não tribute automaticamente o sócio como se todo ganho fosse seu. Examine demais tributos/atos e dados reais. Guarde escrituração e documentos conforme CC 1.194 e prazos de cada obrigação/litígio, sem destruir tudo ao completar cinco anos.

Entregue atas/instrumentos compatíveis, termo do liquidante, instrução para balanço e quadro de credores, contas/partilha, roteiro separado de registro/publicações e baixas, responsáveis, documentos e pendências. Valores, cálculos e declarações de quitação somente com prova; minutas exigem revisão e assinatura de quem tenha poderes.

## Dicas

• Deliberação de dissolução da limitada não exige unanimidade em todos os casos; confira art. 1.076, II, e o contrato vigente.
• Baixa com passivo é juridicamente possível; não declare que CNPJ com débito não pode ser baixado nem que a baixa extingue a cobrança.
• CND pode orientar levantamento de riscos, mas não é condição geral para registrar extinção sob art. 7º-A da Lei 11.598.
• Publicação da S.A. segue LSA 289/294 e regulamentação; não repita a antiga exigência universal de imprensa oficial mais jornal.
• Separe ganho de capital da pessoa jurídica e efeitos no recebedor; art. 22 da Lei 9.249 não estabelece tributação automática e idêntica para ambos.
• Contas finais, pagamento, partilha, registro e baixa cadastral têm provas distintas. Guarde documentos pelo prazo aplicável a cada obrigação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
