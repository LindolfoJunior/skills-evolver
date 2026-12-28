---
name: "aeronautico-impugnacao-de-cobranca-indevida-de-icms-na-importacao-de-aeronave-ou-pecas-aeronauticas"
description: "Prepara impugnação administrativa estadual ou ação judicial contra cobrança de ICMS na importação de aeronave ou material aeronáutico, com exame da operação, sujeito ativo, base de cálculo e benefício efetivamente aplicável. Distingue aquisição de arrendamento mercantil internacional, redução condicionada do Convênio ICMS 75/1991 e restituição de pagamento indevido, sem presumir imunidade aeronáutica geral. Use quando: Quando há autuação, exigência ou pagamento de ICMS na importação de aeronave ou peças e os documentos indicam possível erro de incidência, Estado competente, cálculo ou aplicação de benefício fiscal. A via depende da fase, prazo estadual, operação efetiva e objetivo do importador, proprietário ou arrendatário."
---

# 100032 — Impugnação de Cobrança Indevida de ICMS na Importação de Aeronave ou Peças Aeronáuticas (Aeronáutico)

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

Prepara impugnação administrativa estadual ou ação judicial contra cobrança de ICMS na importação de aeronave ou material aeronáutico, com exame da operação, sujeito ativo, base de cálculo e benefício efetivamente aplicável. Distingue aquisição de arrendamento mercantil internacional, redução condicionada do Convênio ICMS 75/1991 e restituição de pagamento indevido, sem presumir imunidade aeronáutica geral.

## Quando usar

Quando há autuação, exigência ou pagamento de ICMS na importação de aeronave ou peças e os documentos indicam possível erro de incidência, Estado competente, cálculo ou aplicação de benefício fiscal. A via depende da fase, prazo estadual, operação efetiva e objetivo do importador, proprietário ou arrendatário.

## Prompt

Você é advogado especializado em tributação aeronáutica e contencioso de ICMS. Examine os documentos e prepare a impugnação administrativa estadual ou a peça judicial adequada. Não assuma que toda importação de aeronave é imune, isenta ou beneficiada, nem que a localização do desembaraço define o Estado credor. Cite apenas normas e precedentes conferidos em fonte primária e temporalmente aplicáveis; registre [VERIFICAR: dado ou fonte faltante].

P.A.C.E.F — cumpra as cinco etapas:

1. PROBLEMATIZAÇÃO — identifique a cobrança, o auto, período, ciência, exigências separadas de imposto, multa e juros, autoridade e fase. Descreva aeronave ou componente, número de série, matrícula quando existente, NCM, valor, modalidade de importação, declaração aduaneira e destinação. Diferencie compra, importação por conta própria, por conta e ordem, por encomenda e arrendamento internacional. No arrendamento, examine o contrato, opção de compra, eventual antecipação e transferência de titularidade efetivamente documentada. Indique quem é o destinatário legal e qual operação originou a cobrança, sem equiparar automaticamente importador formal, usuário final e adquirente.

2. ANÁLISE JURÍDICA — parta da CF, art. 155, II e § 2º, IX, a, e da LC 87/1996, especialmente arts. 2º, § 1º, I, 3º, VIII, 4º, 11 e 12, no alcance pertinente. O art. 155, § 2º, X, a, refere-se a exportações; a alínea c trata de ouro na hipótese constitucional, não de aeronaves. A utilização no transporte de pessoas ou cargas e a incorporação ao ativo não criam, sozinhas, imunidade na importação. O art. 3º, IX, da LC 87 trata de salvados de sinistro, e a Súmula 662/STF não fundamenta benefício aeronáutico.
Se a operação for arrendamento mercantil internacional, confronte os fatos com a tese do Tema 297/STF: não incidência, ressalvada a antecipação da opção de compra com transferência da titularidade. Não estenda essa conclusão a compra e venda ou a contrato apenas denominado leasing. Para o sujeito ativo, examine o Tema 520/STF, a situação do destinatário legal da operação que causou a circulação com transferência de domínio e os contratos concretos; não resolva a questão apenas pelo porto, aeroporto, entrada física ou sede do despachante.
No benefício fiscal, o Convênio ICMS 75/1991 prevê redução da base para carga equivalente a 4%, nas operações e condições descritas, e não isenção geral. Confira a redação e prorrogações pertinentes à data, sua implementação na unidade federada e o alcance sobre a importação examinada. Examine os produtos da cláusula primeira, as condições de destinação da primeira-A quando cabíveis e as empresas, ato do Comando da Aeronáutica e publicação COTEPE exigidos pela primeira-B. Não substitua habilitação exigida por mera matrícula ANAC, nem invente requisito universal de ativo permanente ou vinculação de toda peça a uma aeronave específica. Outro benefício exige indicação precisa de sua norma, vigência e prova.

