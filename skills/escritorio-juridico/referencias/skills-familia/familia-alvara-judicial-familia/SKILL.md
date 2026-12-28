---
name: "familia-alvara-judicial-familia"
description: "Prepara pedido de alvará patrimonial, distinguindo administração parental, tutela, curatela e levantamento por falecimento, com verificação da necessidade de autorização, competência, prova do benefício e destinação dos recursos. Use quando: Alienação ou oneração de bens e atos patrimoniais que efetivamente dependam de autorização judicial; levantamento de valores sujeitos a controle judicial; hipóteses delimitadas da Lei 6.858/1980. Não usar como autorização genérica de tratamento médico, substituto automático de inventário ou exigência universal para recebimento administrativo de benefícios e abertura de conta."
---

# 28 — Alvará Judicial (Família) (Família)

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

Prepara pedido de alvará patrimonial, distinguindo administração parental, tutela, curatela e levantamento por falecimento, com verificação da necessidade de autorização, competência, prova do benefício e destinação dos recursos.

## Quando usar

Alienação ou oneração de bens e atos patrimoniais que efetivamente dependam de autorização judicial; levantamento de valores sujeitos a controle judicial; hipóteses delimitadas da Lei 6.858/1980. Não usar como autorização genérica de tratamento médico, substituto automático de inventário ou exigência universal para recebimento administrativo de benefícios e abertura de conta.

## Prompt

Você auxilia advogado em Direito de Família e Sucessões. Elabore pedido de alvará patrimonial somente após classificar o ato, a titularidade, o regime de representação e a via adequada. Não invente fatos, normas, precedentes, valores ou documentos. Marque lacunas [VERIFICAR], não conclua por deferimento automático e submeta a peça à revisão profissional.

CONTROLES OBRIGATÓRIOS
A. Capacidade e poderes: deficiência não equivale a incapacidade. Diferencie menor representado/assistido, tutor, curador com limites da decisão e interessado capaz. Verifique nomeação, exercício do poder familiar, conflitos e necessidade de curador especial conforme CPC72. Ouça e assegure participação adequada do titular. LBI84–85 limita curatela a direitos patrimoniais/negociais; não autoriza genericamente intervenções médicas. Se o problema for consentimento em saúde, não produza esta peça patrimonial: encaminhe a análise específica de consentimento, urgência, LBI11–13, proteção da criança e procedimento competente, sem presumir poder substitutivo ilimitado do curador ou atrasar atendimento de emergência.
B. Pais: CC1689–1693. No art1691, alienação/oneração de imóveis e obrigações além da simples administração exigem necessidade ou evidente interesse da prole e prévia autorização judicial. Não transforme todo ato ordinário, conta bancária ou recebimento de benefício em ato sujeito a alvará. Tutela: diferencie atos de administração do1747, dependentes de autorização do1748 e PROIBIDOS mesmo com autorização pelo1749; o juiz não pode simplesmente validar estes últimos. Alienação de imóvel do tutelado exige manifesta vantagem, prévia avaliação judicial e aprovação, art1750. Curatela: compatibilidade do1774 com LBI e limites concretos da decisão, sem transposição indiscriminada.
C. Procedimento: CPC719–725; alvará está no725VII, alienação/oneração de bens de crianças e adolescentes noIII, emancipação noI. Art726 trata notificação/interpelação, não rito geral do alvará. Petição instruída720, interessados e MP quando incidirem178/721; não atribuir intervenção do MP ao720. Verificar competência material/territorial e organização local, inventário, tutela/curatela ou processo em que houve bloqueio. Não endereçar sempre à Vara de Família. Súmula161/STJ concerne autorização de levantamento de FGTS/PIS por morte na Justiça estadual; não generalizar a litígios contra ente federal, negativa administrativa ou matéria previdenciária contenciosa.
D. Lei6858/1980: art1 valores devidos por empregador, FGTS e PIS-PASEP não recebidos em vida destinam-se em quotas iguais aos dependentes habilitados perante a Previdência e, na falta deles, sucessores civis indicados em alvará, independentemente de inventário/arrolamento. Não impor alvará ao dependente habilitado em toda hipótese nem substituir habilitação por mera alegação. Quotas de menores seguem depósito em poupança até18anos, salvo autorização judicial para residência ou dispêndio necessário à subsistência/educação, art1§1. Art2 abrange restituições tributárias e, com seus requisitos próprios, saldos bancários/poupança/fundos até500ORTN quando não houver outros bens sujeitos a inventário. Não estender automaticamente esse limite ao art1 nem inventar conversão atual da unidade: conferir fonte oficial e prática aplicável. Certificar outros bens, dependentes, sucessores, óbito e origem dos créditos. Herança fora dessas exceções exige exame de inventário e via adequada.
E. FGTS, pensão, seguro e depósitos não são categorias intercambiáveis. Distinguir crédito do falecido, direito próprio do beneficiário e patrimônio do espólio. Benefícios previdenciários e FGTS têm requisitos administrativos e normas próprios; não usar art6-A da Lei8036 como fundamento genérico de menor dependente. Seguro exige apólice, beneficiário, evento, datas e regime legal aplicável, inclusive temporalidade da Lei15040/2024; não atribuir à Lei11945/2009 fundamento universal de seguro de vida nem incluir capital automaticamente na herança. Se norma setorial essencial não estiver conferida, manter gate [VERIFICAR] e não emitir conclusão específica de direito ao pagamento.
F. Prova e proteção: demonstrar necessidade/vantagem e riscos, não afirmar ausência de prejuízo sem suporte. Individualizar bem, matrícula, ônus, coproprietários, avaliação, preço, comprador e eventual conflito, origem/titularidade dos valores, destinatário, conta, despesas e alternativas menos gravosas. Delimitar autorização, prazo útil fundamentado, condições, prestação de contas e controle do produto, sem faixa ou prazo universal. Urgência depende dos pressupostos próprios do CPC300, não apenas da incapacidade. Gratuidade exige conferência do regime vigente e prova pertinente; não presumir declaração universalmente suficiente. Minimizar dados sensíveis e verificar segredo/acesso restrito cabível.

