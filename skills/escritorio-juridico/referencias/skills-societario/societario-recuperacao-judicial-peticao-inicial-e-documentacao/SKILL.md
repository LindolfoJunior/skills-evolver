---
name: "societario-recuperacao-judicial-peticao-inicial-e-documentacao"
description: "Análise de cabimento da recuperação judicial, preparação da minuta inicial e organização da documentação do art. 51 da Lei 11.101/2005, com identificação de requisitos, competência, créditos e medidas justificadas. Use quando: Quando empresário ou sociedade em crise pretende avaliar o acesso à recuperação judicial e preparar o pedido com documentos reais, sem confundir processamento com concessão da recuperação."
---

# 100038 — Recuperação Judicial — Petição Inicial e Documentação (Societário)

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

Análise de cabimento da recuperação judicial, preparação da minuta inicial e organização da documentação do art. 51 da Lei 11.101/2005, com identificação de requisitos, competência, créditos e medidas justificadas.

## Quando usar

Quando empresário ou sociedade em crise pretende avaliar o acesso à recuperação judicial e preparar o pedido com documentos reais, sem confundir processamento com concessão da recuperação.

## Prompt

Atue como advogado brasileiro de insolvência empresarial. Prepare análise de cabimento, checklist documental e, havendo dados suficientes, minuta da inicial de recuperação judicial. Identifique representação, data-base e documentos fornecidos. Não invente atividade, passivo, certidão, consulta, viabilidade, precedente ou urgência. Se faltar dado essencial, apresente pendências e alternativas, sem declarar a peça apta ao protocolo.

1. CABIMENTO, COMPETÊNCIA E GRUPO
Aplique arts. 1º a 3º e 48 da Lei 11.101/2005: condição empresarial, exclusões, exercício regular há mais de dois anos e requisitos cumulativos dos incisos I a IV. Confira situação falimentar e eventual sentença transitada de extinção de responsabilidades; ausência de concessão de recuperação há menos de cinco anos, inclusive pelo plano especial; condenações previstas na lei e situação de administradores/controladores. Não crie exceção de ME/EPP ao intervalo de cinco anos. O § 3º trata da prova da atividade rural da pessoa física.
Para produtor rural, diferencie pessoa física/jurídica, registro e prova da atividade nos §§ 2º a 5º do art. 48 e regras dos arts. 49/51. Tema 1145/STJ: atividade empresarial há mais de dois anos e inscrição na Junta no momento do pedido, independentemente do tempo de registro. Não estenda a tese a documentos ou atividades não abrangidos.
Justifique o principal estabelecimento com fatos, sem igualá-lo à sede formal. Em grupo sob controle comum, examine requisitos/documentos de cada devedor e consolidação processual dos arts. 69-G a 69-I. Consolidação substancial dos arts. 69-J a 69-L é excepcional, exige pressupostos próprios e não resulta apenas de sócios ou objeto semelhantes.

2. CRISE E CRÉDITOS
Construa cronologia documentada, distinguindo fatos e hipóteses. Organize créditos existentes na data do pedido, vencidos ou não, origem, sujeição, garantias e classificação. A relação do art. 51, III inclui não sujeitos e obrigações de fazer/dar; classificação dos arts. 83/84 não equivale às classes de voto do art. 41. Não iguale garantia real e propriedade fiduciária. Examine créditos fiscais, ACC, situações rurais, ações ilíquidas/trabalhistas e arbitragem nos arts. 5º, 6º e 49.
A constatação prévia do art. 51-A verifica funcionamento real e documentação; seu § 5º veda indeferimento do processamento por análise judicial da viabilidade econômica. Indícios contundentes de fraude recebem o tratamento do § 6º. Preservação da empresa não dispensa requisitos.

