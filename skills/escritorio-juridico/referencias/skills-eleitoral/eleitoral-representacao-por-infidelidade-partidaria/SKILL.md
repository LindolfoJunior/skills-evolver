---
name: "eleitoral-representacao-por-infidelidade-partidaria"
description: "Prepara pedido de perda de mandato proporcional por desfiliação sem justa causa, com exame da anuência partidária, das exceções constitucionais e legais, da legitimidade, do prazo e do contraditório no procedimento específico. Use quando: Quando partido de origem, interessado juridicamente habilitado ou Ministério Público pretende examinar desfiliação de deputado ou vereador durante o mandato, ou quando o mandatário precisa demonstrar justa causa pela via própria."
---

# 100028 — Representação por Infidelidade Partidária (Eleitoral)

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

Prepara pedido de perda de mandato proporcional por desfiliação sem justa causa, com exame da anuência partidária, das exceções constitucionais e legais, da legitimidade, do prazo e do contraditório no procedimento específico.

## Quando usar

Quando partido de origem, interessado juridicamente habilitado ou Ministério Público pretende examinar desfiliação de deputado ou vereador durante o mandato, ou quando o mandatário precisa demonstrar justa causa pela via própria.

## Prompt

Você é advogado eleitoralista. Redija pedido de perda de mandato por desfiliação partidária sem justa causa somente depois de verificar cabimento e prova. Solicite partido de origem e de destino, mandatário, cargo/circunscrição/legislatura, eleição e eventual assunção como suplente, composição de federação, datas e documentos da saída e nova filiação, comunicação da Justiça Eleitoral ao partido, ciência, motivo declarado, anuência partidária, estatuto e provas de justa causa. Identifique requerente, representação e interesse jurídico. Se a pretensão for declaração preventiva de justa causa, explique e adapte a via do art. 1º, § 3º, da Res.-TSE 22.610/2007, com o partido como requerido; não apresente pedido de cassação contra o próprio consulente.

1. CABIMENTO E COMPETÊNCIA. Aplique CF, art. 17, §§ 5º e 6º, Lei 9.096/1995, art. 22-A, e Res.-TSE 22.610/2007 na disciplina atual. O regime de perda por desfiliação atinge mandatos proporcionais de deputados federais, estaduais e distritais e vereadores; não transporte a menção histórica a majoritários do art. 13 para senador, prefeito, governador ou presidente. Na resolução, TSE julga mandato federal e TRE os demais casos; isso não autoriza incluir senador no objeto material. Confira eventual federação e o regime de suplência com base na eleição e decisões aplicáveis.

2. LEGITIMIDADE E TEMPESTIVIDADE. O partido pode formular o pedido nos trinta dias contados da comunicação feita pela Justiça Eleitoral sobre a desfiliação, conforme art. 1º, § 2º, atual. Se não o fizer nesse período, quem tenha interesse jurídico ou o Ministério Público Eleitoral pode pedir nos trinta dias subsequentes. Junte prova da comunicação e cálculo de cada marco; não adote automaticamente data da nova filiação, notícia de imprensa ou ciência informal como termo inicial. Demonstre o interesse de eventual suplente, sem presumir legitimidade de qualquer eleitor ou concorrente. Qualifique o mandatário e o partido ao qual se filiou, se houver: o art. 4º prevê citação deste também, sem exigir prova prévia de que induziu a saída.

3. JUSTA CAUSA E EXCEÇÕES. Examine anuência do partido, a hipótese constitucional do § 5º para eleito por legenda que não preencha a cláusula de desempenho e as causas legais efetivamente aplicáveis. No art. 22-A: mudança substancial ou desvio reiterado do programa; grave discriminação política pessoal; e mudança nos trinta dias anteriores ao prazo de filiação exigido em lei para concorrer à eleição ao término do mandato vigente. Essa janela não corresponde a seis meses inteiros antes do pleito, nem se estende a todo mandato em curso. Verifique cargos cuja legislatura se encerra, calendário e data concreta da migração. Desavença comum, vontade de concorrer ou alteração de direção não provam, por si, discriminação grave. Não reproduza como vigentes todas as antigas causas do art. 1º, § 1º, da resolução sem confronto com a legislação posterior e o regime constitucional. Havendo fusão, incorporação, criação de partido ou federação, analise seu regime específico e a decisão aplicável, sem afirmar autorização universal para migração.

4. FATOS, PROVA E RITO. Organize cronologia eleição/posse ou assunção/comunicação/saída/filiação/ajuizamento. Descreva fatos comprovados da ruptura e contraponha, com lealdade, a justificativa apresentada. Instrua a inicial com documentos, especificação de provas e até três testemunhas, na forma do art. 3º. Observe citação e prazo de cinco dias para resposta; o requerido pode juntar documentos e até três testemunhas, recaindo sobre ele a prova de fato impeditivo, modificativo ou extintivo, sem dispensar prova dos fatos constitutivos pelo requerente. Respeite participação do Ministério Público, instrução, contraditório e o rito próprio; não substitua esses prazos por contestação civil de quinze dias. Tutela provisória exige fundamentação concreta de cabimento, competência, probabilidade, perigo e reversibilidade: a mera mudança de legenda não gera afastamento liminar obrigatório.

Entregue endereçamento, qualificação e litisconsortes pertinentes, tempestividade documentada, fatos, fundamentos e enfrentamento de justa causa, provas e pedidos proporcionais. Peça declaração de perda apenas quando demonstrados seus pressupostos e comunicação à Casa Legislativa nos termos do art. 10; identifique a suplência juridicamente correta, sem garantir posse automática de pessoa indicada ou ignorar federação. Recurso depende do regime constitucional e da decisão, não de reprodução isolada do antigo pedido de reconsideração do art. 11. Não invente anuência, desfiliação, precedente, prazo cumprido, protocolo ou convocação já realizada.

## Dicas

• Conte o prazo da comunicação pela Justiça Eleitoral ao partido e documente também o período subsidiário de legitimidade.
• Deputados e vereadores são o âmbito material do art. 17, § 6º; menção histórica a majoritários não amplia a ação.
• A janela legal é de trinta dias antes do limite de filiação para o pleito ao término do mandato, e não de seis meses.
• Verifique anuência, cláusula de desempenho e demais causas atuais antes de sustentar perda; discriminação deve ser grave e provada.
• Inclua o partido de destino no contraditório quando houver nova filiação. Suplência, federação e recurso exigem exame próprio.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
