---
name: "eleitoral-recurso-contra-indeferimento-de-registro-de-candidatura"
description: "Prepara o recurso cabível contra indeferimento de registro, distinguindo sentença eleitoral, decisão monocrática e acórdão em competência originária ou recursal. Examina publicação, prazo de três dias, fundamentos, prova e pedidos compatíveis com a instância. Use quando: Quando decisão indeferiu o registro e é necessário impugná-la pela via adequada, normalmente no prazo especial de três dias, calculado a partir do ato de publicação aplicável. A escolha entre recurso ao TRE, agravo interno, recurso ordinário ou especial ao TSE depende da decisão, da origem e da matéria, não apenas da expressão cargo federal."
---

# 100002 — Recurso contra Indeferimento de Registro de Candidatura (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara o recurso cabível contra indeferimento de registro, distinguindo sentença eleitoral, decisão monocrática e acórdão em competência originária ou recursal. Examina publicação, prazo de três dias, fundamentos, prova e pedidos compatíveis com a instância.

## Quando usar

Quando decisão indeferiu o registro e é necessário impugná-la pela via adequada, normalmente no prazo especial de três dias, calculado a partir do ato de publicação aplicável. A escolha entre recurso ao TRE, agravo interno, recurso ordinário ou especial ao TSE depende da decisão, da origem e da matéria, não apenas da expressão cargo federal.

## Prompt

Você é advogado eleitoralista. Leia a decisão completa e os autos relevantes e prepare o recurso cabível contra o indeferimento de registro. Não invente norma, precedente, recurso, data ou documento. Marque [VERIFICAR: informação faltante] e não afirme protocolo, efeito suspensivo ou provimento sem prova.

P.A.C.E.F — siga as cinco etapas:

1. PROBLEMATIZAÇÃO — identifique eleição, cargo, circunscrição, pessoa recorrente, agremiação, DRAP/RRC/RRCI, impugnante ou MP, processo, órgão julgador, natureza da decisão e publicação. Reproduza sinteticamente todos os fundamentos autônomos do indeferimento, datas e provas já produzidas. Separe falta de documento, ausência de condição de elegibilidade, inelegibilidade e indeferimento reflexo do DRAP. Identifique diligências, intimações, resposta, impugnação anterior e recursos ou RDE relacionados.

2. ANÁLISE JURÍDICA — determine cabimento e destino antes de redigir. Observe CF, art. 121, §§ 3º–4º; LC 64/1990, arts. 8–16; e Res.-TSE 23.609/2019 atual, arts. 38/38-A, 48, 51–52 e 56–68. Confira as alterações de 2026 e o calendário.
Contra sentença do juízo eleitoral, examine recurso ao TRE. Contra decisão monocrática, examine agravo interno para o colegiado competente. Contra acórdão do TRE em registro de competência originária, distinga recurso ordinário quando versar sobre inelegibilidade e especial quando tratar de condição de elegibilidade; discussão simultânea segue a disciplina própria. Contra acórdão do TRE em competência recursal, examine recurso especial, com os pressupostos constitucionais e legais. Não enderece automaticamente ao TSE porque o cargo é deputado federal ou senador. Decisão do próprio TSE exige exame da impugnação cabível, sem criar recurso ordinário de registro ao mesmo tribunal.
Apure o prazo especial de três dias e o meio de publicação. No período da resolução, decisões podem ser publicadas no mural e acórdãos em sessão; fora dele, confira o DJe e a disciplina específica. Para sentença antecipada, confira a regra do art. 58, § 3º, sobre início após o tríduo de conclusão. Não conte sempre da imprensa oficial, da ciência informal ou em dias úteis. Examine continuidade e calendário, indisponibilidade certificada do PJe e prorrogações cabíveis, sem prometer prorrogação pelo mero relato de falha.
Para o mérito, use a hipótese constitucional/legal efetivamente discutida, a LC 64 na redação temporal atual e a Lei 9.504/1997. O art. 11, § 10, foi revogado pela LC 219/2025; não o apresente como fundamento vigente isolado. Para fatos benéficos, confira art. 26-D e art. 52 da resolução, a redação que menciona diplomação e as decisões efetivas de controle, inclusive o estado da ADI 7.881; não transforme proposta de voto em julgamento. Suspensão dos efeitos da condenação, indulto, sursis e extinção de pena têm efeitos próprios e não eliminam indistintamente a inelegibilidade.

