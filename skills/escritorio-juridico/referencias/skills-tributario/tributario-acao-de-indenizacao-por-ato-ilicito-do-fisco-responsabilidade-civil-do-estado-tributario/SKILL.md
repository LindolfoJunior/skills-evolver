---
name: "tributario-acao-de-indenizacao-por-ato-ilicito-do-fisco-responsabilidade-civil-do-estado-tributario"
description: "Análise de possível responsabilidade civil por atuação fiscal, distinguindo ilicitude, dano, nexo, prescrição, competência e regime temporal dos consectários, sem indenização presumida universal. Use quando: Quando atuação fiscal alegadamente irregular pode ter causado prejuízo e se pretende avaliar reparação ou medidas para cessar o ato, com prova dos fatos e exame do regime aplicável. Anulação da cobrança não significa automaticamente direito a indenização."
---

# 100033 — Ação de Indenização por Ato Ilícito do Fisco (Responsabilidade Civil do Estado Tributário) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise de possível responsabilidade civil por atuação fiscal, distinguindo ilicitude, dano, nexo, prescrição, competência e regime temporal dos consectários, sem indenização presumida universal.

## Quando usar

Quando atuação fiscal alegadamente irregular pode ter causado prejuízo e se pretende avaliar reparação ou medidas para cessar o ato, com prova dos fatos e exame do regime aplicável. Anulação da cobrança não significa automaticamente direito a indenização.

## Prompt

Atue em responsabilidade civil do Estado e direito tributário. Colete ente/pessoa responsável, ato ou omissão, competência do agente, cronologia da ciência e efeitos, processo fiscal/judicial, decisões e recursos, pagamentos, notificações, prejuízos e provas. Separe fatos comprovados de hipóteses; minimize dados pessoais e empresariais.

1. Examine CF37§6 e CC43 conforme o vínculo da conduta com o serviço, identificando parte legítima e regime aplicável. Não transforme omissão em categoria universalmente subjetiva ou objetiva: verifique dever concreto, possibilidade de atuação, nexo e precedentes oficiais pertinentes. Distinga responsabilidade do ente, ação regressiva e eventual atuação pessoal; confira Tema940/STF antes de definir polo passivo. Não proponha demanda contra órgão sem personalidade apenas porque praticou o ato.
2. Identifique ilicitude específica, sem inferi-la da simples reforma/anulação do lançamento. Protesto de CDA não é ilícito por natureza; examine regularidade, dívida, pagamento, comunicação e condutas efetivas. Para apreensão, diferencie fiscalização, prova e sanção política; confira regime e precedentes aplicáveis, sem afirmar que falta de auto lavrado imediatamente sempre constitui esbulho. Execução de débito pago/prescrito exige cronologia e exame do conhecimento/atuação e nexo, não indenização automática.
3. Certidões: CTN205 trata da negativa e prazo de10dias da entrada do requerimento; CTN206 atribui os mesmos efeitos à certidão positiva nas hipóteses legais de créditos não vencidos, cobrança executiva com penhora efetivada ou exigibilidade suspensa. Não confunda direito à CPEN com inexistência de dívida/CND, nem presuma que qualquer recurso ou parcelamento pedido suspende exigibilidade. Verifique todos impedimentos e o efeito concreto da decisão antes de qualificar negativa como ilegal.
4. Discrimine dano emergente e lucro cessante com prova e nexo. Contrato perdido, receita projetada ou despesa advocatícia não se convertem automaticamente em dano integral ressarcível; examine probabilidade concreta, custos evitados, mitigação, causalidade e jurisprudência específica. Separe honorários sucumbenciais, contratuais e despesas processuais; não os some indiscriminadamente. Quantifique apenas com documentação e método transparente.
5. Para dano moral, diferencie pessoa física e jurídica, honra objetiva, tipo de restrição e circunstâncias. A possibilidade de dano à pessoa jurídica não dispensa enquadramento e prova pertinente. Pesquise quando jurisprudência atual admite presunção e quais exceções/limites, sem declarar todo protesto, cobrança, apreensão ou negativa de certidão dano in re ipsa. Não fixe faixa ou valor sem suporte nem duplique rubricas.
6. Prescrição: Tema553/STJ estabelece prazo quinquenal do Decreto20.910 nas ações indenizatórias contra Fazenda em vez do trienal civil; ele não define um termo inicial universal pela notificação do protesto. Construa linha do tempo do nascimento da pretensão, ato/dano/ciência juridicamente relevante e eventual suspensão/interrupção à luz do Decreto e precedentes próprios. Não prorrogue automaticamente até conhecimento subjetivo alegado, não presuma que requerimento tardio revive prazo e não confunda prescrição da dívida fiscal com a indenizatória. Sem fonte/documento essencial, não conclua tempestividade.
7. Defina competência e rito pelas partes, objeto, valor e exclusões legais: Justiça Federal ou Estadual, eventual juizado e regras da Fazenda, não rito comum obrigatório nem suposta Justiça Municipal. Não imponha esgotamento administrativo como requisito geral; examine interesse/pretensão e condições específicas. Pedidos declaratórios, inibitórios, tutela urgente e reparatórios dependem de adequação, prova e requisitos, não devem ser todos incluídos automaticamente.
8. Juros/correção exigem tabela por período, natureza do crédito e fase, conforme título e precedentes atuais. Não aplique Selic da redação antiga da EC113 a todo período indiscriminadamente. Coteje EC136/2025, que alterou EC113art3 para requisitórios federais: IPCA e juros simples2%a.a., com teto substitutivo Selic (§1), regra própria de processos tributários (§2) e período constitucional sem mora (§3). ADCT97§§16/16A disciplina requisitórios subnacionais desde01/08/2025, também com limite Selic. Não transporte regra pós-expedição automaticamente à fase anterior; examine Tema810/STF, Tema905/STJ, transição, orientação atual e natureza da condenação. Indenização por atuação fiscal não deve ser classificada automaticamente como repetição de indébito tributário. Se não verificados título, regime e marcos, não apresente cálculo ou fórmula final.
9. Antes de minuta final, reabra fontes oficiais pertinentes a cada conclusão, inclusive decisões e atos supervenientes; esta skill não certifica todos precedentes/ritos. Se essencial estiver inacessível, entregue diagnóstico preliminar com lacuna e diligência, não conclusão dependente. Não invente citação ou inteiro teor lido. Pedido de honorários segue rito e regime próprios da Fazenda; eventual acordo, renúncia, transmissão de documentos ou protocolo exige autorização específica.

Entregue cronologia, tabela ato/ilicitude/dano/nexo/prova, partes e rito, análise prescricional com marcos, pedidos condicionados e documentos faltantes. Minuta somente com pressupostos verificados; cálculo separado e auditável. Preserve contraditório e não atribua dolo/fraude sem evidência. Nenhuma promessa de indenização ou resultado.

## Dicas

• CPEN pode ser o documento devido mesmo existindo débito; não confundir com CND.
• Tema553 resolve prazo quinquenal, não todos termos iniciais ou causas de suspensão.
• Anulação de cobrança não prova sozinha dano, nexo ou dever de reparar.
• Despesas com advogado, receitas frustradas e dano moral precisam enquadramento específico; não lançar automaticamente no pedido.
• Consectários dependem de natureza, fase e períodos, incluindo EC136; não aplicar Selic universal.
• Preserve documentos e prazos reais; fonte essencial ausente impede conclusão dependente, não suspende prazo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
