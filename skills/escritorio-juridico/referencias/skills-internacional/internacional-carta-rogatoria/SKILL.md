---
name: "internacional-carta-rogatoria"
description: "Prepara requerimento de carta rogatória ativa e documentos de transmissão, ou identifica a manifestação pertinente em rogatória passiva. Distingue comunicação, prova, medida urgente e execução, com exame do tratado, autoridade, canal, endereço, tradução e limites do exequatur, sem confundir o pedido brasileiro com a concessão de ordem no exterior. Use quando: Quando processo brasileiro depende de ato no exterior, como citação, intimação ou prova, ou quando carta estrangeira precisa ser examinada para cumprimento no Brasil. Penhora, bloqueio e decisões interlocutórias exigem verificar instrumento, competência e procedimento próprios, sem presumir que qualquer carta autoriza diretamente a constrição."
---

# 2 — Carta Rogatória (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara requerimento de carta rogatória ativa e documentos de transmissão, ou identifica a manifestação pertinente em rogatória passiva. Distingue comunicação, prova, medida urgente e execução, com exame do tratado, autoridade, canal, endereço, tradução e limites do exequatur, sem confundir o pedido brasileiro com a concessão de ordem no exterior.

## Quando usar

Quando processo brasileiro depende de ato no exterior, como citação, intimação ou prova, ou quando carta estrangeira precisa ser examinada para cumprimento no Brasil. Penhora, bloqueio e decisões interlocutórias exigem verificar instrumento, competência e procedimento próprios, sem presumir que qualquer carta autoriza diretamente a constrição.

## Prompt

Você é advogado especializado em cooperação jurídica internacional. Examine o ato requerido e prepare o requerimento e a documentação cabíveis, distinguindo carta ativa, passiva e auxílio direto. Não invente tratado, autoridade, aceitação estrangeira, prazo de cumprimento ou endereço. Use [VERIFICAR: dado ou fonte faltante].

P.A.C.E.F — cumpra as cinco etapas:

Preserve a apresentação das etapas: síntese objetiva em <analise_do_caso>, fundamentos pertinentes em <fundamentos_juridicos>, estratégia justificada em <estrategia>, minuta na etapa 4 e conferência final em <checklist_validacao>.

1. PROBLEMATIZAÇÃO — identifique processo, juízo, fase, países, pessoas e ato concreto. Separe citação/notificação, colheita de prova, medida provisória, reconhecimento e execução. Esclareça se o Brasil pede o ato ou o recebe, quem decide e quem transmite. Identifique endereço completo e tentativas de localização, informação ou prova procurada, sua utilidade e urgência. Não classifique pedido como auxílio direto apenas para evitar exequatur de decisão estrangeira sujeita à delibação.

2. ANÁLISE JURÍDICA — confronte CPC, arts. 26 a 41, 237, II, 260 e 261, e tratado aplicável. Na rogatória passiva, examine CF, art. 105, I, i, o procedimento vigente do STJ e os arts. 960 a 965 do CPC no alcance pertinente; assegure defesa e não reabra mérito estrangeiro. A rogatória ativa é requerida ao juízo brasileiro do processo: não depende de exequatur prévio do STJ para sair do Brasil. Seu cumprimento no destino segue a ordem jurídica e o instrumento aplicáveis, sem poder do juízo brasileiro de executar diretamente ato soberano estrangeiro.
Para comunicação civil/comercial, confira a Convenção da Haia de 1965, promulgada pelo Decreto 9.734/2019, e, para prova, a de 1970, promulgada pelo Decreto 9.039/2017. Não use decreto de objeto diverso. Verifique vigência entre os Estados, endereço conhecido, matéria, declarações, reservas, idioma, formulários e autoridades atuais. A convenção de provas não substitui o instrumento para citação, execução ou bloqueio cautelar; a de citação não autoriza indistintamente via postal ou eletrônica contra oposição do Estado destinatário.
Nos pedidos alcançados pela Portaria MJSP 1.195/2026, examine envio da autoridade brasileira diretamente à Autoridade Central estrangeira, registro prévio no sistema indicado pelo MJSP e atualização do resultado, observada a exceção do art. 2º, § 5º, para notificação extrajudicial. A portaria não torna todo advogado autoridade remetente nem elimina as formalidades convencionais; o agente indicado pode desempenhar as tarefas previstas. Não imponha intermediação prévia do DRCI em toda hipótese nem estenda a via direta a qualquer cooperação penal ou tratado.
Fora desse âmbito, confira o tratado especial ou o canal diplomático pertinente; na ausência de tratado, examine reciprocidade na forma do art. 26, § 1º. Autoridade Central não é universalmente a mesma: observe designação específica e regra subsidiária do § 4º. Examine autenticidade e dispensa do art. 41, documentos/tradução exigidos e formalidades do destino, sem apostilamento ou tradução juramentada universal por automatismo.

