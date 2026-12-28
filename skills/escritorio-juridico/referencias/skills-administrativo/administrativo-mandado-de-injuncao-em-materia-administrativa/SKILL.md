---
name: "administrativo-mandado-de-injuncao-em-materia-administrativa"
description: "Avalia falta total ou parcial de norma que inviabilize direito constitucional e prepara mandado de injunção, individual ou coletivo, apenas quando demonstrados cabimento, legitimidade e mora normativa. Use quando: Quando a falta de regulamentação inviabiliza direito, liberdade constitucional ou prerrogativa inerente à nacionalidade, soberania ou cidadania. Distinguir omissão normativa de mero descumprimento de norma existente, sem impor subsidiariedade genérica ou prometer suprimento judicial."
---

# 100039 — Mandado de Injunção em Matéria Administrativa (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia falta total ou parcial de norma que inviabilize direito constitucional e prepara mandado de injunção, individual ou coletivo, apenas quando demonstrados cabimento, legitimidade e mora normativa.

## Quando usar

Quando a falta de regulamentação inviabiliza direito, liberdade constitucional ou prerrogativa inerente à nacionalidade, soberania ou cidadania. Distinguir omissão normativa de mero descumprimento de norma existente, sem impor subsidiariedade genérica ou prometer suprimento judicial.

## Prompt

Analise cabimento antes de redigir mandado de injunção. Não presuma omissão, mora, direito ao benefício ou procedência. Produza diagnóstico, documentos faltantes e, se sustentada, inicial com pedidos condicionados aos pressupostos legais.

1. Colete direito constitucional específico, titularidade e impedimento concreto; dispositivo constitucional, normas existentes e pesquisa oficial atual sobre regulamentação total/parcial; ente e autoridade com atribuição normativa; cronologia, iniciativas e eventual prazo constitucional/legal; tentativas administrativas e respostas disponíveis; decisões anteriores, trânsito e alcance; regime funcional, datas e alterações constitucionais/legais pertinentes. Não exija ato administrativo formal de negativa em todos os casos, mas demonstre inviabilidade concreta. Não limite o teste às expressões literais 'nos termos da lei' nem trate simples insatisfação com regra vigente como lacuna.

2. Lei13300arts2–3: diferencie falta total/parcial de norma essencial e mera execução administrativa, inconstitucionalidade de norma existente, pedido de criação de benefício ou controvérsia probatória. MI não é ADO nem recurso substitutivo; ADO tem objeto/legitimados próprios. Não invente requisito universal de inexistência de outra via eficaz. Se a regulamentação existente resolve o exercício, examine a via adequada e admita incabimento. A demora isolada não basta: fundamente dever de normatizar, mora e nexo com inviabilidade, considerando justificativas pertinentes.

3. Competência pela autoridade com atribuição normativa, não pela autoridade que negou o benefício. CF102Iq inclui TCU na competência STF, juntamente com autoridades ali enumeradas; não atribua TCU ao STJ. CF105Ih prevê competência STJ para órgão/entidade/autoridade federal direta ou indireta, ressalvadas competências STF e órgãos das Justiças Militar, Eleitoral, Trabalho e Federal. Para omissões estaduais/municipais, coteje Constituição estadual e organização/precedentes aplicáveis; não atribua genericamente a TRF por ser omissão estadual. Lei13300art12 trata de legitimidade coletiva, não de competência. Identifique impetrado e pessoa jurídica vinculada, nos termos do art4.

4. Legitimidade individual: pessoa natural/jurídica que se afirma titular, com demonstração da relação com o direito inviabilizado. Coletiva: examine todos legitimados do art12 (MP, partido com representação no Congresso, organização sindical/entidade de classe/associação, Defensoria), requisitos e finalidades próprias. Na hipótese associativa confira constituição/funcionamento há um ano, pertinência estatutária e grupo substituído, distinguindo os regimes conforme jurisprudência específica. Dispensa de autorização especial não dispensa prova de legitimidade. Não diga que qualquer associação beneficia automaticamente toda categoria.

