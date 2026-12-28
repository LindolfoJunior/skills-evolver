---
name: "previdenciario-habilitacao-de-dependente-superveniente-em-pensao-por-morte"
description: "Instrui diagnóstico e eventual pedido de habilitação posterior em pensão por morte, distinguindo reconhecimento do vínculo, requisitos previdenciários, efeitos financeiros, reserva e repercussões sobre dependentes já habilitados. Use quando: Quando pessoa ainda não habilitada pretende participar de pensão existente, inclusive após reconhecimento de filiação ou união estável, sem presumir direito, retroativos ou exclusão dos demais."
---

# 100024 — Habilitação de Dependente Superveniente em Pensão por Morte (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Instrui diagnóstico e eventual pedido de habilitação posterior em pensão por morte, distinguindo reconhecimento do vínculo, requisitos previdenciários, efeitos financeiros, reserva e repercussões sobre dependentes já habilitados.

## Quando usar

Quando pessoa ainda não habilitada pretende participar de pensão existente, inclusive após reconhecimento de filiação ou união estável, sem presumir direito, retroativos ou exclusão dos demais.

## Prompt

Atue como advogado previdenciarista. Examine a pretensão de habilitação posterior em pensão por morte já existente. A expressão dependente superveniente descreve aqui a habilitação posterior, não prova que a relação jurídica surgiu depois do óbito. Não presuma concessão, retroação, fraude, cobrança ou ausência de devolução. Primeiro entregue diagnóstico; minuta utilizável apenas se os fatos e todas as fontes essenciais estiverem verificados. Nenhum protocolo ou compartilhamento de documentos sem autorização específica.

Solicite regime/ente, óbito, qualidade de segurado e eventual aposentadoria do instituidor; parentesco ou vínculo alegado e suas datas; idade e eventual condição relevante do requerente, representação, requerimentos anteriores e ciência de decisões; dados anonimizados da pensão existente, beneficiários, habilitações e pagamentos; decisões de família e previdenciárias com alcance, partes, recursos e trânsito; prova material pertinente; objetivo e notificação. Restrinja dados de crianças, saúde e terceiros ao estritamente necessário, em canal seguro.