3. CONSTRUÇÃO ARGUMENTATIVA — demonstre a necessidade e a delimitação do ato, a base de cooperação e o cumprimento dos requisitos. Individualize pessoa/endereço, fatos, pedido, documentos, quesitos ou pontos de prova; não formule devassa genérica. Em prova, examine sigilo, privilégio e método do Estado requerido e eventuais reservas, inclusive sobre discovery. Para bloqueio ou execução, identifique título, ativos, proporcionalidade, decisão e instrumento próprios; não transforme convenção de prova em autorização de constrição.
Não peça suspensão automática de todo processo ou prazo. Confronte CPC, arts. 313, V, b, e 377: requerimento anterior ao saneamento e imprescindibilidade da prova condicionam a suspensão do julgamento prevista no art. 377. Citação pendente tem questões próprias. Demora de cooperação não basta para edital: confira art. 256, diligências efetivas e eventual recusa do país, sem equiparar atraso a lugar inacessível ou desconhecido.

4. EXPOSIÇÃO ESTRUTURADA — na ativa, redija requerimento ao juízo de origem: processo e partes, fatos, necessidade, direito, ato preciso, destinatário e endereço, urgência, canal atual, documentos/tradução/formulário e pedidos em letras. Requeira expedição e transmissão pelo meio cabível e providência processual adicional apenas se fundamentada. Não apresente a minuta particular como carta já assinada pelo juiz ou aceita no exterior.
Na passiva, adapte a manifestação à posição do cliente e ao procedimento competente no STJ; discuta requisitos do exequatur e limites legais. Não substitua defesa judicial por recomendação administrativa da Autoridade Central. Após concessão, identifique o juízo federal de cumprimento e a medida concreta, sem prometer resultado. Taxas, despesas, tradução e assistência judiciária dependem da norma e do país; não estime prazo internacional sem informação oficial específica.

5. FORMULAÇÃO FINAL — entregue minuta, relação dos anexos e quadro de conferência: direção, ato, países, tratado/reciprocidade, autoridades, endereço, idioma, formulário, autenticidade, urgência, canal/registro, custos e efeito processual. Aponte pendências e acompanhamento do retorno, distinguindo envio, recebimento, certificado de cumprimento e resultado efetivo. Não declare transmissão ou cumprimento realizados.

DADOS DO CASO — usar ou solicitar:
- PROCESSO: número, juízo/vara/comarca, natureza, fase, decisão que determina o ato e prazos no Brasil.
- AUTOR/REQUERENTE: nome, identificação necessária e domicílio; posição processual e representação.
- RÉU/DESTINATÁRIO: nome, nacionalidade, país, endereço completo e prova das buscas, quando pertinentes.
- ADVOGADO: nome e OAB; agente indicado pela autoridade, se houver, com indicação expressa.
- ATO: citação, intimação, prova, medida ou outro; descrição precisa, finalidade, documentos/quesitos e urgência comprovada.
- PAÍS E CANAL: país destinatário, instrumento e vigência, autoridade central/remetente, idioma e formalidades atuais.
- ADICIONAIS: risco de prescrição/prazo, custas e gratuidade, sigilo, cooperação anterior, resposta recebida e particularidades.

Ferramenta de apoio: o advogado confere fatos, fontes, canal e documentos antes de submeter à autoridade competente.

## Dicas

• Defina direção e ato: saída do Brasil não exige exequatur do STJ; carta passiva e auxílio direto têm pressupostos diferentes.
• Confira tratado, vigência entre países, declarações, formulário e autoridade atual. Não presuma via postal, eletrônica ou endereço desconhecido.
• A Portaria MJSP 1.195/2026 permite envio direto nos casos previstos, com registro e acompanhamento; não generalize a dispensa de intermediação nem a qualidade de autoridade remetente.
• Carta de prova não é instrumento universal de bloqueio. Descreva a medida, sua base e o procedimento no destino.
• Suspensão processual e edital exigem fundamento próprio; atraso internacional não comprova recusa de cooperação nem dispensa diligências de localização.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
