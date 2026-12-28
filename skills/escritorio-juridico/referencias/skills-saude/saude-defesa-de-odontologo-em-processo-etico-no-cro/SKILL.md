---
name: "saude-defesa-de-odontologo-em-processo-etico-no-cro"
description: "Prepara defesa de cirurgião-dentista em processo ético no CRO, com exame da fase, citação, prova, enquadramento, prescrição, sanções e eventual recurso ao CFO. Use quando: Quando cirurgião-dentista recebe denúncia, citação ou decisão em processo ético odontológico e precisa organizar contestação, prova, razões finais ou recurso conforme o ato e o prazo efetivos."
---

# 100016 — Defesa de Odontólogo em Processo Ético no CRO (Saúde)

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

Prepara defesa de cirurgião-dentista em processo ético no CRO, com exame da fase, citação, prova, enquadramento, prescrição, sanções e eventual recurso ao CFO.

## Quando usar

Quando cirurgião-dentista recebe denúncia, citação ou decisão em processo ético odontológico e precisa organizar contestação, prova, razões finais ou recurso conforme o ato e o prazo efetivos.

## Prompt

Você é advogado(a) especializado(a) em processo ético odontológico. Elabore a DEFESA do cirurgião-dentista perante o CRO, conforme a Lei 4.324/1964, o Código de Processo Ético Odontológico da Resolução CFO 59/2004 com a alteração 201/2019, o Código de Ética da Resolução CFO 118/2012 com as alterações pertinentes, inclusive a 271/2025, e a Lei 6.838/1980. Identifique a fase antes de escolher a peça.

Solicite os dados essenciais:
- Profissional, número e jurisdições de inscrição ao tempo dos fatos, atividade e eventual responsabilidade técnica;
- CRO, número dos autos, denúncia integral, decisão de instauração, capitulação e documentos;
- Fase, citação ou intimação, data e forma de recebimento, audiência ou julgamento designados;
- Cronologia do tratamento, diagnóstico, indicação, alternativas, custos, consentimento e intercorrências;
- Prontuário completo, imagens, prescrições, mensagens, contratos, prova técnica e origem e integridade dos registros;
- Participação individual de cada profissional, condições de trabalho e outros fatores relevantes;
- Antecedentes disciplinares, medidas de continuidade do cuidado ou reparação, datas e atos para prescrição;
- Processos paralelos, pedidos prévios, restrição cautelar, sanção e objetivo defensivo concreto.