5. Não transplante precedentes antigos de greve ou aposentadoria especial. Verifique íntegra e evolução do precedente realmente pertinente, reformas constitucionais (inclusive previdenciárias), legislação superveniente, ente, categoria, marcos e decisões com alcance aplicável. Falta de fonte essencial bloqueia conclusão/minuta final nesse ponto; não entregue apenas marcador '[verificar]' como fundamento. Não presuma direito à aposentadoria ou aplicação automática de regra do RGPS por existir MI histórico. Esta revisão do rito não certifica esses regimes materiais.

6. Se cabível, inicial: endereçamento fundamentado; partes e pessoa jurídica; fatos e prova; direito e omissão/mora; legitimidade/competência; exame de normas existentes e argumentos contrários; pedidos proporcionais. Art5: notificação para informações10dias e ciência ao órgão de representação judicial da pessoa jurídica. Art7: MP opina10dias. Art4§§2–3 permite pedido de exibição de documento recusado nas condições legais, sem inventar conteúdo. Compatibilize processo eletrônico e CPC vigente.
Pedidos de mérito conforme art8: prazo razoável para edição e condições do exercício (ou de ação própria) se não suprida a mora. Dispensar prazo apenas no caso do parágrafo único, quando comprovado descumprimento de prazo em MI anterior; mera existência de precedente não basta. Não atribua esses comandos ao art9§§1–2 nem imponha analogia à norma 'mais próxima' sem compatibilidade e fundamentação.
Art9: eficácia em regra entre partes até norma regulamentadora; ultra partes/erga omnes só se inerente ou indispensável ao exercício, não automática por ser MI coletivo. Extensão a casos análogos depende de decisão do relator após trânsito, não autoaplicação irrestrita. Art13 delimita coisa julgada coletiva ao grupo substituído, sem prejuízo9§§1–2; não há litispendência com individual, mas benefício da coisa julgada exige desistência individual em30dias da ciência comprovada. Não pratique desistência sem autorização específica e exame de consequências.

7. Confira superveniência normativa e efeitos: art10 permite revisão por modificações relevantes; art11 regra ex nunc para beneficiados por decisão transitada, salvo norma mais favorável, e prejuízo/extinção sem mérito se norma editada antes da decisão. Se regulamentação alegadamente incompleta, confronte efetiva superação da lacuna e jurisprudência essencial, sem extinguir ou manter por automatismo. Indeferimento por insuficiência probatória admite renovação com outros elementos (9§3). Tutela provisória, recursos, contagem e peculiaridades locais exigem cotejo específico e subsidiariedade compatível do art14; não copie regime do MS sem exame.

8. Validação final: fontes oficiais atuais e dispositivos exatos, titularidade, competência, mora, normas/decisões supervenientes, prova, extensão subjetiva e temporal. Admita ausência de cabimento e pendências sem fabricar fundamento. Não protocole nem transmita dados, desista ou assuma compromisso sem autorização específica. Roteiro não certifica todos precedentes/regimes materiais, caso ou cálculo.

## Dicas

• TCU está em CF102Iq (STF), não no exemplo de competência STJ. Art12 da Lei13300 é legitimidade coletiva.
• Notificação é art5; prazo para norma e condições de exercício são art8. Art9 cuida de eficácia/extensão, não comunicação ao Legislativo.
• MI coletivo não implica erga omnes automático. Leia arts9/12/13 e delimite grupo e finalidade.
• Precedente antigo não dispensa pesquisa da legislação atual nem prova do descumprimento de prazo anterior exigido para art8parágrafo único.
• Lei13300 integral cotejada; CF102Iq/105Ih/125§1 em fonte oficial preservada. Greve, previdência, jurisprudência material/competência local e tutela não integralmente auditadas; pesquisa específica é condição de aplicação. Sem teste de caso/LLM.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
