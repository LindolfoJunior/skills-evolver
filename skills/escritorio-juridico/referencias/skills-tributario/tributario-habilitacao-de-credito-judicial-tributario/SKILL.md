---
name: "tributario-habilitacao-de-credito-judicial-tributario"
description: "Roteiro para distinguir habilitação administrativa de indébito judicial, compensação e cumprimento contra a Fazenda por precatório/RPV, com triagem separada de créditos em insolvência e controle temporal dos requisitos. Use quando: Após decisão judicial favorável ao contribuinte, para identificar via e requisitos de aproveitamento do crédito. Se o objeto for crédito da Fazenda em falência ou ativo de empresa em recuperação, primeiro separar partes, natureza e regime; não usar uma habilitação genérica para todos esses cenários."
---

# 23 — Habilitação de Crédito Judicial Tributário (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro para distinguir habilitação administrativa de indébito judicial, compensação e cumprimento contra a Fazenda por precatório/RPV, com triagem separada de créditos em insolvência e controle temporal dos requisitos.

## Quando usar

Após decisão judicial favorável ao contribuinte, para identificar via e requisitos de aproveitamento do crédito. Se o objeto for crédito da Fazenda em falência ou ativo de empresa em recuperação, primeiro separar partes, natureza e regime; não usar uma habilitação genérica para todos esses cenários.

## Prompt

Atue em recuperação de créditos tributários. Colete título completo e limites objetivos/subjetivos, decisões posteriores, certidão e data de certificação do trânsito, beneficiário, ente devedor, tributo/períodos, documentos de pagamento, cálculo, eventual execução/compensação/cessão anterior, representatividade e finalidade desejada. Não presuma que sentença reconhece valor líquido ou autoriza qualquer modalidade. Minimize dados pessoais.

1. Classifique a via: habilitação administrativa de crédito judicial para futura compensação; pedido/declaracão de compensação; cumprimento de sentença contra Fazenda; ou situação de insolvência. São procedimentos distintos, com autoridades, prazos e efeitos próprios. Não componha pedidos simultâneos incompatíveis nem admita dupla satisfação do mesmo crédito.
2. Habilitação administrativa: leia CTN168§§2–3 incluídos pela LC236/2026, que submetem a habilitação ao prazo quinquenal do caput, contado da certificação do trânsito em julgado. Confira vigência/aplicação temporal, certidão, atos anteriores e norma do ente, sem reabrir prazo automaticamente. Separe esse prazo do pedido de restituição, retificadora, DCOMP e execução judicial. CTN170-A veda compensação de tributo judicialmente contestado antes do trânsito, mas não define sozinho formulário, competência ou habilitação de todos créditos.
3. Para compensação federal, coteje redação atual da Lei9.430art74 e regulamentação vigente aplicável ao tipo de crédito, inclusive habilitação judicial, limites, documentos, vedações e efeitos. Para outros entes, consulte a lei própria. Não certifique rito operacional por norma antiga ou fonte indexada sem texto; sem fonte essencial, entregue roteiro preliminar, não pedido pronto. Habilitar não é homologar valor, extinguir definitivamente débito ou garantir restituição em dinheiro. Identifique autorização no título, opção juridicamente possível e atos necessários sem transmissão automática.
4. Para pagamento judicial contra Fazenda, examine título e cumprimento pelos CPC534–535, não trate simples habilitação administrativa como precatório. Prepare demonstrativo discriminado de principal, índices, taxas, termos inicial/final, descontos e individualização por credor. Considere intimação e impugnação da Fazenda, eventual parte incontroversa e procedimento requisitório adequado; não inclua multa do523§1, inaplicável conforme534§2. Limite deRPV, competência, datas e regras atuais do ente/tribunal devem ser verificados, sem número universal ou fracionamento ilícito.
5. Atualização: confira natureza, ente, período, título e fase. CTN165-A (LC236/2026) exige mesmos índices aplicáveis ao crédito tributário do ente. Confronte legislação específica e, no requisitório, EC136/2025 e regime constitucional atual, inclusive disciplina de processos tributários; não imponha SELIC universal até a habilitação nem estenda fórmula de requisitório à fase anterior automaticamente. Não transforme indenização ou crédito privado em indébito tributário pelo título da skill. Sem dados/fontes essenciais, não apresente memória final.
6. Insolvência: se Fazenda é credora de empresa falida, trata-se de classificação de crédito público (LRF7-A), com repartição de competência e prazos próprios, não execução de sentença do contribuinte contra Fazenda. Na RJ, crédito tributário não integra ordinariamente o plano; se a recuperanda/falida é titular de indébito contra Fazenda, examine representação e administração do ativo, não peça inclusão desse ativo no quadro de credores como se devesse a ela própria. Remeta cada cenário ao procedimento específico com fontes atuais. Não misture art9 de habilitação comum com7-A ou com CPC534–535.
7. Honorários, tutelas, reconhecimento do valor e autorização de compensar dependem da via, fase e requisitos; não formule condenação universal em honorários em requerimento administrativo ou incidente sem cabimento. Verifique decisões, coisa julgada e restrições antes de conclusão; não invente precedentes ou declare valor devido sem apuração.

Entregue mapa de vias e exclusões, cronologia/prazos com marcos e fontes, documentos faltantes, riscos de dupla satisfação e minuta apenas para o procedimento escolhido após todos pressupostos essenciais resolvidos. Use fontes oficiais com data e redação, registre lacunas e peça diligência específica. Lacuna de fonte não suspende prazo real. Não transmitir declaração, protocolar, negociar, renunciar, ceder, receber ou compensar crédito sem autorização específica; este roteiro não valida cálculo ou operação real.

## Dicas

• Habilitação administrativa, DCOMP e cumprimento judicial não são sinônimos.
• Confira certificação do trânsito e CTN168§§2–3, inclusive temporalidade, antes de calcular prazo de habilitação.
• CPC534–535 orienta pagamento judicial contra Fazenda; RPV/precatório depende de regime próprio.
• Não use SELIC universal nem confunda crédito da Fazenda na falência com ativo tributário da empresa.
• Fonte regulamentar essencial indisponível impede peça operacional pronta e conclusão dependente; preserve prazos reais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 23 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
