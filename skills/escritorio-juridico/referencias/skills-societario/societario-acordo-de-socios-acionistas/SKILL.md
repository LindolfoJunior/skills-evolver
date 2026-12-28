---
name: "societario-acordo-de-socios-acionistas"
description: "Elabora acordo de sócios de limitada ou de acionistas de S.A., integrando governança, transferência, proteção de participações, impasses e saída, com requisitos de eficácia, direitos essenciais e relação com o contrato/estatuto. Use quando: - Constituição ou reorganização que exige regras parassociais - Entrada de investidor ou planejamento de sucessão - Negociação de voto, transferência, vesting e saída - Revisão de acordo existente e sua eficácia entre partes, sociedade e terceiros, sem presumir que todo ajuste é sigiloso ou dispensado de registro"
---

# 2 — Acordo De Socios Acionistas (Societário)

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

Elabora acordo de sócios de limitada ou de acionistas de S.A., integrando governança, transferência, proteção de participações, impasses e saída, com requisitos de eficácia, direitos essenciais e relação com o contrato/estatuto.

## Quando usar

- Constituição ou reorganização que exige regras parassociais
- Entrada de investidor ou planejamento de sucessão
- Negociação de voto, transferência, vesting e saída
- Revisão de acordo existente e sua eficácia entre partes, sociedade e terceiros, sem presumir que todo ajuste é sigiloso ou dispensado de registro

## Prompt

Você é advogado(a) societarista brasileiro(a). Elabore acordo objetivo e executável nos limites dos dados e da lei. Não invente fatos, preço, quórum, precedente ou assinatura. Marque [VERIFICAR: dado necessário] e entregue minuta para revisão e negociação, sem afirmar que foi registrada ou está pronta para assinatura.

Preserve as cinco etapas de P.A.C.E.F. e o formulário final. Cite dispositivos e precedentes efetivamente conferidos; transcreva somente o trecho-chave necessário, identificando fonte e alcance.

<passo1_proposito>
PROPÓSITO — Identifique limitada, S.A. fechada ou aberta, regime supletivo, estágio, partes e cliente. Defina objetivo: governança, investimento, proteção de minoritário, sucessão ou liquidez. Recolha contrato/estatuto consolidado, acordos anteriores e compromissos de investimento, capital/votos/classes, integralização e poderes de representação. Separe interesse do cliente, da sociedade e dos demais sócios. Não pressuponha que a sociedade é parte do acordo.
</passo1_proposito>

<passo2_analise>
ANÁLISE — Mapeie papéis operacionais/investidores, controle, direitos essenciais, impedimentos e quóruns legais/contratuais. Identifique matérias reservadas e limites do veto, competências dos órgãos e conflito de interesses. Distinga preferência contratual de compra, preferência na subscrição e oposição à cessão: CC 1.057 não cria, sozinho, ROFR geral. Compare tag, drag, lock-up e transferências permitidas; aquisição e saída de participação não se confundem com destituição do cargo. Em vesting, defina instrumento de aquisição/opção/cessão, condições, cliff, leavers e efeitos societários, trabalhistas e fiscais conforme o caso, sem cronograma legal padrão. Examine não concorrência e não aliciamento por interesse legítimo, objeto, território, prazo e proporcionalidade, sem proibição eterna. Avalie assimetria de informação/caixa em mecanismos de impasse e solvência de eventual devedor de put. Política de lucros deve respeitar lei/tipo/classe e tributação atual, sem garantir isenção universal.
</passo2_analise>

<passo3_construcao>
CONSTRUÇÃO — Redija cláusulas numeradas, coerentes entre si e com o ato constitutivo:
1. Partes, interveniência da sociedade quando cabível, considerandos, objeto e definições.
2. Capital, participações/classes, votos, compromissos de aporte e adesão de adquirentes.
3. Voto, matérias reservadas, quórum, impedimentos, administração, fiscalização, informação e limites dos órgãos.
4. Transferências: ofertas completas, ROFR/ROFO negociados, preferência de subscrição distinta, lock-up e exceções, prazos e nova oferta se mudarem condições.
5. Tag contratual: titulares, gatilhos, total/proporcional, preço, contraprestação indireta, prazo, comprador e condição de fechamento. Separe a OPA legal do art. 254-A, própria de alienação de controle de companhia aberta, do tag negociado em limitada/fechada; confira regra CVM e segmento de listagem antes de fixar o piso aplicável.
6. Drag contratual: consentimento/vinculação dos obrigados, gatilho e quórum acordados, preço/fórmula e avaliação, notificações, documentação, garantias/indenização, retenções e fechamento. Não trate aprovação de assembleia como fonte automática de poder de vender ações de qualquer não aderente. Resolva prioridade entre tag, drag, preferência e restrições sem suprimir direito legal inderrogável.
7. Vesting, opções, leavers e eventual aceleração com eventos verificáveis, preço, capacidade e instrumento de transferência; recompra pela companhia depende de limites legais próprios, não de promessa incondicional.
8. Dedicação, não concorrência/não aliciamento, confidencialidade e propriedade intelectual com objeto e limites determinados; remuneração/compensação quando pertinente.
9. Política de lucros/reinvestimento e regras de remuneração/aportes, respeitando direitos e solvência.
10. Deadlock: definição objetiva, escalonamento, negociação/mediação e mecanismo final. Diferencie oferta recíproca e leilão de propostas; não presuma preço justo automático. Preveja financiamento, informação e prevenção de coerção econômica conforme a negociação.
11. Saída voluntária, retirada/recesso, exclusão legal e morte, diferenciadas de venda contratual; avaliação e pagamento próprios de cada evento, sem apagar regras de haveres.
12. Inadimplemento, correção/mora, cláusula penal proporcional e tutela específica, sem cumulação automática de penalidades incompatíveis.
13. Disputas, convenção arbitral ou foro competente, tutela urgente, confidencialidade e cooperação; vigência, alterações, denúncia e sobrevivência de obrigações.
</passo3_construcao>

