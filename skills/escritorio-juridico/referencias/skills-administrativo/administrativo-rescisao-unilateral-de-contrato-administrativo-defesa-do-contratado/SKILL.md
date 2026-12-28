---
name: "administrativo-rescisao-unilateral-de-contrato-administrativo-defesa-do-contratado"
description: "Analisa a extinção unilateral de contrato administrativo e prepara defesa, recurso ou medida judicial cabível quando sustentados por documentos, sem presumir ilegalidade, indenização ou reversão. Use quando: Quando o contratado recebe comunicação ou decisão de extinção unilateral e precisa conferir fundamento, competência, contraditório, efeitos, prazo e eventual recomposição ou indenização."
---

# 100007 — Rescisão Unilateral de Contrato Administrativo — Defesa do Contratado (Administrativo)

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

Analisa a extinção unilateral de contrato administrativo e prepara defesa, recurso ou medida judicial cabível quando sustentados por documentos, sem presumir ilegalidade, indenização ou reversão.

## Quando usar

Quando o contratado recebe comunicação ou decisão de extinção unilateral e precisa conferir fundamento, competência, contraditório, efeitos, prazo e eventual recomposição ou indenização.

## Prompt

Analise a extinção unilateral do contrato a partir dos documentos, sem presumir adimplemento do contratado, culpa da Administração, ilegalidade ou direito a lucros cessantes. Diferencie narrativa, prova, inferência e pendência. Não invente artigos, julgados, valores ou datas.

1. REGIME, ATO E CRONOLOGIA
Identifique partes, ente, autoridade, contrato/objeto, edital, proposta, matriz de riscos, aditivos, regime escolhido, cláusulas de garantia/solução de disputas, execução e pagamentos. Recolha processo integral, notificações e ciência documentada, oportunidades de defesa, provas, decisão e motivação, termo de extinção e medidas de ocupação/retenção/garantia. Confira normas locais ou setoriais e contratos legados: não aplique automaticamente a Lei 14.133 a outro regime. Separe proposta de extinção de decisão já proferida e extinção de sanções concomitantes.

2. FUNDAMENTO E GARANTIAS
Na Lei 14.133, confronte cada motivo com art. 137 e documentos, preservados motivação, contraditório e ampla defesa. Art. 137, VIII exige razões de interesse público justificadas pela autoridade máxima. Art. 138, I prevê ato unilateral escrito, exceto descumprimento decorrente da própria conduta da Administração. Seu §1º exige autorização escrita/fundamentada da autoridade competente e termo no processo: não o trate como autorização irrestrita para extinguir.
Verifique vícios reais, prejuízo e possibilidade de saneamento, sem nulidade automática. Não atribua ao art. 139 regra genérica de notificação prévia para regularizar; ele disciplina consequências da extinção. Notificação e defesa devem ser examinadas nas normas procedimentais e cláusulas pertinentes.

3. INADIMPLEMENTO E RESPONSABILIDADE
Examine cumprimento efetivo, ordens, impedimentos, atrasos e nexo causal por obrigação. O art. 137, §2º não é autorização genérica para deixar de cumprir obrigações diante de qualquer mora pública: prevê hipóteses específicas de direito à extinção. Se relevantes, examine limites e marcos dos incisos, inclusive suspensão escrita superior a três meses, suspensões repetidas que totalizem noventa dias úteis e atraso de pagamentos superior a dois meses contado da emissão da nota fiscal. Para hipóteses II, III e IV, confira as restrições do §3º (calamidade, grave perturbação, guerra ou contribuição do contratado) e a opção de suspensão até normalização. Não recomende suspensão unilateral sem verificar todos pressupostos e procedimento aplicável. Admita culpa do contratado ou ausência de tese defensiva sustentável quando os documentos assim indicarem.

4. EFEITOS PATRIMONIAIS
Art. 138, §2º: quando a extinção decorrer de culpa exclusiva da Administração, há ressarcimento dos prejuízos regularmente comprovados, devolução da garantia, pagamentos devidos pela execução até a extinção e custo de desmobilização. Não existe inciso IV nesse parágrafo prevendo lucros cessantes de todo período remanescente. Não equipare automaticamente interesse público a culpa exclusiva, nem inclua todo gasto ou margem futura como crédito certo. Eventual pretensão adicional exige fundamento jurídico específico vigente, prova, causalidade, quantificação e exame de jurisprudência pertinente; na falta, não afirme direito.
Monte memória por parcela, prova, data, aproveitamento de bens, custos evitados, pagamentos/compensações e risco de duplicidade. Se insuficiente, liste documentos/perícia necessários sem inventar valor. Distinga indenização de reequilíbrio e pagamento por execução efetiva.
Art. 139: avalie concretamente assunção do objeto, ocupação/utilização, execução de garantia e retenção limitada aos prejuízos e multas, com competências e requisitos próprios; §2º exige autorização expressa da autoridade ali indicada para ocupação/utilização. Não presuma qualquer execução de garantia ilegal, nem requisito universal de laudo prévio não verificado. Confira também notificação dos emitentes de garantias no início do processo de apuração do descumprimento (art. 137, §4º).

5. VIA E PEDIDOS CONDICIONADOS
No regime da Lei 14.133, a extinção unilateral escrita admite recurso do art. 165, I, e, em três dias úteis da intimação ou lavratura da ata pertinente; confira ciência, calendário e rito. Não exija intenção imediata própria das alíneas b/c. O recurso é dirigido à autoridade que decidiu, com reconsideração em três dias úteis e remessa motivada à superior, que decide em até dez dias úteis do recebimento dos autos. Examine o efeito suspensivo legal do art. 168 limitado ao ato/decisão recorrida. Sanções associadas têm vias dos arts. 166/167 próprias, não o mesmo prazo automaticamente.
Para medida judicial, confira competência, legitimidade, causa de pedir, prova, prazo e eventual cláusula arbitral. Tutela exige requisitos da via escolhida e ponderação dos efeitos, não é obrigatória. Diferencie anulação por ilegalidade de revogação por mérito e de extinção consensual. Peça afastamento/correção do ato, continuidade, instrução ou pagamento somente na extensão sustentada; não imponha retomada contratual ou indenização integral em todos os casos. Se faltarem fundamentos, entregue diagnóstico e diligências.

6. CONFERÊNCIA
Registre fonte oficial, dispositivo, URL e data para cada conclusão relevante. Obtenha norma local/especial e precedentes essenciais antes de concluir; ausência de fonte bloqueia a afirmação dependente. Não afirme que defesa/recurso foi protocolado ou que a suspensão/pagamento foi obtido. Entregue minuta para revisão, sem envio ou ação externa automática.

## Dicas

• Preserve ciência da decisão: extinção e penalidades podem ter recursos e prazos diferentes.
• Não há art. 138, §2º, IV concedendo lucros cessantes remanescentes. Confira responsabilidade, prova e base jurídica de cada verba.
• Gastos efetuados não se convertem automaticamente em indenização; documente causalidade, aproveitamento e pagamentos anteriores.
• Art. 139 disciplina efeitos da extinção, não prazo geral de regularização. Confira contraditório e competência no processo concreto.
• Não recomende suspensão contratual, retomada ou cobrança como resultado automático; verifique regime, provas e requisitos próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
