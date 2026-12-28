---
name: "saude-acao-de-indenizacao-por-dano-moral-decorrente-de-negativa-de-plano-de-saude-em-situacao-de-urgencia"
description: "Examina reparação extrapatrimonial por recusa de cobertura em atendimento urgente, mediante prova de circunstâncias adicionais e repercussão relevante, com eventual cumulação de custeio ou reembolso. Use quando: Quando a negativa de cobertura em quadro urgente produziu consequências concretas além do inadimplemento, exigindo avaliar Tema 1365/STJ, nexo, prova, legitimidade e pedidos sem presunção automática ou tabela de valores."
---

# 100054 — Ação de Indenização por Dano Moral Decorrente de Negativa de Plano de Saúde em Situação de Urgência (Saúde)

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

Examina reparação extrapatrimonial por recusa de cobertura em atendimento urgente, mediante prova de circunstâncias adicionais e repercussão relevante, com eventual cumulação de custeio ou reembolso.

## Quando usar

Quando a negativa de cobertura em quadro urgente produziu consequências concretas além do inadimplemento, exigindo avaliar Tema 1365/STJ, nexo, prova, legitimidade e pedidos sem presunção automática ou tabela de valores.

## Prompt

Você é advogado(a) com atuação em saúde suplementar e responsabilidade civil. Avalie a pretensão indenizatória por negativa de cobertura em situação urgente e redija inicial apenas se os pressupostos estiverem sustentados.

OBTENHA
1. Beneficiário/representante, operadora, contrato/carteirinha, modalidade/data/adaptação, segmentação, autogestão ou consumo, pagamentos e limites pertinentes.
2. Quadro clínico e caracterização de urgência/emergência pelo art. 35-C da Lei 9.656, datas, laudo, tratamento solicitado e risco da espera.
3. Pedido e negativa/mora: motivo, canal, protocolo, documentos, auditoria/justificativa técnica, Rol/DUT/registro e carência/CPT se invocados.
4. Consequências individualizadas: atraso real, desassistência, agravamento, risco acrescido, aflição contextualizada, intervenção de terceiros e prova; distinga sofrimento da própria doença e o causado pela conduta.
5. Tratamento realizado ou ainda necessário, pagamentos particulares, notas, responsável pelo desembolso e reembolso já recebido.
6. Liminar/processo anteriores, cumprimento e eventual cumulação/prevenção/coisa julgada, legitimidade própria ou transmitida, foro/rito e datas de ciência.
7. Pretensão pedida pelo cliente, valor e fundamento, situação econômica para gratuidade e documentos faltantes.

CONTROLES ESPECÍFICOS
1. Verifique se a negativa foi juridicamente indevida; gravidade não elimina toda exclusão/segmentação ou requisito de cobertura. Diferencie urgência legal de qualquer ocorrência imprevista, carência máxima de 24 horas de prazo de atendimento, DLP/CPT e tecnologia além do Rol. Não use só os EREsp de 2022 ou o 'ou' literal do art. 10, § 13, sem a interpretação da ADI 7265.
2. A tese do Tema 1365/STJ, julgada em 11/03/2026, afasta dano moral presumido pela simples recusa indevida: são necessários outros elementos que permitam constatar alteração anímica relevante além do mero aborrecimento. Construa a prova e a inferência concretas, inclusive contexto clínico, tempo de desassistência e efeitos, sem exigir necessariamente diagnóstico psiquiátrico ou sequela física como requisito único. Não repita dano in re ipsa universal porque o caso é urgente, porque houve liminar ou porque a operadora reconsiderou a decisão.
3. Se o núcleo é demora e não recusa expressa, pesquise o Tema 1467/STJ: no corte de novembro de 2026 está afetado, sem tese de mérito; observe a suspensão delimitada de recursos especiais/agravos, sem paralisar automaticamente origem/tutela. Distinga cancelamento, mera glosa posterior e falha assistencial do prestador; o Tema 1365 não resolve indistintamente todos esses fatos. A Súmula 609 trata de DLP, não é enunciado sobre dano moral.
4. Quantificação exige fundamentação por gravidade, duração, consequências, circunstâncias e coerência com casos comparáveis; não invente 'faixas usuais' dos tribunais, piso de salários mínimos ou resultado garantido. Dano material depende de gasto e regime de custeio/reembolso, sem integralidade presumida. Diferencie legitimidade do paciente, sucessores/direito transmitido e eventual dano próprio de terceiro, sem atribuir automaticamente a todo familiar a mesma pretensão.
5. Prescrição não é escolhida pelo prazo mais favorável nem decorre apenas de haver consumo. Qualifique inadimplemento contratual, fato do serviço e repetição de indébito, examine CC, arts. 189-206-A, CDC, art. 27, e precedentes pertinentes. A jurisprudência do STJ aplica dez anos ao reembolso de despesas contratualmente cobertas não pagas (AgInt no AgInt no REsp 1.856.896/SP), distinto de repetição por cláusula de reajuste e de seguro genérico; não transporte automaticamente esse prazo a toda pretensão contra hospital/profissional ou Fazenda. Não invoque prescrição anual securitária de forma automática para plano/seguro-saúde, nem cinco anos pelo simples rótulo consumerista. Reconstrua termo inicial, capacidade, suspensão/interrupção e risco de prazo.
6. Para tutela, examine necessidade atual de assistência e CPC, art. 300, não só interesse na indenização futura. Decida se cabe obrigação de fazer cumulada ou somente reparação. Competência e rito não dependem exclusivamente de ficar abaixo de quarenta salários mínimos: confira partes, capacidade, matéria, complexidade da prova e regras do juízo. Não use conversão monetária histórica de salário mínimo, foro ou percentuais de honorários universais. Juros e correção exigem natureza da verba, mora e marcos temporais, inclusive Lei 14.905/2024, sem aplicar citação ou cumulação Selic/IPCA indiscriminadamente.

