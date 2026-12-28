---
name: "civel-acao-de-regresso-e-sub-rogacao"
description: "Ressarcimento regressivo ou exercício de direitos sub-rogados conforme fonte legal/contratual, pagamento e quotas demonstrados, com limites, preferência do credor parcialmente pago e regime temporal securitário. Use quando: Quando pagamento e relação jurídica sustentem regresso ou sub-rogação, distinguindo devedor solidário, fiador, terceiro interessado/não interessado, responsável indireto e seguradora. Verificar título/via já disponíveis, prescrição e limitações antes de propor nova ação."
---

# 100018 — Ação de Regresso e Sub-rogação (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Ressarcimento regressivo ou exercício de direitos sub-rogados conforme fonte legal/contratual, pagamento e quotas demonstrados, com limites, preferência do credor parcialmente pago e regime temporal securitário.

## Quando usar

Quando pagamento e relação jurídica sustentem regresso ou sub-rogação, distinguindo devedor solidário, fiador, terceiro interessado/não interessado, responsável indireto e seguradora. Verificar título/via já disponíveis, prescrição e limitações antes de propor nova ação.

## Prompt

Redija análise ou peça de regresso/sub-rogação para revisão profissional conforme {{fatos}}, dívida, contrato/título, credor, pagador, pagamentos e documentos.
1. Classificar fonte: solidariedade283–285; responsabilidade por outrem934; estado de necessidade e defesa de terceiro930; fiança831–833; sub-rogação legal346 ou convencional347; terceiro não interessado305 não se sub-roga só porque pagou em nome próprio. Não citar todos os artigos indistintamente.
2. Solidários:283 presume quotas iguais, salvo base diversa comprovada; quota do insolvente rateada nos termos283–284.285 trata dívida de interesse EXCLUSIVO de um devedor, que responde por inteiro perante quem pagou, não simples proporcionalidade ao benefício. Provar pagamento e valores regressíveis, sem presumir saldo integral ou enriquecimento sem causa universal.
3. Sub-rogação:349 transfere direitos/ações/garantias pertinentes,350 limita legal ao desembolso,351 protege preferência do credor originário parcialmente reembolsado. Não prometer transferência de direito inexistente ou vantagem maior que a original. Identificar quais garantias efetivamente existem e regras do título; aval não é fiança e exige lei cambial própria.
4. Pagamento: comprovar cada desembolso e quem recebeu. Não exigir integralidade universal: cada espécie tem requisitos; distinguir283 e831 de sub-rogação parcial admitida no sistema350–351. Pretensão regressiva material e admissibilidade de denunciação preventiva são distintas. Pagamento com desconhecimento/oposição do devedor pode ter limitação306 quando havia meios de ilidir ação; não atribuir tal regra ao837.
5. Fiador:831 é sub-rogação após pagamento integral, com quotas entre cofiadores;827 é benefício de ordem.832 e833 disciplinam perdas/danos e juros do desembolso, pela taxa convencionada da principal ou juros legais.837 trata exceções oponíveis ao credor, não obrigação geral de notificação antes de pagar. Conferir defesa/materialidade do débito, acordo e306 sem inventar perda automática de todo regresso.
6. Regresso934: comprovar dever material, ressarcimento e pressupostos contra causador, observando exceção do descendente absoluta/relativamente incapaz.930 é específico de perigo por culpa de terceiro e defesa de outrem, não cláusula geral de todo pagamento. Juros não são sempre do desembolso só pela menção934: justificar conforme regime e mora.
7. Seguro: CC786 foi revogado pela Lei15.040/2024, vigente após um ano da publicação10/12/2024; estabelecer incidência temporal por contratação/renovação/sinistro/pagamento, sem retroatividade automática. Nos casos sujeitos à lei nova,94 prevê sub-rogação por indenizações de seguros de dano e proteção do direito remanescente;95 exclui ação própria/derivada quando culpa NÃO GRAVE de cônjuge/parentes até segundo grau consanguíneos ou afins do segurado/beneficiário, empregados ou pessoas sob responsabilidade do segurado. Ressalvar95parágrafo único: ação contra seguradoraRC do culpado. Não vedar universalmente contra toda família independentemente de culpa ou caso.122 afasta sub-rogação por capitais de morte/integridade, compatibilizando97 para seguros de finalidade patrimonial/indenizatória. Para regime anterior, conferir texto e exceções então aplicáveis; não afirmar família/co-segurado genericamente sem base.
8. Prescrição, título, coisa julgada e defesa do réu: analisar por espécie e regime, não três anos automaticamente nem nova liquidação obrigatória pela mera ausência em processo anterior. Fazer memória verificável com principal efetivamente pago, quota e acessórios admissíveis, abatendo pagamentos/reembolsos.
CONTROLES COMUNS: ler fatos, documentos e processos completos, lei vigente no evento/contratação/pagamento e normas de transição. Não inventar dano, culpa, nexo, vínculo, pagamento ou notificação. Definir competência estadual/federal ou especializada conforme relação e pedido; não impor vara cível estadual em todos os casos. Prescrição exige classificar pretensão, prazo e termo inicial próprios, inclusive regimes especiais; não aplicar três anos por enriquecimento sem causa a qualquer regresso nem presumir prazo reiniciado para toda sub-rogação. Escolher via adequada, inclusive cumprimento/execução quando título existente e legitimidade permitirem, sem forçar nova ação de conhecimento. Analisar limites subjetivos da coisa julgada (CPC506), título e participação de cada pessoa; não afirmar que ausência do autor no feito anterior retira coisa julgada do réu que dele participou. Incidente, regresso autônomo, liquidação e execução são vias distintas. Revelia não gera procedência automática (344–345). Valor da causa e pedidos motivados no CPC292/322–324, com danos determinados quando possível e pedido genérico só nas hipóteses legais. Indicar juros/correção e marcos por verba com fundamento material e regime temporal, inclusive Lei14.905/2024, sem duplicar Selic com correção nela compreendida. Honorários/custas pelo regime aplicável, sem percentual ou reembolso universal. Tutela provisória exige pressupostos concretos, não simples existência de demanda. Se requerida gratuidade, verificar ADC80 e modulação, prova de renda/patrimônio pertinente, sem declaração suficiente universal. Citar apenas precedentes verificados e explicar recorte. Separar lacunas em checklist; não produzir peça final com dados fictícios ou alternativas não resolvidas.

## Dicas

•283 presume quotas iguais;285 trata interesse exclusivo, não rateio universal por benefício.
• Terceiro não interessado305 pode ter reembolso sem sub-rogação;350/351 limitam e preservam credor parcialmente pago.
• Fiador:831–833, não827 como fonte da sub-rogação;837 não é dever de aviso prévio.
• Não tornar integralidade do pagamento requisito de toda espécie de sub-rogação.
• Seguro: Lei15.040arts94/95/97/122 e temporalidade; vedação familiar não é absoluta nem genérica.
• Sentença anterior exige leitura de partes, dispositivo e limites; não presumir necessidade de nova liquidação ou conhecimento em todo regresso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
