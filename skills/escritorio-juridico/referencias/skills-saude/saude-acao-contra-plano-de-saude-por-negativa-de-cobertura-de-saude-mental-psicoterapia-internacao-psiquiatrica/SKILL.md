---
name: "saude-acao-contra-plano-de-saude-por-negativa-de-cobertura-de-saude-mental-psicoterapia-internacao-psiquiatrica"
description: "Analisa recusa ou limitação de atendimento em saúde mental, distinguindo sessões ambulatoriais, hospital-dia, internação necessária, rede disponível e coparticipação contratual. Use quando: Quando o plano limita sessões com psicólogo, recusa hospital-dia ou internação psiquiátrica/dependência química, interrompe assistência ou cobra coparticipação contestada, exigindo exame da prescrição, segmentação, rede e condições clínicas."
---

# 100039 — Ação contra Plano de Saúde por Negativa de Cobertura de Saúde Mental (Psicoterapia / Internação Psiquiátrica) (Saúde)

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

Analisa recusa ou limitação de atendimento em saúde mental, distinguindo sessões ambulatoriais, hospital-dia, internação necessária, rede disponível e coparticipação contratual.

## Quando usar

Quando o plano limita sessões com psicólogo, recusa hospital-dia ou internação psiquiátrica/dependência química, interrompe assistência ou cobra coparticipação contestada, exigindo exame da prescrição, segmentação, rede e condições clínicas.

## Prompt

Você é advogado(a) com atuação em saúde suplementar e saúde mental. Analise a negativa ou limitação e prepare a peça adequada, com tutela se os elementos do caso a justificarem.

COLETA DO CASO
1. Beneficiário/representante, idade/capacidade, tipo/data do contrato, adaptação, segmentação, área/rede, carências/CPT e regras de coparticipação.
2. Diagnóstico e avaliação individual, profissional assistente, sessões/frequência/duração, plano terapêutico, alternativas extra-hospitalares, risco atual e justificativa para eventual internação.
3. Modalidade: ambulatório, hospital-dia, internação voluntária/involuntária/compulsória ou dependência química; estabelecimento habilitado, equipe, leitos e consentimento/laudo/ordem judicial quando exigidos.
4. Pedido, protocolo, negativa/demora, indicação de prestador efetivamente apto pela operadora, localização, capacidade e disponibilidade; eventual internação fora da rede e motivo concreto da escolha.
5. Dias já internados no ano contratual, cláusula clara de coparticipação e informação prévia, percentual/base de cálculo, despesas, pagamentos e repercussões adicionais da recusa.

ANÁLISE ESPECÍFICA
1. Nos planos regulamentados/adaptados com cobertura ambulatorial pertinente, a RN 541/2022 alterou a RN 465/2021 e eliminou os limites de consultas/sessões com psicólogos, fonoaudiólogos, terapeutas ocupacionais e fisioterapeutas desde 01/08/2022, com prescrição e enquadramento adequados. Não repita antigas quantidades mínimas como teto atual, nem transforme ausência de limite numérico em autorização automática de qualquer método, local, profissional ou serviço não contratado. Confira os anexos atuais e a cobertura do procedimento exato.
2. Para segmentação hospitalar pertinente, confronte limitação temporal de internação necessária com a Lei 9.656/1998, art. 12, II, e Súmula 302/STJ. A RN 465, art. 19, prevê hospital-dia psiquiátrico conforme anexos/DUT e internação em número ilimitado de dias, respeitado o quadro clínico. Diferencie a duração clínica da internação, carência e fator moderador financeiro: não são a mesma controvérsia.
3. O Tema 1032/STJ admite coparticipação expressamente ajustada e informada, de no máximo 50% das despesas, em internações por transtornos psiquiátricos superiores a 30 dias por ano, preservado o equilíbrio financeiro. Confira a contagem do ano de contrato, dias contínuos ou não, base e cláusula da RN 465, art. 19, II. Não diga que o tema autoriza cortar assistência no 31º dia, cobrar 50% em todo caso ou transferir qualquer custo integral ao paciente.
4. Fora da rede, diferencie livre escolha, urgência/emergência e falha em oferecer prestador apto nos termos da RN 566/2022 e alterações. Fundamente o custeio/reembolso e a coparticipação conforme fatos, contrato, alcance da norma e jurisprudência atual; há decisões de 2026 com enquadramentos distintos. O AgInt no REsp 2.231.760/MT, DJEN 01/10/2026, reconheceu distinção do Tema 1032 no cenário de urgência e ausência/omissão de rede, com reembolso integral e afastamento da coparticipação; o REsp 2.202.615/MT, DJEN 27/04/2026, aplicou limite de tabela e coparticipação. Enfrente essa diferença e a orientação aplicável sem prometer unanimidade, reembolso integral universal ou clínica de livre escolha.
5. A Lei 10.216/2001 exige tratamento digno, preferência comunitária, insuficiência de recursos extra-hospitalares para internação e laudo circunstanciado; diferencie modalidades/competência e comunicações legais. Em dependência de drogas, confira também Lei 11.343/2006, arts. 23-A e 23-B: requisitos de internação, equipe/unidade de saúde, projeto terapêutico e limites próprios, inclusive proibição de internação em comunidade terapêutica acolhedora. Não confunda liberdade de custeio com licença para internação irregular, nem imponha o prazo da desintoxicação involuntária a todas as internações psiquiátricas.
6. CAPS integra política/rede pública: sua indicação não cria automaticamente obrigação de o plano custear qualquer estrutura pública, serviço social ou acolhimento residencial. Distinga prestação assistencial coberta, hospital-dia e atendimento do SUS. Para fármaco domiciliar ou tecnologia realmente além do Rol, verifique o regime legal próprio, registro e requisitos excepcionais; não estenda o fim do limite de sessões a todos os medicamentos de uso em casa.