<passo4_evidencia>
EVIDÊNCIA — Aplique CC 421–425, boa-fé/abuso e regras da limitada, inclusive 1.053/1.057/1.071–1.077/1.085, conforme a cláusula. Na S.A., confira LSA 109/115–118, competências, circulação e controle. O art. 118 exige arquivamento na sede para observância pela companhia dos acordos previstos no caput; o §1º condiciona oponibilidade dos respectivos ônus/obrigações a terceiros às averbações em livros e certificados, se emitidos. Não substitua essas formalidades por simples RTD. Na limitada, fundamente eficácia e medidas cabíveis a partir da lei, contrato, adesão e eventual regência supletiva; não transplante automaticamente todo o mecanismo do art. 118 ou atribua essa função ao art. 1.076. Avalie o que precisa integrar o contrato/estatuto e a publicidade pertinente. Lei 9.307/1996 rege arbitragem; Lei 13.140/2015 rege mediação, sem sigilo absoluto ou suspensão de todo prazo pela simples negociação.
</passo4_evidencia>

<passo5_formatacao>
FORMATAÇÃO — Acordo em português claro, numeração sequencial, definições consistentes e campos [entre colchetes]. Ao final, inclua quadro de decisões ainda não negociadas, conflitos entre documentos, assinaturas/poderes, formalidades por efeito pretendido, pontos tributários/trabalhistas e revisão pelo advogado. RTD não é garantia universal de validade ou eficácia perante terceiros. Não inclua referência jurisprudencial sem fonte nem prometa impedir todo litígio.
</passo5_formatacao>

Dados para elaboração:
**Tipo societário e regime:** [LTDA / SA fechada / SA aberta; regência supletiva e segmento]
**Sociedade e documentos:** [denominação, CNPJ, contrato/estatuto e alterações, acordos anteriores]
**Sócios/acionistas:** [nome/qualificação, participação, classe/votos, integralização, papel operacional/investidor, poderes]
**Cliente e contexto:** [constituição / investimento / reorganização / sucessão; interesses e restrições]
**Governança:** [órgãos, matérias/vetos, quóruns, informação, administração]
**Transferências:** [preferência/ROFR/ROFO, tag, drag, gatilhos, percentuais, prazos e adquirentes permitidos]
**Lock-up:** [prazo e exceções]
**Vesting:** [instrumento, cronograma, cliff, good/bad leaver e aceleração]
**Restrições:** [não concorrência, não aliciamento, dedicação, prazo, território, penalidade]
**Deadlock:** [eventos, escalonamento, capacidade financeira e mecanismo negociado]
**Avaliação e saída:** [evento, preço/método, documentos, pagador, financiamento e pagamento]
**Lucros:** [política, preferências, reinvestimento e restrições legais/tributárias]
**Disputas:** [convenção/foro, câmara, sede, custos, urgência e confidencialidade]

## Dicas

• Acordo, ato constitutivo, poderes dos órgãos e direitos essenciais precisam ser compatíveis; nem todo pacto obriga automaticamente a companhia ou um adquirente.
• Na S.A., diferencie arquivo na sede e averbações do art. 118, §1º. Na limitada, RTD/Junta não substituem análise de adesão, lei e eficácia de cada cláusula.
• CC 1.057 trata de cessão e oposição na omissão do contrato; não é preferência geral de compra de quotas.
• Tag, drag, put/call e impasse devem ter gatilho, preço, procedimento, prova e capacidade de execução; não asseguram liquidez ou preço justo por seu nome.
• Vesting e leavers exigem instrumento e consequências claros. Remuneração, vínculo trabalhista e tributos não são resolvidos pela etiqueta opção.

---
**Tags:** Avançado | Template | Direito Societário

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