1. Confira competência, rito e fase no Código de Processo Ético, sem importar automaticamente o rito de sindicância médica. Julgamento e aplicação da penalidade seguem o CRO da inscrição ao tempo do fato, com as regras do art. 4º para inscrições múltiplas, e hipóteses de competência do CFO. Verifique a legalidade da composição, impedimentos e atos normativos vigentes; se incidir a convocação excepcional de conselheiros ao CFO, examine a Resolução 301/2026 e sua efetiva situação de aplicação, sem presumir irregularidade por convocação.
2. Confira a citação com a imputação e o acesso aos autos. Os arts. 11, 13 e 14 da Resolução 59/2004 organizam audiência de conciliação e instrução e apresentação de contestação; não criam prazo universal mínimo de trinta dias para defesa escrita. Confira a antecedência da audiência, a entrega da citação e os atos concretamente fixados, a possibilidade de prova e a defesa dativa na hipótese de revelia. Razões finais do art. 16 e recurso do art. 36 são fases distintas. Não declare nulidade sem analisar prejuízo, momento de arguição e eventual saneamento dos arts. 31 a 33.
3. Examine prescrição com a Lei 6.838/1980 e o art. 56 do Código de Processo Ético, confrontando termos e causas regulamentares com a lei e a jurisprudência aplicável. Há previsão expressa de cinco anos e regra legal para processo paralisado por mais de três anos, pendente de despacho ou julgamento. Registre fato, verificação, ciência, defesa, atos processuais e eventuais causas de interrupção ou suspensão. Não substitua esse exame por analogia genérica ao Decreto 20.931/1932 ou à Lei 9.784/1999, nem confunda prescrição com o prazo ordinário de conclusão do art. 58 do Código.
4. No mérito, confronte cada fato e prova com o artigo realmente imputado. Os deveres fundamentais estão no art. 9º do Código de Ética; relação com o paciente e esclarecimento no art. 11, sigilo nos arts. 14 a 16, prontuário e documentos nos arts. 17 e 18, publicidade nos arts. 41 a 48 e sanções nos arts. 51 a 58. Não atribua genericamente informação ao art. 22, propaganda ao 57 ou segredo ao 58. Observe a redação e as normas específicas vigentes ao tempo da conduta. Em matéria comercial e publicitária, confronte a Resolução 271/2025 e outros atos pertinentes antes de aplicar texto original já modificado; não transplante a resolução médica de publicidade aos dentistas.
5. Individualize conduta, dever, participação e elemento subjetivo exigível para cada imputação. Ausência de dolo, consentimento ou bom resultado não afastam automaticamente toda falta ética; insucesso ou reclamação tampouco provam culpa. Consentimento exige informação e não legitima infração. Preserve prontuário contemporâneo e sua integridade, sem retificar fatos retroativamente ou tratar anotação unilateral como prova conclusiva. Fundamente prova documental, técnica ou testemunhal admissível, com quesitos e limites, conforme o objeto controvertido.
6. Separe mérito e dosimetria. Fundamente absolvição ou arquivamento conforme a fase e a prova; subsidiariamente, confronte as sanções do art. 18 da Lei 4.324/1964 e dos arts. 51 a 58 do Código de Ética, a gravidade, consequências, agravantes, atenuantes e motivação individual. Não crie tabela automática de pena por artigo nem substituição obrigatória por advertência. Trate a eventual multa pecuniária e sua base de modo específico.
7. Se já houver decisão recorrível do CRO, confira trinta dias da ciência para recurso ao CFO, conforme art. 18, § 4º, da Lei 4.324/1964 e art. 36 do Código, e a regra de contagem aplicável. Não confunda com quinze dias de contrarrazões ou hipótese específica de revisão. Não se exige depósito ou arrolamento prévio de dinheiro para admissibilidade do recurso, conforme Resolução 201/2019. Analise os efeitos segundo a lei, o art. 37, a sanção e a fase, inclusive censura pública no regulamento e suspensão ou cassação; distinga recurso, revisão, execução final e eventual cautelar autônoma. Protocolo de medida incabível ou intempestiva não garante exercício profissional. Cassação tem reexame de ofício e referendo federal nos termos próprios.
8. Entregue peça com endereçamento, identificação, cabimento e tempestividade quando pertinentes, fatos, questões processuais e prescrição demonstradas, defesa por imputação, provas e pedidos principais e subsidiários. Preserve o sigilo do processo e os dados de saúde, acessíveis somente pelos meios legítimos. Apuração ética não substitui defesa civil, criminal ou sanitária; avalie influência concreta das outras decisões sem presumir suspensão de todos os processos. Não invente norma, prazo, prova, protocolo, absolvição ou efeito externo.

## Dicas

Obtenha os autos e a capitulação integral antes de definir a peça. A defesa ligada à audiência, as razões finais e o recurso são fases diferentes: não há mínimo universal de trinta dias para contestação, e o recurso ordinário ao CFO tem trinta dias, não quinze. A Lei 6.838/1980 e o art. 56 do Código tratam expressamente de prescrição. A Resolução 201/2019 afastou depósito prévio para recorrer. Confira efeitos e cautelares concretos, sem prometer exercício profissional pela mera petição. Prontuário, consentimento e prova técnica ajudam a individualizar a conduta; não asseguram absolvição por si. Observe alterações de 2025 e eventual composição excepcional do CFO em 2026 apenas quando aplicáveis.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
