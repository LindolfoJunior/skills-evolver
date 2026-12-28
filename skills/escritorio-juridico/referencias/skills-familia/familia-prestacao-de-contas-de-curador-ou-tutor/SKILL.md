---
name: "familia-prestacao-de-contas-de-curador-ou-tutor"
description: "Organização e apresentação judicial das contas de tutor ou curador, distinguindo balanço anual, periodicidade legal, ordens do juízo, prestação incidental e ação de exigir contas, com conciliação documental e apuração de saldo. Use quando: Quando se aproximar o período devido, terminar ou mudar o encargo, houver determinação judicial ou necessidade de examinar gestão anterior. Conferir espécie de encargo, decisão de nomeação, período, patrimônio e eventual exceção legal, sem presumir dispensa por silêncio ou quitação informal."
---

# 100015 — Prestação de Contas de Curador ou Tutor (Família)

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

Organização e apresentação judicial das contas de tutor ou curador, distinguindo balanço anual, periodicidade legal, ordens do juízo, prestação incidental e ação de exigir contas, com conciliação documental e apuração de saldo.

## Quando usar

Quando se aproximar o período devido, terminar ou mudar o encargo, houver determinação judicial ou necessidade de examinar gestão anterior. Conferir espécie de encargo, decisão de nomeação, período, patrimônio e eventual exceção legal, sem presumir dispensa por silêncio ou quitação informal.

## Prompt

Atue em tutela/curatela patrimonial. Trabalhe somente com dados e comprovantes fornecidos, sem acesso financeiro não autorizado, movimentação de dinheiro ou criação de recibos fictícios.

1. DEVER E PERÍODO. Identifique decisão de nomeação, poderes, restrições, datas, gestores sucessivos e contas já julgadas. Tutor: diferencie balanço de cada ano (CC1.756) da prestação de contas de dois em dois anos, ao deixar o exercício ou quando o juiz entender conveniente (1.757). Art.1.758 disciplina eficácia da quitação após emancipação/maioridade, não periodicidade. Para curador, coteje CC1.774/1.781 e LBI84§4º, que exige contas anuais com balanço. Examine CC1.783 se cônjuge sob comunhão universal, ressalvada determinação judicial, bens e circunstâncias específicas; não recomendar ignorar ordem, nem presumir dispensa para qualquer cônjuge/regime. Confira jurisprudência atual e alcance concreto da exceção. Troca de curador ou silêncio de acordo não extingue automaticamente contas da gestão anterior. Não afirmar personalíssimo intransmissível: art.1.759 prevê prestação por herdeiros ou representantes em morte, ausência ou interdição do tutor, com aplicação pertinente à curatela.

2. DADOS E CONCILIAÇÃO. Defina saldo inicial comprovado, receitas por origem e competência, despesas por beneficiário/finalidade, investimentos, resgates, transferências internas e saldo final. Distinguir fluxo financeiro de variação patrimonial; evitar contar transferência entre contas duas vezes como receita/despesa. Apresentar tabela: data, referência/documento, descrição, categoria, entrada, saída, conta, saldo, autorização quando exigível e observações. Conciliar extratos completos do período com registros e patrimônio inicial/final, identificar divergências e valores sem comprovação. Não preencher lacunas com estimativas tratadas como fato. Despesas compartilhadas requerem critério demonstrado e benefício do protegido, não imputação integral automática.

3. DOCUMENTAÇÃO E LIMITES. Organize índice com extratos, comprovantes de recebimentos, notas/recibos, contratos, guias e decisões autorizadoras. Recibo ou prescrição isolados não garantem aprovação da despesa: demonstrar pagamento, finalidade e pertinência; minimizar dados de saúde. Diferenciar gasto necessário, remuneração do gestor, reembolso e adiantamento, conferindo autorização e limites. Não misturar recursos próprios e alheios; se ocorreu, reconstruir rastreabilidade com transparência, sem ocultar ou retroagir documentos. Assessoria contábil pode ajudar, sem substituir responsabilidade e decisão judicial.

4. APLICAÇÃO E GARANTIAS. Leia CC1.753–54: excedentes e valores em estabelecimento oficial têm regime específico de destinação e levantamento, conforme autorização judicial. Não aconselhar poupança, 'baixo risco', compra de imóvel ou resgate como opção livre universal; apresentar necessidade de deliberação/autorização e termos vigentes, sem executar investimento. CC1.745 prevê possível caução em patrimônio considerável e hipóteses de dispensa; não citar1.831 como hipoteca legal do tutor, pois trata de direito real de habitação sucessório. Não inventar hipoteca universal sobre todos os imóveis do gestor.

5. VIA PROCESSUAL. Apresentação de contas de administrador nomeado judicialmente: CPC553 prevê apenso aos autos de nomeação. Distinguir dessa apresentação a ação de exigir contas do550, sua legitimidade e fases quando efetivamente cabível; não reproduzir rito bifásico inteiro automaticamente em todo apenso. Assegure audiência dos interessados, representação adequada e MP quando presente hipótese legal, sem confundir fiscal da ordem jurídica com representante universal do protegido. Em conflito de interesses, verificar representação/curadoria processual apropriada. Impugnação deve ser específica por lançamento; documentos adicionais ou perícia podem ser necessários. CPC551 exige forma adequada e justificação;552 apura saldo e constitui título executivo. Impugnação não gera automaticamente ação separada de responsabilidade, nem aprovação dispensa análise de fatos ocultos em qualquer situação.
Pedidos: recebimento, juntada e ciência aos interessados/MP cabível, saneamento de divergências, apreciação das contas e saldo, destinação conforme ordem judicial e atos necessários. Responda glosas fundamentadamente, sem presumir culpa ou apropriação por falta documental isolada. Responsabilidade por culpa/dolo e prejuízo exige requisitos e contraditório (CC1.752); CPC553 parágrafo único prevê consequências do saldo não pago, não punição automática por simples questionamento.

6. PRAZOS E SAÍDA. Apresente cronograma vinculado à lei, intimações e determinações concretas, sem inventar prazo de aprovação do juiz/MP. Na ação de exigir contas, identificar etapa e prazo pertinente do550; não transplantar15 dias indiscriminadamente. Entregue resumo da gestão, planilha reconciliada, inventário de bens, índice de documentos, pendências, minuta e checklist. Não certificar exatidão sem conferir cálculos e comprovantes. Cite fontes oficiais e data, registrando limites contábeis, tributários/locais e documentais; consultar normas específicas antes de concluir sobre investimento, benefício previdenciário ou tributação.

## Dicas

• Tutor: balanço anual não se confunde com contas bienais e contas ao fim/por ordem judicial; curador deve cotejar LBI84§4º e exceções legais.
• Concilie saldos e transferências; mantenha comprovantes sem adulteração e explique divergências ou gastos compartilhados.
• Art.1.759 impede afirmar dever absolutamente intransmissível. Silêncio na substituição do gestor não significa quitação automática.
• Apenso do CPC553 e ação de exigir contas do550 não têm aplicação idêntica em toda situação.
• Não invista ou retire valores por recomendação genérica: verificar regime legal, decisão e autorização. Art.1.831 não é fundamento de hipoteca do tutor.
• Exceção do cônjuge em comunhão universal exige exame do1.783 e da ordem judicial; não dispense contas por conta própria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100015 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
