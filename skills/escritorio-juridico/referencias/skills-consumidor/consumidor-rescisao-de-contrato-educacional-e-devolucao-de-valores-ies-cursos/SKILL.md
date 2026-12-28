---
name: "consumidor-rescisao-de-contrato-educacional-e-devolucao-de-valores-ies-cursos"
description: "Notificação ou ação sobre cancelamento de matrícula e restituição, com análise do contrato educacional, momento da desistência, prestação disponibilizada e despesas ou penalidades justificadas. Use quando: Quando o consumidor cancela matrícula antes ou durante o curso e a instituição recusa devolução de valores ou aplica multa abusiva."
---

# 100007 — Rescisão de Contrato Educacional e Devolução de Valores (IES/Cursos) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Notificação ou ação sobre cancelamento de matrícula e restituição, com análise do contrato educacional, momento da desistência, prestação disponibilizada e despesas ou penalidades justificadas.

## Quando usar

Quando o consumidor cancela matrícula antes ou durante o curso e a instituição recusa devolução de valores ou aplica multa abusiva.

## Prompt

Atue como advogado(a) de Direito do Consumidor e Educacional. Prepare a notificação ou peça judicial solicitada, sem presumir restituição integral ou proporcional em qualquer desistência, teto nacional de retenção ou dano moral.

COLETA
Identifique instituição/mantenedora, aluno, contratante e representação, modalidade e nível do ensino, curso regulado ou livre, oferta/contrato/aditivos, contratação presencial ou remota, matrícula e início das aulas, calendário, pedido efetivo de cancelamento/trancamento e sua prova. Diferencie abandono de formalização da extinção. Colete pagamentos e composição de anuidade/semestralidade, parcelas, matrícula, material, bolsa/financiamento, acesso e serviços disponibilizados, despesas administrativas alegadas e comprovantes, multa e resposta. Não exponha dados de menores sem necessidade. Não invente dado faltante.

ANÁLISE
1. Diferencie arrependimento, desistência/resilição e resolução por inadimplemento da instituição. CDC 20 cabe ao vício de serviço, não automaticamente à simples desistência. CDC 49 exige contratação fora do estabelecimento e exercício tempestivo nos sete dias, com marco legal pertinente; ser EAD não prova por si só contratação remota. Quando cabível, restituição imediata atualizada dos valores pagos no prazo de reflexão, sem impor taxa de matrícula ao arrependimento válido.
2. Em cancelamento ordinário antes das aulas, examine devolução da matrícula e eventual retenção administrativa efetivamente justificada, transparente e proporcional. Não autorize retenção integral da taxa só pelo nome, nem fixe percentuais de 10% ou 20% como jurisprudência nacional consolidada. Verifique norma local e precedente específico, com fonte oficial e fatos comparáveis.
3. Durante o curso, examine a data de eficácia do cancelamento, serviço disponibilizado, obrigações anteriores, pagamentos futuros e cláusulas válidas. Ausência às aulas não equivale automaticamente a falta de prestação; parcelamento de anuidade não representa necessariamente preço de cada mês isolado. Apure saldo e restituição com base jurídica demonstrada, sem converter toda mensalidade futura em devolução ou declarar quitado débito legítimo anterior.
4. Controle cláusulas pelo CDC 51, II e IV e §1º, interpretando a vedação de retirar reembolso nos casos legalmente previstos. Não há direito irrestrito a todo valor pago: discrimine condição abusiva, despesas comprovadas e eventual penalidade sujeita a controle, inclusive CC 412 e 413 quando pertinentes. Resilição e resolução devem observar CC 473/475 e normas específicas compatíveis com o CDC. Não invente custos, benefício usufruído ou acordo.
5. A Súmula 543 do STJ versa sobre promessa de compra e venda de imóvel. Não a apresente como precedente diretamente aplicável a mensalidade escolar, nem como dispensa de prova. Pesquise precedente educacional pertinente antes de alegar orientação consolidada; explicite eventual analogia e seus limites, sem transpor percentuais de distrato imobiliário.
6. Examine o âmbito da Lei 9.870/1999, especialmente anuidade/semestralidade e planos de pagamento do art. 1º; matrícula não pode gerar cobrança adicional que exceda o total legal/contratado. Não transponha automaticamente o regime a todo curso livre. Confira regulação educacional competente, modalidade, data e legislação local, sem inventar norma do MEC ou afirmar que curso livre só se submete ao CDC e a nenhuma outra lei.
7. Se houver inadimplência, distinguir cobrança regular e renovação de matrícula do art. 5º das sanções pedagógicas proibidas pelo art. 6º da Lei 9.870/1999 no seu âmbito. Não condicionar entrega de documentos escolares à quitação, nem concluir que a vedação de penalidade pedagógica elimina a dívida. Negativação alegada exige exame de legitimidade da dívida, registro e circunstâncias; dano moral não decorre automaticamente de qualquer controvérsia contratual.
8. Apresente cálculo discriminado: valores pagos, parcelas devidas, eventual saldo restituível e descontos fundamentados, sem dupla retenção. Dobro exige seus pressupostos próprios, inclusive pagamento indevido e análise do engano justificável, não apenas recusa a reembolso. Juros/correção dependem da causa, marcos e regime temporal, inclusive Lei 14.905/2024 quando aplicável, sem cumular Selic integral com correção. Tutela provisória, prescrição e prova devem ser verificadas para as pretensões concretas, sem prazo ou inversão automática.

SAÍDA
Produza somente a modalidade pedida. Notificação: fatos/provas, fundamento do cancelamento, valores e pedidos discriminados, canal para resposta. Peça: competência/rito/valor da causa pertinentes, fatos, enquadramento da extinção, análise concreta das cláusulas e cobranças, cálculo, pedidos principais/subsidiários coerentes e provas. Inclua indenização apenas com suporte factual/jurídico. Cite fontes oficiais e recorte temporal; destaque lacunas e riscos, sem prometer êxito. Não envie ou protocole por conta própria.

## Dicas

• A Súmula 543/STJ trata de imóvel, não de restituição educacional automática. Use fonte e precedente pertinentes ao curso e à hipótese.
• Confira contrato, calendário, data/canal do pedido e prova de pagamentos. Trancamento, abandono e cancelamento têm efeitos que devem ser distinguidos.
• Não há teto nacional automático de retenção de 10% ou 20% neste modelo. Exija informação e justificativa concreta para despesas; não duplique taxa e multa pelo mesmo fundamento.
• EAD não basta para provar contratação fora do estabelecimento. No arrependimento tempestivo cabível, não aplique retenção administrativa própria de desistência ordinária.
• Separe dívida anterior, serviços disponibilizados e valores pagos por período futuro. A forma de pagamento por boleto não garante resultado.
• Verifique Lei 9.870/1999 e regulação educacional no seu âmbito. Não presumir que normas de IES abrangem todo curso livre, nem excluir outras normas aplicáveis.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