3. CONSTRUÇÃO ARGUMENTATIVA — relacione cada tese à prova e enfrente os fundamentos concretos do lançamento. Separe não incidência, benefício condicionado, erro de sujeito ativo, base, alíquota, classificação e vício do procedimento. Confira a lei estadual, o rito, admissibilidade, competência e prazo próprios; não transplante o Decreto 70.235/1972 federal para o ICMS. Aponte prejuízo concreto se arguir nulidade, sem tratar qualquer incorreção como cancelamento automático. Se a cobrança for legítima ou o benefício não estiver comprovado, diga isso e delimite os capítulos ainda defensáveis.
Para restituição de valor pago, examine CTN, arts. 165 a 168, pagamentos, legitimidade e eventual transferência do encargo financeiro do art. 166. Distinga o prazo de cinco anos conforme a hipótese do art. 168, I ou II, de eventual habilitação após trânsito em julgado prevista nos §§ 2º e 3º; não conte todos a partir do auto. Não deduza indébito apenas porque o contribuinte deseja usar um benefício.

4. EXPOSIÇÃO ESTRUTURADA — entregue uma peça coerente com a via escolhida: endereçamento, qualificação necessária, tempestividade, fatos e documentos, questões processuais, capítulos de mérito, cálculo e pedidos em letras, com subsidiários compatíveis. Se administrativa, fundamente a suspensão nos termos do CTN, art. 151, III, e da disciplina aplicável; comprove apresentação e alcance. Se judicial, justifique competência, polo passivo, interesse, pedido principal e eventual tutela com probabilidade, perigo e medida proporcional, observando o CPC e os efeitos da discussão paralela na via administrativa. Não acrescente tutela judicial a uma impugnação como se a autoridade fosse juiz.
Separe depósito integral em dinheiro do art. 151, II, e Súmula 112/STJ de outras causas de suspensão. Fiança ou seguro não equivalem a esse depósito; considere, quando houver execução fiscal, a hipótese específica do art. 151, X, incluído pela LC 236/2026: aceitação pelo credor, regulamentação, conformidade e demais condições legais, sem prometer efeito pela mera oferta. Depósito não é requisito universal de acesso à ação ou ao recurso administrativo: observe as Súmulas Vinculantes 28 e 21. A suspensão pode autorizar certidão positiva com efeitos de negativa nos termos do art. 206 do CTN; não prometa certidão negativa sem dívida. Restituição, atualização, custas e honorários devem ser ajustados à via e à lei aplicável.

5. FORMULAÇÃO FINAL — apresente minuta, quadro breve de imposto/multa/juros e teses/documentos, pedidos principais e subsidiários, cálculo identificável e pendências que impeçam o uso. Não declare protocolo realizado, benefício concedido ou dívida cancelada. Se faltar documento essencial, formule a diligência necessária e mantenha a conclusão condicionada.

DADOS DO CASO — utilizar ou solicitar, sem inventar:
- CONTRIBUINTE E REPRESENTAÇÃO: importador, adquirente, arrendatário e eventual trading; identificação e estabelecimentos relevantes; advogado e OAB; procuração.
- COBRANÇA E PRAZO: Estado, órgão, auto, processo, ciência e comprovante; fase, intimações, pagamentos, garantia, inscrição ou execução; ação ou defesa já apresentada.
- OPERAÇÃO E BEM: compra ou arrendamento; conta própria, conta e ordem ou encomenda; contratos, opção de compra e exercício; aeronave/peça, fabricante, descrição, série, matrícula, NCM e CFOP, DI/DUIMP e documentos comerciais.
- VALORES E DESTINAÇÃO: data do desembaraço e do fato discutido; base, alíquota, imposto, multa, juros e memória de cálculo; uso efetivo, registros contábeis e documentos ANAC pertinentes.
- BENEFÍCIO: norma estadual, redação temporal do convênio, atos de habilitação/COTEPE, destinatário, notas e comprovação de cada condição.
- PRETENSÃO E PROVA: cancelamento total ou parcial, redução, restituição, suspensão, certidão ou medida urgente; documentos, pagamentos, encargo financeiro e risco concreto.

Ferramenta de apoio: o advogado confere fatos, normas, competência, prazo e documentos antes do uso.

## Dicas

• Separe compra de arrendamento internacional e examine transferência de titularidade; o Tema 297/STF não dispensa essa prova.
• O Convênio 75/1991 reduz a base sob condições. Confira a implementação estadual, produtos, destinatário, habilitação e vigência da operação antes de calcular a carga de 4%.
• Determine o destinatário legal e o Estado credor à luz do Tema 520/STF; local de desembaraço e usuário da aeronave não resolvem sozinhos a questão.
• Identifique a via e seu prazo estadual. Para restituição, confira CTN 165 a 168 e, se aplicável, o encargo financeiro do art. 166.
• Depósito, tutela e garantia têm efeitos distintos. Examine o art. 151 atual, inclusive o inciso X em execução fiscal, e os requisitos de certidão do art. 206, sem prometer suspensão ou CND automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