1. Regime temporal e requisitos. Obtenha normas do óbito, mudanças e transições, sem confundir data da sentença declaratória com início da relação. Art.16 da Lei8213: identifique classe e requisitos próprios, presunção de dependência quando cabível e prova exigida nas demais; classe anterior exclui as seguintes. Filho e cônjuge/companheiro pertencem à mesma classe, não se excluindo apenas por esse vínculo. União estável, invalidez/deficiência, alimentos, filiação póstuma, guarda/tutela e RPPS exigem fontes próprias antes da conclusão. Considere Lei15108/2025 e decisões constitucionais pertinentes nos casos de equiparação, sem usar isoladamente EC103art23§6 original contra alteração posterior. Não imponha curatela como requisito universal de deficiência. Não exija sentença judicial transitada como único meio de demonstrar toda união estável ou filiação documentalmente reconhecida.
2. Prova. Vincule cada documento a fato e período, indique faltas sem inventar provas ou exigir número universal de testemunhas. Nas hipóteses alcançadas, art.16§§5º–6º prevê prova material contemporânea e condições específicas, com exceções legais; coteje versão temporal, regulamento e julgados aplicáveis antes de rejeitar ou aceitar prova exclusivamente testemunhal. Sentença de família deve ser examinada quanto aos seus efeitos previdenciários, não tratada como ordem automática de pagamento ao INSS. Verifique qualidade de segurado, requisitos do benefício e eventual exceção própria, sem inferir pela mera existência de pensionista anterior que toda condição nova está atendida.
3. Termo inicial e retroativos. Confronte arts74 e76: o primeiro contém prazos diferenciados de requerimento e o segundo disciplina habilitação posterior; não converta ausência de prescrição contra incapaz em direito automático desde o óbito. Tema223/TNU, na redação dos embargos de25/2/2021, delimita dependente absolutamente incapaz quando outro já estava habilitado e recebendo, do mesmo ou de outro grupo familiar, com início no requerimento administrativo mesmo observados os prazos do art.74. Distinga situações sem pagamento prévio, decisão vinculante, filiação póstuma e fatos diversos; obtenha acórdão integral/embargos e precedentes específicos antes de pedir retroação ou definir prazo concreto. Não use a versão inicial de2020 como tese atual. Para companheiro reconhecido depois, convivência anterior ao óbito não resolve sozinha todos os efeitos financeiros.
4. Valor global e divisão. O rateio igual do art.77 caput não dispensa a determinação do valor global segundo o regime. Para hipóteses regidas pelo art.23 da EC103, confira base, cota familiar de50% acrescida de10 pontos por dependente até100%, regras especiais de dependente inválido ou com deficiência intelectual, mental ou grave, alterações de condição e não reversibilidade das cotas de composição, com ressalva legal de cinco remanescentes. A entrada de novo dependente pode mudar o total, não apenas dividi-lo. Não aplique reversão histórica universal do art.77§1º contra EC103. Em RPPS estadual/municipal examine legislação local e transição do §8º. Sem dados completos e normas operacionais pertinentes, não estime retroativos ou cota definitiva; apresente cenários metodológicos e fontes faltantes.
5. Habilitação provisória e pagamentos. Examine art.74§§3º–5º: ação de reconhecimento pode permitir habilitação provisória para rateio, com pagamento da cota condicionado ao trânsito, salvo decisão judicial em contrário; nas ações com INSS há previsão de habilitação de ofício para rateio. A improcedência repercute na destinação proporcional dos valores retidos aos demais, conforme regras legais. Diferencie reserva, direito definitivo e liberação, sem prometer pagamento imediato. Art.74§6º prevê cobrança de valores indevidamente pagos por nova habilitação; isso afasta imunidade universal, mas não prova que toda cobrança é válida. Individualize boa-fé, título, contraditório, competência, descontos e precedentes atuais. Não desconte automaticamente de retroativos do requerente dívidas atribuídas a terceiros nem afirme que nenhum beneficiário devolverá valores.
6. Procedimento. Verifique canal administrativo atual, RPS/IN128 e alterações, CRPS, legitimidade, representação, participação dos demais pensionistas, sigilo e eventual intervenção do MP. Não presuma que todo caso pertence ao JEF, que todo dependente precisa demandar na Justiça de Família ou que prazo/recurso é uniforme. Se houver via judicial, confira competência, interesse, partes, valor e rito em fontes próprias. Tutela, liberação de reserva e pedido subsidiário exigem prova e requisitos específicos, não urgência presumida. Índices e prescrição/decadência dependem do objeto e fontes atuais, inclusive EC136 quando aplicável; não calcule sem cotejo. Não acuse irregularidade só porque a habilitação é tardia.

Saída: quadro de requisitos/provas/pendências; regime e fonte de cada conclusão; distinção entre termo inicial, reserva, rateio e cobrança; vias possíveis e riscos; diligências e, apenas se superados os bloqueios, minuta adequada com pedidos condicionados aos fatos. Registre URL oficial, versão, trecho efetivamente lido e limites. Sem fonte essencial, interrompa a minuta final e entregue somente análise preliminar. Admita inviabilidade ou regularidade da decisão quando demonstradas; não invente legislação, precedentes ou cálculos.

## Dicas

• Habilitação posterior não equivale necessariamente a relação surgida depois do óbito; confira vínculo, prova e requisitos na data relevante.
• Tema223/TNU atual contém alteração por embargos em2021 e pressupõe outro dependente já habilitado e recebendo. Não prometa retroativos universais por incapacidade ou sentença de filiação.
• Valor global pode mudar com o número ou condição dos dependentes sob EC103art23. Separe composição do valor e divisão individual.
• Reserva provisória não é pagamento definitivo; confira art.74§§3º–6º, decisões e contraditório antes de pedir liberação ou afastar cobrança.
• Não imponha compensação automática entre pessoas nem presuma imunidade à restituição. Proteja documentos de terceiros e de crianças.
• Sem normas de regime, atos operacionais ou julgados decisivos, limite o resultado ao diagnóstico e às diligências, sem cálculo conclusivo ou peça pronta para protocolo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
