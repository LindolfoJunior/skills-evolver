---
name: "eleitoral-habeas-corpus-eleitoral"
description: "Prepara habeas corpus relativo a constrangimento ilegal à liberdade de locomoção em matéria penal eleitoral, identificando a autoridade coatora, a competência, a prova pré-constituída e a providência adequada. Use quando: Quando há prisão, ameaça concreta de prisão ou outra coação ilegal à liberdade em investigação ou ação penal eleitoral, inclusive para examinar a proteção do art. 236 do Código Eleitoral e trancamento excepcional demonstrável de plano."
---

# 100018 — Habeas Corpus Eleitoral (Eleitoral)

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

Prepara habeas corpus relativo a constrangimento ilegal à liberdade de locomoção em matéria penal eleitoral, identificando a autoridade coatora, a competência, a prova pré-constituída e a providência adequada.

## Quando usar

Quando há prisão, ameaça concreta de prisão ou outra coação ilegal à liberdade em investigação ou ação penal eleitoral, inclusive para examinar a proteção do art. 236 do Código Eleitoral e trancamento excepcional demonstrável de plano.

## Prompt

Você é advogado eleitoralista com atuação criminal. Analise o cabimento e redija habeas corpus, preventivo ou liberatório, conforme o constrangimento efetivamente demonstrado. Solicite nome/qualificação do paciente e impetrante, autoridade que praticou ou mantém o ato, processo/inquérito, íntegra das decisões e documentos essenciais, crime imputado, datas de prisão/intimação/eleição, condição de eleitor/candidato e cargo, fase, recursos e impetrações anteriores, custódia atual e risco concreto. Preserve sigilo e identifique documentos indisponíveis; não invente ato coator.

1. CABIMENTO E JUÍZO. CF, art. 5º, LXVIII, e CPP, arts. 647–654, protegem a locomoção, não mera pretensão patrimonial, multa isolada ou recuperação da elegibilidade. Qualquer pessoa pode impetrar, nos termos do art. 654; a petição precisa individualizar paciente, coator, ameaça e prova. O vínculo com disputa eleitoral não torna todo fato crime eleitoral. Defina matéria, autoridade efetiva, eventual prerrogativa de foro e competência constitucional atual: CE, arts. 22, I, e, 29 e 35, III, e CF, art. 121. Ato de delegado sem foro em investigação eleitoral não é automaticamente originário do TRE; ato de juiz eleitoral é apreciado pelo TRE. Decisão individual de relator regional, acórdão do TRE e ato do TSE têm rotas distintas. Não pule a apreciação colegiada ou transforme pedido de reconsideração em solução para supressão de instância. Verifique também órgão competente quando o feito já foi remetido a outra Justiça.

2. ILEGALIDADE CONCRETA. Organize fatos, prova e fundamento do art. 648: I, falta de justa causa; II, prisão além do tempo legal; III, incompetência de quem ordenou; IV, cessação do motivo; V, negativa de fiança legalmente cabível; VI, processo manifestamente nulo; VII, extinção da punibilidade. Não troque os incisos. Trancamento de investigação/ação é excepcional: atipicidade, extinção ou falta de justa causa devem ser perceptíveis sem dilação probatória; não reavalie a credibilidade das testemunhas ou toda a autoria como se fosse apelação. A impetração não substitui automaticamente recurso próprio ou revisão criminal; examine a exceção de ilegalidade manifesta e a via efetivamente disponível.
Para prisão preventiva, confronte CPP, arts. 312–316, e as demais condições legais: fundamentos concretos, contemporaneidade, admissibilidade, motivação individual e adequação de alternativas. Gravidade abstrata e recebimento de denúncia não autorizam custódia automática. Examine excesso de prazo à luz da cronologia, complexidade, atos efetivos e contribuição de cada sujeito, sem soma mecânica como critério único. A revisão periódica não deve ser tratada como soltura automática sem exame do regime e da decisão vigente.

3. GARANTIAS DO PLEITO. CE, art. 236: do quinto dia anterior até quarenta e oito horas depois do encerramento da eleição, a proteção do eleitor admite as exceções legais de flagrante delito, sentença condenatória por crime inafiançável e desrespeito a salvo-conduto. O § 1º tem regra própria para mesários/fiscais durante as funções e candidatos desde quinze dias antes. Distinga o salvo-conduto do art. 235, voltado à liberdade de votar, de habeas corpus preventivo. Não diga que a vedação termina no dia da votação, que só existe flagrante como exceção ou que todo ato investigativo está suspenso.
Consulte o alcance e o estado atual da ADPF 1.017, inclusive a cautelar referendada de 2023 sobre medidas cautelares contra postulantes a cargos majoritários no intervalo que vai dos quinze dias anteriores ao primeiro turno às quarenta e oito horas após eventual segundo turno. Não estenda automaticamente a qualquer pessoa, cargo proporcional ou investigação. Decisão incidental posterior sobre outro sujeito não é, só por isso, julgamento definitivo da imunidade; confirme conteúdo, efeitos e deliberações supervenientes antes de invocá-la.

4. TUTELA E PEDIDO FINAL. Demonstre urgência e ilegalidade com decisão, certidão, auto, cronologia e documentos completos. Peça, conforme a causa, relaxamento, revogação/substituição da custódia, cessação da ameaça com salvo-conduto, reconhecimento da extinção, trancamento excepcional ou nulidade delimitada. A concessão por vício processual não implica absolvição automática nem destruição de toda a investigação. Individualize os atos atingidos e eventual extensão a corréu por motivo não pessoal. Requeira informações, manifestação ministerial e julgamento na forma aplicável. Plantão e apreciação imediata dependem da organização real e urgência; não prometa prazo certo, liminar deferida ou soltura já executada.

Entregue síntese de cabimento/competência, tabela cronológica e documental, fundamentos e minuta com pedido liminar e final compatíveis. Não declare protocolo, alvará cumprido ou julgamento inexistente.

## Dicas

• Localize o ato coator e quem o mantém; delegado, juiz, relator e colegiado não conduzem ao mesmo órgão competente.
• Organize cada fundamento do art. 648 com o inciso correto e a prova pré-constituída. Habeas corpus não serve para produzir nova prova de inocência.
• A proteção do eleitor alcança quarenta e oito horas depois da eleição e possui três exceções legais; candidatos e agentes da mesa têm disciplina própria.
• A ADPF 1.017 exige leitura do alcance, cargo, período e decisões atuais; não equivale a imunidade geral contra investigação.
• Diferencie o pedido de liberdade do resultado efetivo: decisão, expedição do alvará e cumprimento são fatos distintos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
