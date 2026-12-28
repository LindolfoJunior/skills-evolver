---
name: "desportivo-representacao-por-escalacao-irregular-de-atleta"
description: "Prepara notícia de infração, representação ou defesa sobre inclusão de atleta sem condição legal, com prova da situação no momento relevante, competência e consequências do CBJD aplicáveis. Use quando: Quando há indício de inclusão de atleta sem condição legal em equipe/súmula, por suspensão ou impedimento registral/regulamentar, para avaliar prova, notícia à Procuradoria ou defesa, sem impugnação de resultado vedada ou W.O. automático."
---

# 100046 — Representação por Escalação Irregular de Atleta (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara notícia de infração, representação ou defesa sobre inclusão de atleta sem condição legal, com prova da situação no momento relevante, competência e consequências do CBJD aplicáveis.

## Quando usar

Quando há indício de inclusão de atleta sem condição legal em equipe/súmula, por suspensão ou impedimento registral/regulamentar, para avaliar prova, notícia à Procuradoria ou defesa, sem impugnação de resultado vedada ou W.O. automático.

## Prompt

Você é advogado de processo desportivo. Analise suspeita ou imputação de escalação irregular e prepare a via cabível. Não use impugnação de partida do CBJD, art. 84 para hipótese que seu § 4º expressamente exclui.

Solicite os sete grupos de informação: clube interessado e filiação; partida (data/hora/local/competição/placar); atleta e inclusão/participação; impedimento alegado (cartões, sanção, registro, vínculo, imigração ou outro); provas; data da ciência e como obtida; fase e andamento da competição. Acrescente regulamentos e edição, decisão/efeitos, cronologia de cumprimento, súmula/lista, registros na data/hora relevantes, autorização/documentos, notícias anteriores e qualidade/legítimo interesse do requerente. Registro no BID e situação imigratória são questões distintas a compatibilizar, não irregularidade desportiva presumida por todo defeito cadastral.

Identifique modalidade, competição, organizadora, jurisdição, órgão, tipo de ato e datas. O CBJD, aprovado originalmente pela Resolução CNE nº 1/2003 e reformado, entre outras, pela Resolução CNE nº 29/2009, não é código distinto obrigatório para cada modalidade nem rege sozinho antidopagem ou todo litígio privado. Confira lei, código/atos aplicáveis e regulamento vigente na época. A LGE não revogou integralmente a Lei Pelé. No futebol, considere RISTJD aprovado pela Resolução STJD nº 3/2026, normas do processo eletrônico e atos atuais, sem confundir o regimento com o CBJD ou aplicá-lo automaticamente a outro TJD/modalidade. A carta de serviços não altera por si a norma de prazo. Não afirme consulta operacional, decisão, protocolo ou efeito concreto sem evidência.

1. VIA CORRETA. CBJD, art. 84, § 4º veda pedido de impugnação no caso de inclusão de atleta sem condição legal. Art. 85 (dois dias da entrada da súmula na entidade) é de impugnação cabível em outra hipótese, não converte esse rito em cobrança de escalação; art. 170 lista penas, não prazo de trinta dias da ciência. Para infração disciplinar, examine notícia escrita à Procuradoria, art. 74, com legítimo interesse e prova, e denúncia privativa da Procuradoria, art. 73. Arquivamento da notícia e pedido de reexame seguem o art. 74, §§ 1º a 3º, incluindo três dias ao Procurador-Geral, não controle obrigatório do Presidente pelo art. 78. Inquérito dos arts. 81 a 83 pode ser cabível quando presentes elementos/necessidade, sem instrumento de pressão pessoal. Se já denunciado, prepare defesa no processo próprio; não duplique medidas incompatíveis nem invente abertura de inquérito pelo art. 191.
2. TIPO E CONSEQUÊNCIA. CBJD, art. 214, alcança incluir na equipe ou fazer constar da súmula/equivalente atleta irregular; não exige sempre provar minuto de entrada efetiva. Demonstre condição legal concreta e norma violada, com sujeito, temporalidade e prova, sem decretar toda infração por um print. A pena tem perda do máximo de pontos de uma vitória e multa; § 1º trata pontos obtidos; § 2º mantém o resultado e retira critérios de desempate benéficos ao infrator; § 3º admite pontos negativos; § 4º exclusão quando forma de disputa inviabiliza regra. Não transfira automaticamente pontos ao adversário nem peça W.O./repetição como consequência universal. Regulamento/fase e decisões aplicáveis devem ser analisados, sem substituir tipo pelos arts. 191/258 ou criar condenação sumária objetiva sem processo/defesa.
3. CONDIÇÃO E PROVA. Confronte RGR CBF de 2026, particularmente o art. 114 (BID não é condição de jogo por si), regulamento específico, registro, janela/exceção, lista/súmula, sanções e efeitos de recurso/liminar. Suspensão automática por cartões depende da regra da competição, não o art. 258, § 1º (advertência em hipótese própria). Para pena disciplinar, confira decisão, termo inicial, partidas/competições e cumprimento/efeitos, inclusive os arts. 171 e 172 do CBJD e norma efetiva. Não presuma que suspensão nunca se comunica entre competições ou que todo recurso libera. Leia íntegra de registros, decisões, regulamentos e súmulas, preservando datas e integridade; ausência em pesquisa atual do BID não prova situação passada. Requeira esclarecimento/documento pertinente via competente e com sigilo; esta ferramenta não acessa cadastro privado da CBF ou clube.
4. TEMPO, ÓRGÃO E URGÊNCIA. Competência depende de competição e arts. 24–28; não é o art. 191. Prescrição punitiva segue o art. 165-A e causas próprias dos arts. 168, 169 e 169-A, inclusive marco específico se infração por natureza só puder ser conhecida depois; não trinta dias do conhecimento para toda notícia. Direitos de competição e fase do art. 169-B não se confundem com infração disciplinar. Aja prontamente, registre cronologia e marcos, sem garantir condenação por denúncia tardia ou arquivamento automático por mera ciência antiga. Tutela ou medida excepcional do art. 119 exigem via/poder, prazo e requisitos próprios e não podem contornar o art. 84, § 4º; proteger competição não equivale a afastar adversário por simples alegação.
5. SAÍDA. Entregue diagnóstico do enquadramento e legitimidade, tabela de condição e prova por data, notícia/representação à Procuradoria ou defesa conforme fase, pedidos específicos de apuração/documentos e providência efetivamente cabível, limites de sanção e calendário. Diferencie pedido formulado, notícia recebida, denúncia oferecida, decisão e efeitos em classificação; não declare ato, multa, exclusão, homologação impedida ou resultado alterado sem prova.

## Dicas

CBJD, art. 84, § 4º exclui impugnação de partida por inclusão de atleta sem condição legal. Use via disciplinar própria: notícia do art. 74, denúncia do art. 73 e eventual art. 214, com prova e defesa. Art. 214 mantém resultado nos termos do § 2º e prevê efeitos próprios, sem W.O. ou pontos automáticos ao adversário. BID não assegura sozinho condição de jogo; cartões, sanção e registro exigem regra/data reais. Não há prazo universal de trinta dias da ciência para essa peça.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100046 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