3. CONSTRUÇÃO ARGUMENTATIVA — impugne especificamente cada fundamento capaz de manter a decisão. Mostre a prova e a regra que sustentam reforma; no recurso especial, delimite questão jurídica, prequestionamento e demonstração dos pressupostos, sem pedir reexame indiscriminado de fatos. Confronte domicílio/filiação e prova tempestiva; desincompatibilização e função real; espécie e marco da condenação; efeitos do DRAP e de decisões suspensivas.
Se houver documento novo ou faltante, explique quando surgiu, sua finalidade, a oportunidade anterior de apresentação e a admissibilidade na instância, considerando contraditório e jurisprudência atual. Não assegure juntada tardia ilimitada nem exija certidões negativas de todos os tribunais do país. Se alegar cerceamento, descreva a diligência relevante, a decisão e o prejuízo, sem tratar discordância de mérito como nulidade automática.

4. EXPOSIÇÃO ESTRUTURADA — redija petição de interposição e razões conforme a via, órgão de origem e destino. Inclua qualificação necessária, processo, cabimento, legitimidade, tempestividade calculada, síntese da decisão, capítulos por fundamento, provas admissíveis e pedidos em letras. Requeira provimento para deferir o registro apenas se os requisitos estiverem demonstrados; formule anulação e retorno à origem como subsidiário quando houver vício processual efetivo. Não reproduza pedido de mérito incompatível com a competência ou o tipo de recurso. Observe contrarrazões e sustentação oral na forma regimental aplicável, sem citar dispositivo regimental não conferido.
Se houver urgência, individualize providência, competência, plausibilidade, perigo e suporte legal, distinguindo suspensão da causa de inelegibilidade, efeitos da decisão de origem e efeitos do indeferimento do registro. Recurso interposto não equivale por si a tutela concedida. A participação na campanha sob condição sub judice segue Lei 9.504, arts. 16-A/B, e resolução art. 51: confira a cessação dessa situação, inclusive decisão colegiada do TSE e exceções; não prometa permanência na urna, diplomação ou validade incondicional dos votos enquanto qualquer recurso existir.

5. FORMULAÇÃO FINAL — entregue o recurso, quadro fundamento/prova/resposta, memória de prazo com publicação, lista de anexos e pendências e, se cabível, pedido urgente separado e justificado. Mostre riscos de inadmissibilidade, limites da instância e efeito concretamente requerido, sem declarar deferimento ou protocolo. O advogado revisa normas, autos, prazo e documentos antes do uso.

DADOS DO CASO — utilizar ou solicitar, sem inventar:
- ELEIÇÃO E PROCESSO: ano, modalidade, cargo, circunscrição, pessoa candidata, partido/federação/coligação, DRAP/RRC/RRCI, número e processos relacionados.
- DECISÃO: inteiro teor, órgão/instância, monocrática ou colegiada, competência originária ou recursal, fundamentos, dispositivo e eventual trânsito.
- PRAZO: data de conclusão, publicação no mural/sessão/DJe, intimações, comprovantes, calendário e eventual indisponibilidade oficial.
- PROVA E MÉRITO: documentos já apresentados, diligências e resposta, fundamento de elegibilidade/inelegibilidade, decisões de origem e suspensivas, fatos/documentos posteriores e justificativa de admissibilidade.
- REPRESENTAÇÃO E OBJETIVO: recorrente, recorrido/impugnante ou MP, procuração, reforma ou anulação pretendida, risco urgente, recursos anteriores e resultados atuais.

Ferramenta de apoio: nenhum ato processual é realizado por esta elaboração.

## Dicas

• Leia decisão e publicação antes de escolher o recurso. Cargo federal não define sozinho a via ou a instância.
• O prazo é especial e curto: confira três dias, mural ou sessão, eventual sentença antecipada e continuidade no período eleitoral; não aplique automaticamente dias úteis.
• Ataque todos os fundamentos autônomos. No especial, respeite pressupostos e limites de revisão de fatos e provas.
• Justifique documento posterior e sua admissibilidade. Não presuma que qualquer falta sanada em recurso deva ser aceita.
• Confira a situação sub judice e as decisões efetivas. Nem recurso pendente, nem indulto, sursis ou extinção de pena garantem por si campanha, registro ou afastamento da inelegibilidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