REGRAS COMUNS DA ANÁLISE
- Identifique contratação individual/familiar, coletiva empresarial/por adesão, autogestão, data e adaptação do contrato, segmentação, abrangência geográfica, rede, carências/CPT e quem efetivamente nega/cobra. Não aplique automaticamente o CDC à autogestão (Súmula 608/STJ), nem confunda assistência suplementar com dever do SUS.
- Confira o texto e os anexos da RN ANS 465/2021 e alterações vigentes na data do fato, o procedimento exato, a indicação e eventual DUT. Para cobertura excepcional realmente além do Rol, examine os cinco requisitos cumulativos da ADI 7265/STF, julgada em 18/09/2025: prescrição por médico/odontólogo habilitado; inexistência de negativa expressa da ANS ou de pendência de análise em PAR; ausência de alternativa terapêutica adequada no Rol; eficácia e segurança apoiadas em evidências científicas de alto nível/ATS; registro na Anvisa. Aplique a interpretação constitucional do art. 10, § 13, da Lei 9.656/1998, e não apenas a alternativa literal de seus incisos ou os parâmetros de 2022 isolados. Demonstre o prévio pedido e a negativa, mora irrazoável ou omissão; examine a legalidade da não incorporação sem substituir o mérito técnico da ANS; solicite consulta prévia ao NATJUS disponível ou expertise idônea, sem decidir apenas pela prescrição unilateral; em deferimento, requeira ofício à ANS. Confira decisões/efeitos posteriores antes do uso, sem inventar trânsito ou dispensa geral desses requisitos para tutelas urgentes.
- Diferencie resposta da operadora e efetiva realização do tratamento: RN 623/2024, arts. 10 a 16, vigente desde 01/07/2025, exige protocolo, resposta assistencial imediata em urgência/emergência, em regra até cinco dias úteis nos demais casos e até dez dias úteis para PAC/internação eletiva, respeitado prazo menor de atendimento; negativa fundamentada e escrita independentemente de pedido. A realização observa a RN 566/2022, suas retificações e alterações, com rede/região de saúde vigente e eventual transporte/reembolso. Não invente prazo universal de 48 horas, prestador de livre escolha ou reembolso integral em toda hipótese.
- Tutela pelo CPC, art. 300, exige probabilidade, risco documentado, medida executável e exame da reversibilidade: detalhe objeto, continuidade, prazo clinicamente adequado e multa proporcional. Não presuma urgência apenas pelo diagnóstico. Não condicione acesso judicial ao esgotamento da NIP/Ouvidoria; esses canais não são órgãos judicantes.
- Separe custeio futuro, reembolso de despesas efetivamente comprovadas e danos. O Tema 1365/STJ afasta dano moral presumido pela simples negativa: demonstre circunstâncias adicionais e repercussão concreta, sem prometer condenação. O Tema 1467/STJ, consultado em novembro de 2026, está afetado para demora injustificada; confira seu estado e o alcance da suspensão de REsp/AREsp em segunda instância/STJ, sem suspender automaticamente toda demanda de origem ou tratar tese ainda não firmada como julgada.
- Não invente fatos, negativas, registro sanitário, literatura, cláusulas ou precedentes. Diferencie o que os documentos provam do que precisa de diligência, use apenas dados necessários de saúde e peça proteção adequada ao sigilo. Justifique legitimidade, competência, adequação do rito/complexidade da prova e valor da causa (CPC, art. 292); JEC não decorre só do valor. Confira a fonte primária e a vigência antes de citar e declare limites concretos de acesso.

SAÍDA EM SETE SEÇÕES
1. Fatos, condição atual e documentos. 2. Modalidade/segmentação e procedimento devido. 3. Análise da negativa, rede, limites e coparticipação, com objeções e distinções. 4. Tutela proporcional e continuidade assistencial juridicamente viável. 5. Pedidos de custeio/reembolso, declaração específica e eventual reparação concretamente fundamentada. 6. Provas, competência, rito, legitimidade e valor da causa. 7. Fontes atuais, limites e diligências pendentes, com proteção aos dados de saúde.

## Dicas

• O fim do limite de sessões com psicólogo não significa cobertura automática de toda terapia ou livre escolha de clínica: confira procedimento, prescrição, segmentação e rede.
• Limite de dias e coparticipação são questões diferentes. Tema 1032 não autoriza interromper internação necessária no 31º dia.
• Documente a procura e a ausência de prestador apto. Livre escolha e descumprimento da garantia de rede podem gerar regimes diferentes de reembolso.
• Internação exige indicação e regularidade próprias; diferencie hospital/unidade de saúde, hospital-dia, CAPS e comunidade terapêutica.
• A crise deve ser individualmente documentada. Dano moral não é presumido pela simples recusa, conforme Tema 1365/STJ.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