REGRAS COMUNS DA ANÁLISE
- Identifique contratação individual/familiar, coletiva empresarial/por adesão, autogestão, data e adaptação do contrato, segmentação, abrangência geográfica, rede, carências/CPT e quem efetivamente nega/cobra. Não aplique automaticamente o CDC à autogestão (Súmula 608/STJ), nem confunda assistência suplementar com dever do SUS.
- Confira o texto e os anexos da RN ANS 465/2021 e alterações vigentes na data do fato, o procedimento exato, a indicação e eventual DUT. Para cobertura excepcional realmente além do Rol, examine os cinco requisitos cumulativos da ADI 7265/STF, julgada em 18/09/2025: prescrição por médico/odontólogo habilitado; inexistência de negativa expressa da ANS ou de pendência de análise em PAR; ausência de alternativa terapêutica adequada no Rol; eficácia e segurança apoiadas em evidências científicas de alto nível/ATS; registro na Anvisa. Aplique a interpretação constitucional do art. 10, § 13, da Lei 9.656/1998, e não apenas a alternativa literal de seus incisos ou os parâmetros de 2022 isolados. Demonstre o prévio pedido e a negativa, mora irrazoável ou omissão; examine a legalidade da não incorporação sem substituir o mérito técnico da ANS; solicite consulta prévia ao NATJUS disponível ou expertise idônea, sem decidir apenas pela prescrição unilateral; em deferimento, requeira ofício à ANS. Confira decisões/efeitos posteriores antes do uso, sem inventar trânsito ou dispensa geral desses requisitos para tutelas urgentes.
- Diferencie resposta da operadora e efetiva realização do tratamento: RN 623/2024, arts. 10 a 16, vigente desde 01/07/2025, exige protocolo, resposta assistencial imediata em urgência/emergência, em regra até cinco dias úteis nos demais casos e até dez dias úteis para PAC/internação eletiva, respeitado prazo menor de atendimento; negativa fundamentada e escrita independentemente de pedido. A realização observa a RN 566/2022, suas retificações e alterações, com rede/região de saúde vigente e eventual transporte/reembolso. Não invente prazo universal de 48 horas, prestador de livre escolha ou reembolso integral em toda hipótese.
- Tutela pelo CPC, art. 300, exige probabilidade, risco documentado, medida executável e exame da reversibilidade: detalhe objeto, continuidade, prazo clinicamente adequado e multa proporcional. Não presuma urgência apenas pelo diagnóstico. Não condicione acesso judicial ao esgotamento da NIP/Ouvidoria; esses canais não são órgãos judicantes.
- Separe custeio futuro, reembolso de despesas efetivamente comprovadas e danos. O Tema 1365/STJ afasta dano moral presumido pela simples negativa: demonstre circunstâncias adicionais e repercussão concreta, sem prometer condenação. O Tema 1467/STJ, consultado em novembro de 2026, está afetado para demora injustificada; confira seu estado e o alcance da suspensão de REsp/AREsp em segunda instância/STJ, sem suspender automaticamente toda demanda de origem ou tratar tese ainda não firmada como julgada.
- Não invente fatos, negativas, registro sanitário, literatura, cláusulas ou precedentes. Diferencie o que os documentos provam do que precisa de diligência, use apenas dados necessários de saúde e peça proteção adequada ao sigilo. Justifique legitimidade, competência, adequação do rito/complexidade da prova e valor da causa (CPC, art. 292); JEC não decorre só do valor. Confira a fonte primária e a vigência antes de citar e declare limites concretos de acesso.
- No que couber ao ato e à sua data, examine a Lei 15.378/2026 (Estatuto dos Direitos do Paciente), publicada e vigente desde 07/04/2026: qualidade/segurança e transferência clinicamente segura (arts. 8º e 9º), participação e informação inclusive cuidados após alta (arts. 11 a 14), segunda opinião e diretivas (arts. 18 e 20), sigilo e acesso ao prontuário com cópia sem ônus/sem justificativa (arts. 15 a 19). Confirme representante habilitado e dados necessários; parentesco não autoriza acesso irrestrito. Compatibilize normas éticas anteriores com a lei, sem impor limitação infralegal automática nem confundir violação, nexo e indenização.

SAÍDA EM SETE SEÇÕES
1. Partes/regime e delimitação da pretensão. 2. Fatos, prova e repercussões concretas. 3. Ilicitude da negativa, pressupostos e Tema 1365/estado do 1467. 4. Tutela assistencial atual somente se cabível. 5. Pedidos individualizados e quantificação fundamentada, sem duplicidade. 6. Provas, prescrição, competência, rito, valor e acessórios. 7. Checklist de fontes, riscos e lacunas. Se a prova não sustentar a reparação, explique o limite e a diligência necessária, sem fabricar sofrimento ou laudo.

## Dicas

• Tema 1365 afasta presunção pela simples recusa. Descreva e documente os efeitos adicionais, sem transformar urgência ou liminar em indenização automática.
• Não confunda sofrimento da doença com dano atribuível à negativa; laudos, cronologia e contexto ajudam demonstrar causalidade.
• Na demora, confira o Tema 1467 e o alcance de sua suspensão; não apresente tese ainda não julgada como definitiva.
• Valores e multa não seguem tabelas universais. Reembolso depende de gasto, fundamento e limites próprios.
• Prescrição, rito e honorários exigem enquadramento específico; não escolha automaticamente prazo anual, cinco anos por consumo ou JEC só pelo valor.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100054 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