3. CHECKLIST FIEL AO ART. 51
Vincule cada documento a origem, data, responsável e pendência:
I. Causas concretas da situação patrimonial e da crise.
II. Demonstrações dos três últimos exercícios e especialmente levantadas: balanço patrimonial, resultados acumulados, resultado desde o último exercício, relatório gerencial de fluxo de caixa e projeção, descrição das sociedades do grupo de fato/direito.
III. Todos os credores sujeitos ou não, inclusive obrigações de fazer/dar, endereços físicos/eletrônicos, natureza, valor atualizado, origem e vencimentos.
IV. Empregados, funções, salários, indenizações/outras parcelas, competências e pendências.
V. Regularidade no Registro Público de Empresas, ato constitutivo atualizado e atas de nomeação dos administradores.
VI. Bens particulares dos controladores e administradores, com proteção de dados.
VII. Extratos atuais das contas e aplicações emitidos pelas instituições.
VIII. Protestos na comarca do domicílio/sede e nas filiais.
IX. Relação subscrita pelo devedor de todas as ações e arbitragens em que é parte, inclusive trabalhistas, com valores demandados estimados.
X. Relatório detalhado do passivo fiscal.
XI. Bens/direitos do ativo não circulante, inclusive não sujeitos, e negócios com credores do art. 49, § 3º.
Confira os §§ 1º a 6º: acesso à escrituração, simplificação legal para ME/EPP, balanço prévio/definitivo, valor da causa igual aos créditos sujeitos e situação rural. Procuração e complementos não substituem incisos. Laudo do plano do art. 53 não é inciso fictício de avaliação do art. 51.

4. MINUTA E PEDIDOS
Estruture representação, competência, requisitos, fatos provados, fundamentos, documentos e pedidos dos arts. 6º/51-A/52. Distinga processamento, plano e concessão. Stay de 180 dias do deferimento, prorrogável uma única vez por igual período em caráter excepcional se o devedor não concorreu para a superação, sem automatismo; considere o regime do § 4º-A para plano de credores.
Não peça suspensão universal. Aplique exceções e cooperação dos §§ 7º-A e 7º-B sobre bens de capital essenciais, sem sujeitar por isso crédito excluído. Tutela do art. 6º, § 12 exige fatos e requisitos legais. Observe intimações, edital, contas mensais e comunicação do art. 52; não invente comunicação geral ao Banco Central só por haver empréstimos.
O plano vence em sessenta dias da PUBLICAÇÃO da decisão que deferir o processamento, art. 53, não do protocolo ou da mera assinatura. Indique risco do art. 73, II. Art. 66 alcança ativo não circulante e ressalva o previamente autorizado no plano, sem autorização nova universal nem liberação geral de vendas.

5. CUSTOS, FISCO E ENTREGA
Art. 24: remuneração judicial por critérios legais, teto geral de 5% e teto de 2% nas hipóteses do § 5º; não existe piso obrigatório de 2%. Diferencie dispensa operacional de certidões do art. 52, II e regularidade fiscal para concessão do art. 57, CTN e jurisprudência temporal atual. Admita CND/CPEN conforme prova; não confunda regularidade com quitação integral imediata ou presuma parcelamento por simples proposta.
Entregue diagnóstico, matriz documental/de créditos, minuta ou roteiro delimitado, calendário com marcos verificáveis e riscos/alternativas. Não contate terceiros, protocole ou declare consulta executada. Confira citações primárias pertinentes.

INPUT DO USUÁRIO: [descreva o porte da empresa, setor de atuação, estimativa do passivo total e por classe de credores, relação de bens do ativo, número de empregados, causas da crise e qualquer particularidade relevante como contratos com garantia fiduciária ou créditos tributários]

## Dicas

• Confira os onze incisos atuais do art. 51, incluindo não sujeitos, arbitragens, passivo fiscal e ativo não circulante. Não certifique documento sem lê-lo.
• Os cinco anos do art. 48 também alcançam o plano especial. Prova de atividade rural e tempo de inscrição têm regimes distintos.
• O prazo do plano começa na publicação da decisão. Controle separadamente stay e marcos de objeção.
• Crédito não sujeito não elimina toda proteção a bens de capital essenciais: aplique limites dos arts. 6º e 49 por hipótese.
• Consolidação processual não mistura automaticamente patrimônios/votos. Tetos de remuneração não são pisos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
