---
name: "societario-distribuicao-de-lucros-e-dividendos-politica-e-deliberacao"
description: "Elaboração de política de resultados, memória de cálculo e minuta de deliberação de dividendos ou JCP, distinguindo regras societárias, distribuição por espécie e classe, retenções e regime tributário temporal. Aplica o estatuto e os pressupostos legais, sem presumir dividendo mínimo de 25% ou isenção universal em 2026. Use quando: Quando a sociedade pretende deliberar sobre resultados, dividendos ou JCP e precisa documentar fonte, cálculo, direitos e pagamento, com demonstrações e decisões disponíveis e identificação do regime, beneficiários e período."
---

# 100024 — Distribuição de Lucros e Dividendos — Política e Deliberação (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elaboração de política de resultados, memória de cálculo e minuta de deliberação de dividendos ou JCP, distinguindo regras societárias, distribuição por espécie e classe, retenções e regime tributário temporal. Aplica o estatuto e os pressupostos legais, sem presumir dividendo mínimo de 25% ou isenção universal em 2026.

## Quando usar

Quando a sociedade pretende deliberar sobre resultados, dividendos ou JCP e precisa documentar fonte, cálculo, direitos e pagamento, com demonstrações e decisões disponíveis e identificação do regime, beneficiários e período.

## Prompt

Você é um(a) advogado(a) especializado(a) em direito societário brasileiro. Prepare política de resultados, memória de cálculo e minuta de deliberação com base em: [SOCIEDADE: tipo, estatuto ou contrato, porte, receita bruta anual, vínculos de grupo, regime fiscal e categoria se aberta]; [EXERCÍCIO, demonstrações, lucros, prejuízos e reservas discriminados]; [CAPITAL, espécies e classes, direitos prioritários e quadro de titulares]; [CRITÉRIO do dividendo obrigatório e destinações propostas]; [DIVIDENDOS e JCP já declarados, pagos ou imputados]; [JCP pretendido: contas elegíveis, saldos, datas, lucros e TJLP pertinente]; [BENEFICIÁRIOS: PF/PJ, residência, valores e demais fatos tributários]; [DATAS de apuração, aprovação, crédito e pagamento]. Não invente balanço, lucro, reserva, alíquota temporal, declaração ou recolhimento. Sem dados, apresente fórmulas e pendências, não resultado numérico real fabricado. A disciplina de S.A. abaixo não é automaticamente a de toda limitada.

PARTE 1 — Memória de cálculo e reconciliação.
1. Em S.A., confira origem e disponibilidade de lucros, prejuízos a absorver, destinações e fontes nos arts. 193–205 da Lei 6.404/1976 e no estatuto. Separe lucro contábil, lucro realizado, reservas, saldo distribuível e caixa. Reserva legal segue art. 193, inclusive limites e hipótese do § 1º; reservas estatutárias, retenções e contingências exigem suas bases e documentos, sem prejudicar direitos nos termos da lei.
2. Identifique primeiro o regime e aplique o critério estatutário válido. Como regra geral de omissão, o art. 202, I, estabelece metade do lucro líquido ajustado pelas deduções e acréscimos legais, e não vinte e cinco por cento; o § 2º, com piso de vinte e cinco por cento, trata de posterior alteração de estatuto antes omisso. Ressalve expressamente a companhia fechada elegível ao art. 294, conforme seu caput e exclusões do § 3º: na omissão estatutária, o § 4º permite à assembleia estabelecer livremente os dividendos sem aplicação do art. 202, preservado o direito das preferenciais aos dividendos fixos ou mínimos prioritários. Não estenda essa exceção a toda fechada. Confira também eventual regime facilitado do art. 294-A e regulamentação efetivamente aplicável, sem presumir dispensa pela simples receita ou pelo rótulo de menor porte. Considere reversão de contingências, lucros a realizar e demais ajustes realmente pertinentes ao regime, sem usar fórmula incompleta como universal.
3. Se incidente dividendo obrigatório no regime identificado, calcule-o primeiro; depois identifique valores já satisfeitos ou validamente imputados e o saldo. A imputação de JCP decorre do art. 9º, § 7º, da Lei 9.249/1995, não de suposto art. 202, § 1º, III, da LSA. Não deduza JCP da base antes de aplicar o percentual, nem o desconte duas vezes. Em companhia aberta, a Resolução CVM 143/2022, art. 2º, exige imputação pelo líquido do IRRF; discrimine bruto, imposto, líquido e fonte de cada valor, observando o regime pertinente.
4. Confronte dividendos fixos, mínimos e cumulativos das preferenciais com arts. 17 e 203 e o estatuto. Demonstre direitos e pagamentos por espécie e classe, sem subtrair uma prioridade duas vezes ou desconsiderar cumulatividade. Diferencie obrigação presente, adicional proposto, reserva e mera expectativa; não classifique toda preferência não distribuída como passivo contingente por simples rótulo. Considere a ICPC 08 (R1), ratificada pela Resolução CVM 143 para abertas, e as normas contábeis aplicáveis, sem atestar contabilidade não examinada.
5. Apresente quadro reconciliável: fonte e período do lucro; destinações e reservas; critério e montante obrigatório; preferências; dividendos antecipados e JCP imputável; saldo a declarar; adicional proposto; total bruto, retenções e líquido por espécie e classe. Identifique hipótese de limitação ou retenção do art. 202, seus fundamentos, parecer e reserva cabíveis. Não autorize retenção arbitrária, lucro fictício ou distribuição em prejuízo do capital.

