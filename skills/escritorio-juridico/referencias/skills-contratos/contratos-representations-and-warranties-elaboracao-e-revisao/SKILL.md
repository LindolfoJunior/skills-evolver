---
name: "contratos-representations-and-warranties-elaboracao-e-revisao"
description: "Elabora declarações e garantias, anexos de divulgação e indenização em aquisição ou investimento, com sujeitos, conhecimento, materialidade, limites e procedimento, separando garantia contratual e prazos legais. Use quando: Quando aquisição, aporte ou parceria exige distribuir riscos de informação e passivos, negociar exceções e responsabilidade por declarações, ou revisar reclamação e mecanismos de garantia após o fechamento."
---

# 100018 — Representations and Warranties — Elaboração e Revisão (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora declarações e garantias, anexos de divulgação e indenização em aquisição ou investimento, com sujeitos, conhecimento, materialidade, limites e procedimento, separando garantia contratual e prazos legais.

## Quando usar

Quando aquisição, aporte ou parceria exige distribuir riscos de informação e passivos, negociar exceções e responsabilidade por declarações, ou revisar reclamação e mecanismos de garantia após o fechamento.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

CONTEXTO E BASE. Obtenha operação (M&A, aporte, JV), partes/poderes e declarante/beneficiário, setor, preço, objeto (quotas/ações/ativos), signing/closing, interesse protegido, riscos e documentos da due diligence, anexos e limitações de acesso. CC, arts. 113/389/402/403/421 a 425/475, e regras próprias conforme direito/objeto; declarações e garantias não têm um regime universal importado do common law. Vícios redibitórios (441 a 446), evicção (447 a 457), erro/dolo e obrigação autônoma de indenizar são institutos distintos. Não chamar arts. 443/444 de evicção, nem aplicar automaticamente prazo de vício de uma coisa a toda aquisição de participações.

DECLARAÇÕES E DIVULGAÇÃO. Organize declarações de vendedor/alvo conforme sujeito e capacidade: constituição/poderes, titularidade e ônus das participações/ativos, informações financeiras e critérios, passivos, relações de trabalho/tributos/previdência, contratos relevantes, PI/dados, ambiente/licenças, litígios e conformidade anticorrupção/regulatória pertinente. Comprador/investidor: capacidade, poderes, recursos e condições, sem inventar inexistência de impedimento ou fundos. Sociedade-alvo não é automaticamente declarante/indenizadora por dívida do vendedor; examinar poderes, interesse social e estrutura.
Defina a data de cada declaração, conhecimento efetivo/qualificado e pessoas abrangidas, diligência razoável e materialidade; não converter falta de informação em certeza negativa. Anexos de divulgação devem ligar cada exceção à declaração, data e documento verificável, evitando remissão vaga ao data room inteiro. Declaração absoluta versus qualificada é escolha de alocação, não proibição universal de declaração sem exceção. Tratar conhecimento do comprador, divulgação, atualização e efeitos de passivo já identificado expressamente, sem assumir regra universal de sandbagging. Entre assinatura e fechamento, definir repetição/atualização e efeito de fatos novos; não apagar responsabilidade por simples inclusão tardia de exceção sem o acordo pertinente.

PRAZOS. Separar: data de veracidade, período contratual de cobertura/sobrevivência, notificação de reclamação, exigibilidade da indenização e prescrição/decadência legal de cada pretensão. CC, art. 192, impede alterar prescrição por acordo. Não impor dezoito/vinte e quatro meses como lei, nem estender/reduzir prazo legal por survival; discutir validade, natureza e efeito do mecanismo no regime concreto e com jurisprudência atual quando controvertido. Prever tratamento de reclamação notificada em tempo e ainda pendente, sem prometer interrupção da prescrição por toda carta privada.
Tributos: CTN, arts. 150/173, decadência, e 174, prescrição de cobrança a partir da constituição definitiva, com suspensões/interrupções e regras atuais, inclusive LC 236/2026 quando incidentes. Não cinco anos contados regressivamente do closing, nem prazo tributário automaticamente igual ao da indenização entre particulares. Trabalho: CF, art. 7, XXIX, e CLT, art. 11, quinquênio e limite de dois anos após extinção nos termos próprios; pretensão contratual regressiva tem enquadramento distinto. Dolo/fraude não tornam toda demanda imprescritível: anulação, nulidade e indenização possuem regras e marcos diversos (CC, arts. 169/171/178/179/205/206), que não se confundem. Não exoneração prévia de fraude como blindagem válida.

INDENIZAÇÃO E GARANTIAS. Defina violação coberta, dano e nexo, legitimados, pagamento/reembolso e apuração; distinguir obrigação por passivo específico, preço/ajuste e R&W. Lucros cessantes não são toda projeção não atingida; excluir duplicidade com ajuste de preço, seguro ou ressarcimento de terceiro com regras claras. Negociar de minimis por item, basket/franquia dedutível ou acionamento integral após limiar, cap, exceções e responsabilidade de cada declarante; não percentuais de mercado inventados ou solidariedade de todos por rótulo. Validade de limites depende de boa-fé, normas imperativas, adesão e circunstâncias; não restringir por contrato direitos do Fisco, trabalhadores ou outros terceiros.
Procedimento: aviso com fatos/prova e estimativa se possível, destinatários/meio/recebimento, resposta, acesso e cooperação, defesa de reclamação de terceiro, escolha de advogado/conflito, despesas e anuência a acordo sem prejudicar defesa, pagamento e controvérsia. Mora/notificação não equivalem a reconhecimento definitivo da dívida. Escrow, retenção, fiança ou seguro R&W são opções a conferir no instrumento concreto, custos, autorização, exclusões/franquias, cobertura temporal, limites e risco de insolvência; seguro não substitui automaticamente retenção nem cobre todos os riscos conhecidos/fraude. Não afirmar contratação ou cobertura pela simples menção na minuta.

SAÍDA. (1) CAPÍTULO REDIGIDO com sujeitos/categorias e referências exatas aos anexos. (2) TABELA por declaração: data, qualificação, exceção, prazo contratual, prazo legal a verificar e marco, teto/exceção e garantia. (3) PONTOS CRÍTICOS reais da operação e pendências de prova, fiscais/trabalhistas/contábeis/regulatórias, sem estatística de litígios sem fonte. Não confirmar auditoria integral, ausência de passivo, segurabilidade ou prescrição consumada sem fatos.
Contexto do contrato: [DESCREVA O TIPO DE OPERAÇÃO (M&A, APORTE, JOINT VENTURE), AS PARTES, O SETOR, O VALOR DA OPERAÇÃO E OS PRINCIPAIS RISCOS IDENTIFICADOS NA DUE DILIGENCE]

## Dicas

• Survival, prazo para avisar reclamação e prescrição legal são diferentes; acordo não altera a prescrição do art. 192 do CC.
• Fisco não conta todo prazo a partir do closing; decadência, cobrança e indenização regressiva precisam de marcos próprios.
• Dolo ou fraude não tornam toda pretensão imprescritível; não confunda anulação, nulidade e indenização.
• Divulgue exceções identificáveis e escolha materialidade, basket e cap pelo risco real, sem percentuais de mercado sem fonte.
• Repetição no fechamento, atualização de anexos e seguro precisam de efeitos pactuados; divulgação tardia não exonera automaticamente o declarante.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
