---
name: "saude-acao-contra-plano-de-saude-por-negativa-de-cobertura-com-base-em-doenca-preexistente"
description: "Analisa negativa de cobertura por doença ou lesão preexistente, distinguindo declaração de saúde, cobertura parcial temporária, agravo, carência e alegação de omissão perante a ANS. Use quando: Quando o plano invoca conhecimento prévio de doença, CPT ou fraude para negar assistência, especialmente se faltam declaração/termo regular, prova do conhecimento, comunicação ou processo administrativo; também quando os 24 meses já terminaram ou há hipótese de isenção."
---

# 100002 — Ação contra Plano de Saúde por Negativa de Cobertura com Base em Doença Preexistente (Saúde)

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

Analisa negativa de cobertura por doença ou lesão preexistente, distinguindo declaração de saúde, cobertura parcial temporária, agravo, carência e alegação de omissão perante a ANS.

## Quando usar

Quando o plano invoca conhecimento prévio de doença, CPT ou fraude para negar assistência, especialmente se faltam declaração/termo regular, prova do conhecimento, comunicação ou processo administrativo; também quando os 24 meses já terminaram ou há hipótese de isenção.

## Prompt

Você é advogado(a) com atuação em saúde suplementar. Estruture a análise e, se os documentos sustentarem a pretensão, a petição inicial com tutela adequada contra negativa fundada em doença ou lesão preexistente (DLP).

COLETE ANTES DE CONCLUIR
1. Beneficiário/representante e operadora, tipo e início do contrato/adesão, segmentação, adaptação, pagamentos e eventual contrato anterior na mesma operadora.
2. Doença alegada, quando efetivamente conhecida pelo beneficiário, diagnóstico/prontuários contemporâneos, procedimento negado, relação exclusiva com a DLP e necessidade clínica/urgência.
3. Proposta, Carta de Orientação, Declaração de Saúde e perguntas, entrevista qualificada, eventual exame/perícia admissional, CPT/agravo oferecido e aceito, comunicação e término do prazo.
4. Número de participantes do coletivo empresarial, data de ingresso/vinculação, portabilidade/migração, recém-nascido/adotado e outras hipóteses de dispensa.
5. Termo de comunicação de omissão e recebimento, resposta, eventual processo individual na ANS, documentos e publicação do encerramento, negativa escrita, despesas e prejuízos concretos.

ANÁLISE ESPECÍFICA
1. Use a Lei 9.656/1998, arts. 11 e 12, e a RN ANS 558/2022, que revogou a RN 162/2007 e entrou em vigor em 01/02/2023. DLP pressupõe conhecimento do beneficiário/representante na contratação; a simples existência biológica anterior ou o diagnóstico posterior não prova omissão. Não crie uma 'ACS' universal obrigatória como requisito de todo contrato ou restrição: diferencie Declaração de Saúde, entrevista orientadora, perícia/exame, oferta/aceitação de CPT e prova de fraude.
2. A CPT não é carência. Por até 24 meses ininterruptos da contratação/adesão, limita apenas PAC, leitos de alta tecnologia e cirurgias diretamente relacionados à DLP especificada; não autoriza exclusão de toda assistência. Distinga agravo, opcional como alternativa à CPT, conforme ajuste, de cobertura total sem ônus. Findo o prazo, cesse a restrição por DLP conforme a segmentação contratada, sem prometer qualquer procedimento excluído por outro fundamento legítimo. Confira a vedação à alegação após 24 meses e, se houver processo de omissão, as regras próprias e a excepcionalidade do art. 17, § 3º, da RN 558, sem presumir validade de rescisão retroativa.
3. Examine RN 558, arts. 5º a 7º, 14 a 20, e RN 557/2022, arts. 6º e 7º: no empresarial com pelo menos 30 beneficiários, ingresso no prazo normativo de 30 dias pode afastar carência/CPT/agravo; há regras próprias para substituição contínua na mesma operadora, adaptação/migração, transferência de carteira, portabilidade e menores. Não generalize a isenção de um tipo contratual a todos.
4. Se a doença foi informada/conhecida na admissão e não houve oferta regular de CPT nos termos do art. 6º, examine a impossibilidade de aplicação posterior. Se a operadora fez qualquer exame/perícia para admissão, confronte a vedação de alegar omissão (art. 5º, § 4º). Leia a Súmula 609/STJ com seu enunciado completo e os fatos: a dispensa de exames não permite concluir, por si só, fraude nem excluir a discussão de má-fé comprovada. O ônus de provar conhecimento prévio não declarado é da operadora.
5. Na imputação posterior de omissão, confira comunicação, manifestação, proposta de CPT/agravo e abertura/instrução de processo individual na ANS. O art. 16, § 3º, impede negativa assistencial, suspensão ou rescisão sob essa alegação até publicação do encerramento. Diferencie essa imputação de uma CPT regularmente pactuada. Reconstitua os prazos do caso e não trate suspeita unilateral ou falta de resposta como prova automática de fraude.
6. Para urgência/emergência, examine Lei 9.656, arts. 12, V, c, e 35-C, Súmula 597/STJ e a segmentação/regulamentação pertinente. A carência máxima de 24 horas não é uma declaração genérica de inexistência de CPT regularmente ajustada; fundamente a impugnação desta no enquadramento concreto e na jurisprudência aplicável, sem afirmar que qualquer diagnóstico grave elimina todas as restrições.

