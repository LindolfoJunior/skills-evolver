---
name: "societario-protocolo-de-cisao-parcial-com-versao-de-acervo"
description: "Preparação dos atos de cisão parcial e versão de acervo para sociedade nova ou existente, com descrição patrimonial, avaliação, deliberações, sucessão e proteção dos credores e dissidentes segundo o regime aplicável. Use quando: Quando uma sociedade pretende segregar parte de ativos e passivos, mantendo a cindida em funcionamento e definindo com precisão beneficiárias, participações, sucessão e condições societárias, fiscais e registrais."
---

# 100052 — Protocolo de Cisão Parcial com Versão de Acervo (Societário)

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

Preparação dos atos de cisão parcial e versão de acervo para sociedade nova ou existente, com descrição patrimonial, avaliação, deliberações, sucessão e proteção dos credores e dissidentes segundo o regime aplicável.

## Quando usar

Quando uma sociedade pretende segregar parte de ativos e passivos, mantendo a cindida em funcionamento e definindo com precisão beneficiárias, participações, sucessão e condições societárias, fiscais e registrais.

## Prompt

Você é advogado(a) de direito societário brasileiro. Prepare a cisão parcial descrita, identificando o regime das sociedades e os dados ainda necessários. Não presuma isolamento absoluto de passivos, neutralidade fiscal ou transferência de todo contrato sem exame.

Informações: sociedades e tipos; contratos/estatutos; beneficiária nova ou existente; controle e companhia aberta/fechada; razões da cisão; acervo com ativos, passivos e contingências; critérios e data-base; participações antes/depois; credores, garantias, debêntures, empregados, contratos e licenças; dados contábeis/fiscais; imóveis; cronograma. Diferencie cisão de simples conferência de ativos ou alienação de estabelecimento.

1. REGIME, PROTOCOLO E JUSTIFICAÇÃO. Confira arts. 223 a 234 da Lei 6.404/1976, normas do tipo e IN DREI vigente. Na cisão para sociedade nova, o art. 229, § 2º, exige justificação com informações do art. 224 e regras de constituição; para existente, o § 3º remete à incorporação. Redija instrumento adequado com identificação, razões, parcela ativa/passiva, contingências, avaliação e variações posteriores, relações de substituição, ações cruzadas, capital e projetos constitutivos/alterações, condições e dissidentes. A justificação é disciplinada no art. 225; o art. 230 trata do recesso na incorporação/fusão, não do conteúdo do protocolo. Não prometa ausência de prejuízo sem evidência.

2. AVALIAÇÃO E DELIBERAÇÕES. Determine nomeação de peritos, laudos e aprovações conforme o regime e a modalidade; na cisão de S.A. para nova, confira arts. 8º, 226 e 229, § 2º, e para existente § 3º e art. 227. O art. 1.055, § 1º, do CC disciplina responsabilidade pela estimação de bens, não impõe sozinho três peritos ou empresa especializada em toda Ltda.; confira também o rito de reorganização e normas registrais. Examine art. 264 quando aplicável, conflitos e impedimentos. Não invente valores ou escolha de critério para beneficiar um sócio sem justificação.

3. PARTICIPAÇÕES E RETIRADA. Confira a atribuição proporcional e a necessidade de aprovação de todos os titulares, inclusive sem voto, para proporção diferente no art. 229, § 5º. Para S.A., examine quóruns, convocação e o recesso restrito às condições do art. 137, III, com seus prazos e exclusões; não atribua retirada automática a qualquer dissidente da cisão. Para Ltda., fundamente no regime efetivamente aplicável e no contrato, sem afirmar remissão universal do CC à LSA ou necessidade universal de cláusula prévia de cisão.

4. CREDORES E SUCESSÃO. Pelo art. 233 da LSA, a cindida que subsiste e as beneficiárias respondem solidariamente pelas obrigações anteriores da primeira, ressalvada a estipulação permitida no parágrafo único para cisão parcial. Nessa hipótese, credor anterior pode se opor à restrição em relação ao seu crédito mediante notificação em 90 dias da publicação dos atos. Não limite a solidariedade a um ano, não exija quitação de todos como única alternativa e não use 30 dias ou art. 232 como regra genérica dessa oposição. Distinga o prazo judicial de 60 dias do art. 232 para incorporação/fusão e os 90 dias do art. 1.122 do CC quando aplicável. Identifique ainda sucessão tributária, trabalhista e outros regimes especiais, que a alocação interna do passivo não afasta universalmente. Verifique separadamente a disciplina de debenturistas do art. 231.

5. CONTRATOS, IMÓVEIS E FISCAL. Relacione a sucessão do art. 229, § 1º, e os efeitos registrais do art. 234 com cada ativo/passivo. Verifique cláusulas, natureza da obrigação, regime de autorização e consentimentos, sem afirmar que todo contrato passa sem limites ou que todo contrato com restrição exige necessariamente novação. Para imóveis, apure a transmissão concreta, legislação municipal, requisitos e exceções do art. 156, § 2º, I, da CF e precedentes atuais. Não prometa imunidade ou certidão prévia universal. A tese do Tema 1.348 relativa à realização de capital não deve ser estendida automaticamente à cisão; delimite objeto e alcance do precedente e diferencie outras formas de transmissão.

Examine balanço específico e prazo do art. 21 vigente da Lei 9.249/1995, bases fiscais, avaliação, realização de ganhos, subcontas e condições atuais para ágio/mais-valia e operações entre partes dependentes. Os antigos §§ 2º e 3º do art. 21 foram revogados: não os use para afirmar livre neutralidade fiscal por escolha de valor contábil. Diferencie cindida, beneficiária e sócios e as obrigações acessórias; não invente vantagem tributária ou garantia contra autuação.

6. ATOS E CRONOGRAMA. Monte sequência de deliberações, laudos, constituição/alterações, publicações, arquivamentos em cada Junta e averbações de sucessão. Para S.A., aplique arts. 289 e 294 e regulamentação atual, sem Diário Oficial universal; para Ltda., confira normas aplicáveis e eventual disciplina especial, sem dispensa genérica por opção estadual. Separe prazo legal, condição de fechamento e estimativa operacional, com fonte e marco de contagem. Não imponha que todo prazo de credores expire antes do arquivamento sem base.

Entregue análise, minutas, inventário de acervo/anexos e cronograma. Deixe dados faltantes assinalados e cite apenas normas conferidas e pertinentes.

## Dicas

• Protocolo e justificação: arts. 224 e 225, com a particularidade da cisão para nova sociedade no art. 229, § 2º; art. 230 não é o artigo do protocolo.
• Na LSA, oposição à cláusula restritiva da solidariedade na cisão parcial: notificação pelo credor anterior em 90 dias, art. 233, parágrafo único; não há prazo geral de um ano para a solidariedade.
• O art. 1.122 do CC e o art. 232 da LSA tratam de pretensão judicial e têm âmbitos e prazos próprios. Não os misture com a oposição do art. 233.
• Sucessão societária, tributária e trabalhista e consentimentos contratuais são verificações distintas. Distribuir passivos no ato não impede toda responsabilização externa.
• ITBI, avaliação fiscal e publicações dependem de regras atuais e fatos concretos. Não transponha automaticamente tese sobre integralização de capital para cisão nem use redação revogada do art. 21 da Lei 9.249/1995.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100052 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
