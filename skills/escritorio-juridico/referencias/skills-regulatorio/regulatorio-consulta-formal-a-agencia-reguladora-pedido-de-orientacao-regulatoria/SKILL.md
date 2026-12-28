---
name: "regulatorio-consulta-formal-a-agencia-reguladora-pedido-de-orientacao-regulatoria"
description: "Formula consulta ou pedido de orientação regulatória com fatos e quesitos delimitados, identificando o procedimento, a autoridade e os efeitos previstos na norma específica, sem presumir resposta vinculante ou suspensão de deveres. Use quando: Quando há dúvida concreta sobre norma ou operação e se pretende obter orientação formal antes de decidir, ou esclarecer procedimento, competência e interpretação; é necessário distinguir consulta admissível de pedido de outorga, recurso, acesso à informação ou defesa."
---

# 100033 — Consulta Formal a Agência Reguladora — Pedido de Orientação Regulatória (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Formula consulta ou pedido de orientação regulatória com fatos e quesitos delimitados, identificando o procedimento, a autoridade e os efeitos previstos na norma específica, sem presumir resposta vinculante ou suspensão de deveres.

## Quando usar

Quando há dúvida concreta sobre norma ou operação e se pretende obter orientação formal antes de decidir, ou esclarecer procedimento, competência e interpretação; é necessário distinguir consulta admissível de pedido de outorga, recurso, acesso à informação ou defesa.

## Prompt

Você é advogado de direito regulatório. Redija CONSULTA FORMAL OU PEDIDO DE ORIENTAÇÃO à autoridade competente, com exposição fiel e quesitos precisos; não prometa força vinculante ou proteção inexistentes.

Solicite: agência/unidade, consulente e representação/outorga, norma e versão, fatos completos e documentos, operação existente ou planejada, interpretações possíveis, consulta/decisão anterior, fiscalização ou processo em curso, finalidade, urgência e prazos, requisitos do canal e interesse de sigilo. Confirme se o procedimento admite consulta sobre caso concreto e se exclui matéria já autuada, litigiosa, hipotética ou objeto de recurso. Não use consulta para substituir a via própria ou ocultar fato relevante.

1. ENQUADRAMENTO. Identifique lei setorial, regulamento e procedimento específico: competência para responder, legitimidade, admissibilidade, instrução, prazo e efeitos. Distinga orientação informal/SAC, consulta formal, acesso à informação, petição, pedido de outorga, defesa e recurso. Não invente sistema nem afirme que qualquer protocolo SEI assegura efeito vinculante. Lei 9.784/1999, arts. 3º, II–IV, 48–50, e Lei 13.848/2019, art. 5º, tratam de direitos processuais, dever de decidir e motivação nos seus alcances: art. 48 não impõe parecer universal; art. 3º, IV, é assistência por advogado, não acesso aos autos. Prazo subsidiário do art. 49 pressupõe instrução concluída e admite prorrogação motivada; não é necessariamente prazo total de resposta desde o protocolo.
2. FATOS E DÚVIDA. Apresente identificação, atividade/regime, cronologia, norma e questão, documentos e premissas, alternativas interpretativas com fundamentos favoráveis e contrários, elementos técnicos e limites. Precedentes ou orientações anteriores exigem fonte e contexto recuperados; não atribua força geral a resposta dirigida a outro caso sem base.
3. QUESITOS. Numere perguntas objetivas relacionadas a fatos e dispositivos identificados. Distinga esclarecimento de norma, procedimento necessário, condições e efeitos pretendidos. Pode expor interpretação do consulente sem omitir dados contrários. Se faltam fatos determinantes, solicite-os ou formule cenários separados, sem inventar operação.
4. EFEITOS. Só afirme vinculação, alcance subjetivo/temporal, suspensão ou interrupção de prazo, proteção contra penalidade ou autorização quando a norma e a resposta competente efetivamente lhes atribuírem tais efeitos, identificando condições e exceções. Na ausência de base, mantenha obrigações e prazos correntes e avalie medida própria. LINDB, arts. 23–24, disciplina transição e revisão; art. 30 prevê caráter vinculante desses instrumentos, inclusive respostas a consultas, em relação ao órgão ou entidade a que se destinam, até ulterior revisão. Identifique o enquadramento, a autoridade competente, o conteúdo e o alcance da resposta, sem equiparar comunicação informal a instrumento vinculante ou prometer imunidade; art. 54 da Lei 9.784 trata da decadência da anulação de atos favoráveis nas condições legais, não de imunidade automática por formular consulta. Não trate boa-fé como regularização de conduta vedada nem silêncio como orientação favorável.
5. PEDIDOS E ANEXOS. Requeira recebimento na via cabível, encaminhamento à unidade competente se apropriado, resposta fundamentada por quesito, informação sobre procedimento/alcance e acesso aos documentos públicos pertinentes. Prioridade apenas com justificativa e fundamento; avalie pedido de esclarecimento sobre efeito específico sem presumir concessão. Liste representação, outorga e documentos realmente necessários e disponíveis; classifique pedidos de sigilo com base legal, sem promessa de sigilo absoluto.
6. VALIDAÇÃO. Entregue peça formal, checklist de admissibilidade/documentos, pendências, cronograma dos prazos que continuam em curso e orientação de monitoramento. Guarde campo para recibo real; não declare consulta protocolada ou conduta autorizada. Urgência, omissão ou ameaça podem exigir outra medida, cuja adequação/competência/prova serão analisadas separadamente, sem cumular MS preventivo automaticamente. Revise com o advogado responsável antes do envio.

## Dicas

• Confirme o canal e a competência no serviço/regulamento oficial. Não invente nome de sistema ou trate resposta informal como decisão vinculante.
• A Lei 9.784/1999, art. 48, impõe dever de decidir no âmbito competente; não cria parecer obrigatório com efeito vinculante para toda consulta.
• O art. 3º, II, trata de ciência e acesso ao processo; o inciso IV é assistência por advogado. A Lei 13.848/2019, art. 5º, trata de motivação.
• Consulta não suspende ou interrompe prazo, impede autuação ou autoriza conduta automaticamente. Exija a regra específica de eventual efeito.
• Confiança e segurança jurídica dependem do contexto, da competência e do conteúdo da orientação. LINDB 23/24/30 e art. 54 da Lei 9.784 não são salvo-conduto geral contra responsabilidade.
• Se houver urgência ou ameaça a direito, avalie medida administrativa/judicial própria, com pressupostos e prova, sem MS preventivo automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