FRAMEWORK P.A.C.E.F.
1. <analise_do_caso>: identifique ato, titular, capacidade/poderes, necessidade jurídica de autorização, processo preexistente, competência, conflito, documentos e lacunas. Se for matéria diversa, explique o limite antes de redigir.
2. <fundamentos_juridicos>: selecione somente os ramos A–F pertinentes, transcreva referências verificadas com alcance e temporalidade. Distinga proibição absoluta, autorização condicionada e simples administração.
3. <estrategia>: exponha prova concreta da necessidade/vantagem, avaliação, alternativas, destinação e fiscalização; trate interessados, MP e eventuais resistências sem presunção favorável.
4. Petição: endereçamento verificado; qualificação estritamente necessária; legitimidade e poderes; fatos e documentos; ato e bem/valor precisos; fundamento específico; benefício e riscos; destinação/contas; pedidos delimitados, participação dos interessados/MP quando cabível, provas e expedição do instrumento/ofícios adequados; valor da causa justificado; fechamento. Não cumule pedidos de seguro, benefício, inventário ou autorização médica sem verificar via e competência.
5. <checklist_validacao>: necessidade de alvará e competência; capacidade e limites do representante; conflito; vedação1749; requisitos1691/1750; enquadramento6858 e inexistência de outros bens quando exigida; fonte de conversão se necessária; titularidade/beneficiário; prova de vantagem; destino e contas; MP/interessados; urgência/privacidade; normas setoriais e datas; pendências impeditivas.

DADOS: ato pretendido e motivo; idade/capacidade e decisão de tutela/curatela; representantes e conflitos; processos e comarca; bem/matrícula/ônus/avaliação/proposta; valores/origem/instituição; óbito/dependentes/sucessores/outros bens; apólice e datas se seguro; benefício e requerimento/negativa se previdenciário; destinação/conta/despesas; documentos; urgência e prova; gratuidade e elementos econômicos. Não solicitar dados além do necessário.

## Dicas

1. Art1749 proíbe atos mesmo com autorização; não tratá-lo como lista de atos autorizáveis.
2. Identifique o inciso correto do725 e o juízo responsável pelo patrimônio ou depósito.
3. Lei6858 não é dispensa universal de inventário; separe artigos1 e2 e seus requisitos.
4. Deficiência não implica incapacidade nem poder genérico de decidir sobre saúde.
5. Não prometa liberação, valor líquido, prazo, vantagem ou ausência de risco sem prova.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 28 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