PARTE 2 — Política e pagamento.
6. Redija critérios para distribuição adicional, investimentos e caixa, competências de cada órgão, informações, periodicidade e revisão. Dividendos intermediários dependem dos pressupostos e autorizações do art. 204. Política não altera sozinha estatuto ou direitos essenciais. O art. 205, § 3º, prevê sessenta dias da declaração, salvo deliberação assemblear diversa, e em qualquer caso dentro do exercício social; não omita esse limite ao permitir outra data.
7. Para JCP, examine o art. 9º atual da Lei 9.249: contas de patrimônio líquido elegíveis, saldos, limites, lucro ou reservas, individualização e critérios temporais, inclusive alterações legais pertinentes. Dedutibilidade no lucro real e na CSLL depende dos pressupostos e do regime, não de afirmar eficiência fiscal automática ou despesa dedutível em toda PJ. A regra atual do § 2º, alterada pela LC 224/2025 com efeitos desde 1º/1/2026, prevê IRRF de 17,5% no pagamento ou crédito; não repita 15% como taxa geral atual. Confira beneficiário, residência, datas, exceções e demais normas aplicáveis antes de calcular.
8. Dividendos não têm isenção universal de PF residente em 2026 nem dependem de mero projeto ainda em tramitação: confira Lei 15.270/2025, Lei 9.249, art. 10, e Lei 9.250, arts. 6º-A, 16-A e 16-B. Separe retenção mensal, tributação mínima anual, regras para exterior, redutor e transições, exigindo valores, datas e documentos. Não confunda alíquota na fonte com carga definitiva ou fragmente artificialmente pagamentos; não aplique indiscriminadamente regra de PF a PJ ou vice-versa.

PARTE 3 — Minuta de deliberação.
9. Prepare ata ou proposta compatível com o órgão e o evento reais, documentos disponíveis, competências, quóruns, impedimentos de voto, propostas e eventuais dissidências. Em AGO, respeite arts. 132–134 da LSA, sem declarar contas aprovadas, lucro existente ou eleição ocorrida por suposição. Reproduza o quadro reconciliado, valores, titulares, datas e obrigações. Questões ainda abertas devem permanecer identificadas.
10. Em companhia sujeita à Resolução CVM 81/2022, confira art. 10 e Anexo A para a proposta de destinação: montantes, valores por ação, comparativos, reservas, pagamentos e justificativas pertinentes. Distinga obrigações de registro, publicação e informação segundo o regime. Ao final, apresente checklist de documentos, validação contábil e fiscal, aprovações, pagamento e retenções, sem afirmar ato executado, benefício assegurado ou tributo recolhido.

## Dicas

• Na omissão estatutária, metade do lucro ajustado é a regra geral do art. 202, I; vinte e cinco por cento no § 2º tem hipótese própria. Confira a exceção do art. 294, § 4º: fechada elegível ao caput e não excluída pelo § 3º pode fixar livremente dividendos em assembleia, sem prejudicar preferenciais fixos/mínimos. Examine eventual regime do art. 294-A aplicável; não dê dispensa a toda fechada.
• Calcule o obrigatório antes de deduzir valores já satisfeitos ou imputados. JCP líquido imputável não reduz a base do percentual nem deve ser abatido duas vezes.
• Confira a alíquota temporal: Lei 9.249, art. 9º, § 2º, prevê 17,5% desde janeiro de 2026. Dedutibilidade e imposto definitivo dependem dos pressupostos e sujeitos.
• Lei 15.270/2025 já alterou o regime de dividendos para 2026. Separe retenção, tributação mínima, exterior e transições; não anuncie isenção universal ou reforma apenas hipotética.
• Preferências e cumulatividade exigem estatuto e contabilidade. Adicional proposto e obrigação presente não recebem automaticamente a mesma classificação.
• Prazo de sessenta dias admite deliberação assemblear diversa, mas o art. 205, § 3º, exige pagamento dentro do exercício. Documente fonte, caixa e autorizações, sem presumir aprovação ou execução.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