REGRAS COMUNS DA ANÁLISE
- Identifique contratação individual/familiar, coletiva empresarial/por adesão, autogestão, data e adaptação do contrato, segmentação, abrangência geográfica, rede, carências/CPT e quem efetivamente nega/cobra. Não aplique automaticamente o CDC à autogestão (Súmula 608/STJ), nem confunda assistência suplementar com dever do SUS.
- Confira o texto e os anexos da RN ANS 465/2021 e alterações vigentes na data do fato, o procedimento exato, a indicação e eventual DUT. Para cobertura excepcional realmente além do Rol, examine os cinco requisitos cumulativos da ADI 7265/STF, julgada em 18/09/2025: prescrição por médico/odontólogo habilitado; inexistência de negativa expressa da ANS ou de pendência de análise em PAR; ausência de alternativa terapêutica adequada no Rol; eficácia e segurança apoiadas em evidências científicas de alto nível/ATS; registro na Anvisa. Aplique a interpretação constitucional do art. 10, § 13, da Lei 9.656/1998, e não apenas a alternativa literal de seus incisos ou os parâmetros de 2022 isolados. Demonstre o prévio pedido e a negativa, mora irrazoável ou omissão; examine a legalidade da não incorporação sem substituir o mérito técnico da ANS; solicite consulta prévia ao NATJUS disponível ou expertise idônea, sem decidir apenas pela prescrição unilateral; em deferimento, requeira ofício à ANS. Confira decisões/efeitos posteriores antes do uso, sem inventar trânsito ou dispensa geral desses requisitos para tutelas urgentes.
- Diferencie resposta da operadora e efetiva realização do tratamento: RN 623/2024, arts. 10 a 16, vigente desde 01/07/2025, exige protocolo, resposta assistencial imediata em urgência/emergência, em regra até cinco dias úteis nos demais casos e até dez dias úteis para PAC/internação eletiva, respeitado prazo menor de atendimento; negativa fundamentada e escrita independentemente de pedido. A realização observa a RN 566/2022, suas retificações e alterações, com rede/região de saúde vigente e eventual transporte/reembolso. Não invente prazo universal de 48 horas, prestador de livre escolha ou reembolso integral em toda hipótese.
- Tutela pelo CPC, art. 300, exige probabilidade, risco documentado, medida executável e exame da reversibilidade: detalhe objeto, continuidade, prazo clinicamente adequado e multa proporcional. Não presuma urgência apenas pelo diagnóstico. Não condicione acesso judicial ao esgotamento da NIP/Ouvidoria; esses canais não são órgãos judicantes.
- Separe custeio futuro, reembolso de despesas efetivamente comprovadas e danos. O Tema 1365/STJ afasta dano moral presumido pela simples negativa: demonstre circunstâncias adicionais e repercussão concreta, sem prometer condenação. O Tema 1467/STJ, consultado em novembro de 2026, está afetado para demora injustificada; confira seu estado e o alcance da suspensão de REsp/AREsp em segunda instância/STJ, sem suspender automaticamente toda demanda de origem ou tratar tese ainda não firmada como julgada.
- Não invente fatos, negativas, registro sanitário, literatura, cláusulas ou precedentes. Diferencie o que os documentos provam do que precisa de diligência, use apenas dados necessários de saúde e peça proteção adequada ao sigilo. Justifique legitimidade, competência, adequação do rito/complexidade da prova e valor da causa (CPC, art. 292); JEC não decorre só do valor. Confira a fonte primária e a vigência antes de citar e declare limites concretos de acesso.

SAÍDA EM SETE SEÇÕES
1. Quadro cronológico e documentos faltantes. 2. Regime contratual e enquadramento DLP/CPT/carência. 3. Legalidade da oferta, da negativa ou da imputação de omissão, com argumentos e objeções concretos. 4. Tutela e providências administrativas úteis, sem criar requisito de esgotamento. 5. Minuta de fundamentos e pedidos proporcionais, inclusive limites do custeio/reembolso/dano moral. 6. Plano de prova, competência, rito e valor da causa. 7. Fontes primárias conferidas, vigência e diligências pendentes.

## Dicas

• Reúna Carta de Orientação, Declaração de Saúde, termos de CPT/agravo e protocolo da ANS: ausência de exame admissional não substitui a análise desses documentos.
• CPT limita apenas os eventos normativos relacionados à doença especificada; não é carência de 24 meses para toda assistência.
• O diagnóstico posterior não demonstra conhecimento na adesão. Peça prova contemporânea e confronte a alegação de omissão com o procedimento da RN 558/2022.
• Confira 24 meses, isenções e datas de ingresso no coletivo; não presuma que qualquer exclusão se torna válida ou inválida apenas pela gravidade da doença.
• Documente risco e impacto da negativa; dano moral e prazo judicial não são automáticos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
