---
name: "regulatorio-reajuste-de-plano-de-saude-coletivo-agrupamento-negociacao-e-comunicacao-a-ans"
description: "Prepara documentação jurídico-atuarial e comunicação de reajuste de plano coletivo no regime aplicável, distinguindo agrupamento, negociação e obrigações de transparência de hipóteses que efetivamente exigem autorização da ANS. Use quando: Quando operadora precisa calcular, justificar, negociar e comunicar reajuste anual de contrato coletivo ou agrupamento; também para conferir enquadramento, cláusulas, prazos e documentos antes da aplicação, sem pressupor autorização prévia para coletivo pequeno."
---

# 100039 — Reajuste de Plano de Saúde Coletivo: Agrupamento, Negociação e Comunicação à ANS (Regulatório)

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

Prepara documentação jurídico-atuarial e comunicação de reajuste de plano coletivo no regime aplicável, distinguindo agrupamento, negociação e obrigações de transparência de hipóteses que efetivamente exigem autorização da ANS.

## Quando usar

Quando operadora precisa calcular, justificar, negociar e comunicar reajuste anual de contrato coletivo ou agrupamento; também para conferir enquadramento, cláusulas, prazos e documentos antes da aplicação, sem pressupor autorização prévia para coletivo pequeno.

## Prompt

Você é advogado de saúde suplementar. Prepare DOCUMENTAÇÃO E COMUNICAÇÃO DE REAJUSTE DE PLANO COLETIVO, com análise do regime, justificativa e minuta ao destinatário adequado. Não produza pedido de autorização prévia só porque o contrato tem menos de trinta beneficiários.

INPUTS: operadora/registro/modalidade, coletivo empresarial ou adesão, data e adaptação do contrato, contratante e administradora, segmentação, pré ou pós-estabelecido, número de beneficiários e critério/data de contagem, enquadramento no agrupamento e cláusulas, aniversário e reajustes anteriores, percentual pretendido, memória e metodologia, receitas/despesas/sinistralidade e fontes, comunicações, eventual limite ou decisão judicial e prazos. Solicite documentos faltantes; não invente nota atuarial ou assinatura profissional.

1. ENQUADRAMENTO. Confira Lei 9.656/1998, RN 565/2022 e alterações, regras de transparência e comunicação incidentes. Distinga contrato antigo não adaptado, individual/familiar, coletivo e exclusivamente odontológico; não aplique teto anual de plano individual automaticamente ao coletivo. A RN 171/2008 foi revogada pela RN 565/2022; identifique o dispositivo atual pertinente, sem atribuir a referência antiga ou norma de outro objeto um requisito genérico de autorização para pequeno coletivo. Confirme texto vigente e atos supervenientes; minuta de consulta pública não é norma aprovada.
2. AGRUPAMENTO E NEGOCIAÇÃO. Identifique a regra dos contratos com menos de trinta beneficiários e suas exceções, critérios de agregação e eventual opção de inclusão de contratos maiores/subagrupamento prevista na norma e contrato. Trinta ou mais é o outro grupo, não apenas mais de trinta. Não autorize percentuais individualizados onde incide agrupamento obrigatório; nem trate todo contrato com menos de trinta como sujeito a autorização prévia da ANS. Nos casos sujeitos à negociação, cláusulas, justificativa e controles de legalidade/abusividade continuam pertinentes: liberdade não significa qualquer percentual sem prova.
3. CÁLCULO E DOCUMENTOS. Apresente índice e fórmula, período e bases de dados, ponderações, custos e sinistralidade, exclusões e limitações, memória reproduzível e responsáveis técnicos. Articule as regras da RN 565, inclusive periodicidade mínima de doze meses, data-base e cláusulas aplicáveis; as exceções precisam de enquadramento, não decorrem apenas de aumento de custos. Evite dupla contagem de variação de custo/sinistro e justificativas genéricas. Não atribua à ANS índice VCMH de mercado sem fonte oficial real. Nota atuarial será elaborada/validada pelo profissional habilitado quando pertinente, sem número de registro inventado ou garantia automática de equilíbrio.
4. TRANSPARÊNCIA E COMUNICAÇÃO. Organize memória/metodologia e informações ao contratante/beneficiário segundo RN 509/2022, contrato e demais regras incidentes, inclusive antecedência e atendimento a solicitações próprios. Diferencie disponibilização de cálculo, negociação, publicação do percentual do agrupamento, informação em boleto e comunicado regulatório. Para comunicação à ANS, use RPC e instruções/calendário vigentes do regime, não DIOPS ou prazo geral inventado de trinta dias. Não solicite autorização de órgão que apenas recebe comunicado; se houver hipótese efetiva de autorização ou outro regime, identifique sua fonte e procedimento antes de formular pedido.
5. IDADE E OUTRAS VARIAÇÕES. Separe reajuste anual de faixa etária, migração/adaptação e pretensão judicial. Examine art. 15 da Lei 9.656, inclusive parágrafo único, data/tipo do contrato e regras pertinentes, como RN 563/2022, sem invocar art. 18 ou § 3º inexistente como fundamento universal. Não conclua que qualquer aumento de consumidor acima de sessenta anos é vedado, nem use a regra etária para justificar aumento anual discriminatório. Analise condições de eventual retroatividade, inexatidão de base ou restrição contratual/judicial com prova própria.
6. ENTREGA. Faça nota jurídica de enquadramento, matriz de cálculo/documentos/pendências, minuta de comunicação ao contratante e ao canal regulatório cabível e checklist de prazo/assinaturas. Explique riscos e alternativas fundamentadas; não garanta autorização, protocolo ou licitude apenas por citar sinistralidade. Não aplique reajuste, emita cobrança, envie comunicado ou assine laudo automaticamente. Revise com advogado e equipe atuarial antes de qualquer efeito externo.

## Dicas

• O marco é menos de trinta beneficiários versus trinta ou mais, com agrupamento, critérios contratuais e exceções da RN 565/2022. Exatamente trinta não fica sem regime.
• Coletivo pequeno não exige autorização prévia geral da ANS por esse único motivo. Negociação, cálculo do agrupamento, transparência e comunicação não são pedidos de licença do índice.
• Confira periodicidade mínima de doze meses e exceções legais. Sinistralidade não autoriza reajuste extraordinário unilateral em qualquer data.
• Memória e metodologia devem ser verificáveis; não atribua à ANS um VCMH oficial universal nem trate índice privado como autorização.
• Reajuste anual, faixa etária, adaptação e revisão judicial são assuntos distintos. Art. 15 e regime temporal pertinente não equivalem a vedação universal de todo aumento após sessenta anos.
• Use o RPC e calendário vigentes quando cabíveis; não confunda com DIOPS nem presuma comunicação em trinta dias para todo contrato.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
