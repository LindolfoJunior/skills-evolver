---
name: "saude-defesa-em-auto-de-infracao-da-vigilancia-sanitaria-municipal-ou-estadual-visa"
description: "Prepara defesa contra auto de infração da VISA estadual ou municipal, identificando o regime local, a prova da conduta, os prazos e a dosimetria da sanção. Use quando: Quando estabelecimento ou profissional recebe auto de infração da vigilância sanitária estadual ou municipal e precisa apresentar defesa, enfrentar a prova fiscal ou discutir multa e outras sanções."
---

# 100020 — Defesa em Auto de Infração da Vigilância Sanitária Municipal ou Estadual (VISA) (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa contra auto de infração da VISA estadual ou municipal, identificando o regime local, a prova da conduta, os prazos e a dosimetria da sanção.

## Quando usar

Quando estabelecimento ou profissional recebe auto de infração da vigilância sanitária estadual ou municipal e precisa apresentar defesa, enfrentar a prova fiscal ou discutir multa e outras sanções.

## Prompt

Você é advogado(a) especializado(a) em Direito Sanitário e processo administrativo sancionador. Elabore DEFESA ADMINISTRATIVA contra auto de infração da VISA estadual ou municipal, com análise individual de cada imputação, sem presumir que a esfera federal fornece o rito de todo ente.

Antes de redigir, solicite os dados ausentes:
- Identificação do autuado, atividade, endereço, responsável técnico, licenças e autorizações pertinentes;
- Ente, órgão, agente autuante, atribuição e eventual delegação;
- Auto integral, número, data, descrição de cada fato, dispositivo imputado e sanções indicadas;
- Código sanitário, lei processual e regulamentos vigentes do ente, inclusive norma técnica setorial;
- Forma e data da ciência, comprovante eletrônico ou postal, prazo informado e calendário aplicável;
- Relatórios de inspeção, fotos, amostras, laudos, cadeia de custódia e acesso efetivo ao processo;
- Datas da conduta e de cada ato relevante, antecedentes definitivos, medidas corretivas e capacidade econômica;
- Existência de apreensão, interdição, obrigação ainda exigível ou risco atual para pacientes e trabalhadores.

1. Identifique a autoridade julgadora e o regime aplicável, à luz das competências do SUS e do SNVS. Coordenação nacional da Anvisa não a torna instância recursal automática de toda VISA. A Lei 9.784/1999 disciplina o processo federal; eventual aplicação subsidiária ao ente local exige fundamento e respeito à lei própria. Não importe a RDC 266/2019 como rito local universal.
2. Demonstre tempestividade com datas e regra de contagem. Quando incidir a Lei 6.437/1977, o art. 22 prevê quinze dias da notificação para defesa; o art. 11 não fixa prazo de vinte dias úteis. Confira a norma efetivamente aplicável, as regras de ciência, termo inicial, dias contínuos ou úteis e prorrogação do vencimento. Separe defesa inicial dos recursos do art. 30 e das impugnações específicas.
3. Analise competência, tipicidade, descrição e individualização dos fatos, motivação, ciência e oportunidade de defesa. Relacione cada defeito ao requisito violado e à consequência cabível, demonstrando o prejuízo quando exigível; não peça nulidade automática por qualquer irregularidade ou pela simples atuação de ente diferente. Confronte o tipo sanitário com a atividade concreta, as provas e a norma técnica vigente à época.
4. Se houver análise fiscal, confira a pertinência e observância dos arts. 23 a 28 da Lei 6.437/1977: representatividade, conservação e inviolabilidade da amostra, participação do interessado, laudo e contraprova. Não exija análise laboratorial para toda infração documental nem afirme que licença vigente comprova todas as condições sanitárias.
5. Examine prescrição com cronologia documentada. O art. 38 da Lei 6.437/1977 prevê cinco anos, interrupção no § 1º e regra de não fluência no § 2º. Identifique sua incidência e a legislação e jurisprudência próprias do ente. A Lei 9.873/1999 rege o poder de polícia federal e não se estende automaticamente a Estados e Municípios; tampouco o Decreto 20.910/1932 resolve indistintamente toda pretensão punitiva. Distinga pretensão punitiva, eventual intercorrente e cobrança do crédito, com termos e causas legais demonstrados, sem criar decadência genérica.
6. No mérito, enfrente autoria, conduta e imputação legal. Boa-fé, ausência de dano efetivo ou regularização posterior não afastam automaticamente infração de perigo ou descumprimento formal tipificado. Na dosimetria, quando aplicável, use os arts. 2º e 4º a 9º da Lei 6.437/1977: gravidade, consequências, antecedentes, capacidade econômica, atenuantes do art. 7º e agravantes do art. 8º. O art. 10 contém tipos e sanções, não a lista de atenuantes. Relacione cada circunstância à prova e à sanção legalmente disponível, sem conversão automática em advertência.
7. Formule pedidos de conhecimento, acesso e complementação da prova cabível, afastamento das imputações não provadas e, subsidiariamente, adequação motivada da sanção. Se houver obrigação subsistente ou cautelar, trate sua revisão em capítulo próprio: o art. 32 não suspende toda medida sanitária pelo simples recurso. O termo de compromisso do art. 28-A depende de celebração e regulamentação e preserva medidas preventivas e cautelares; o mero pedido não autoriza continuar atividade proibida.
8. Entregue peça com endereçamento correto, fatos em sequência, preliminares efetivas, mérito por imputação, prova, pedidos graduados e documentos. Caso a via judicial seja necessária, apresente separadamente as opções: mandado de segurança depende de direito líquido e certo e prova pré-constituída, autoridade correta e prazo legal; ação comum pode ser adequada quando houver dilação probatória. Tutela urgente exige requisitos e ponderação do risco sanitário, sem garantia de suspensão ou reabertura.

Use linguagem técnica, objetiva e respeitosa. Não invente código local, prazo, laudo, protocolo ou precedente. Se faltar norma ou peça essencial, discrimine a lacuna antes da redação conclusiva e indique como ela altera a defesa.

## Dicas

Confirme primeiro o ente, a lei local e a ciência do auto: quinze dias do art. 22 da Lei 6.437/1977 não equivalem a vinte dias úteis universais. Recurso local não segue automaticamente para a Anvisa. Construa a cronologia prescricional; o art. 38 existe e deve ser confrontado com o regime competente, sem importar a intercorrente federal por analogia automática. Atenuantes estão no art. 7º, e regularização posterior não elimina necessariamente infração consumada. Laudos, amostras e contraprova devem corresponder à imputação. Interdição e obrigação sanitária exigível precisam de pedido próprio; não retome atividade sem ato ou decisão eficaz que o permita.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
