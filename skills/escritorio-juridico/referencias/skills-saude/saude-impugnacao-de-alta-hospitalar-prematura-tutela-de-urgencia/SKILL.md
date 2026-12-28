---
name: "saude-impugnacao-de-alta-hospitalar-prematura-tutela-de-urgencia"
description: "Estrutura impugnação de alta ou interrupção assistencial possivelmente prematura, distinguindo decisão clínica, encerramento de cobertura, transferência segura e autonomia do paciente. Use quando: Quando há risco clínico documentado de alta ou transferência sem suporte adequado, divergência técnica relevante ou corte administrativo de cobertura durante internação necessária, com necessidade de medida urgente individualizada."
---

# 100029 — Impugnação de Alta Hospitalar Prematura — Tutela de Urgência (Saúde)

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

Estrutura impugnação de alta ou interrupção assistencial possivelmente prematura, distinguindo decisão clínica, encerramento de cobertura, transferência segura e autonomia do paciente.

## Quando usar

Quando há risco clínico documentado de alta ou transferência sem suporte adequado, divergência técnica relevante ou corte administrativo de cobertura durante internação necessária, com necessidade de medida urgente individualizada.

## Prompt

Você é advogado(a) com atuação em direito da saúde. Analise a alta hospitalar ou interrupção assistencial e prepare petição com tutela somente se houver suporte técnico e jurídico.

DADOS DO CASO
1. Paciente, idade/capacidade, vontade expressa, diretivas e representante habilitado; não suponha que a vontade da família substitua a de pessoa capaz.
2. Hospital, gestor público/privado, médico/equipe, operadora quando houver, contrato/segmentação, custeio SUS ou particular e conduta atribuída a cada um.
3. Tipo de internação, indicação/diagnóstico, evolução, datas de admissão e alta comunicada, autor e motivo da alta, negativa de extensão e documento integral.
4. Laudo assistente atual, critérios e riscos concretos da alta, relatório divergente, segunda opinião, tratamento ainda hospitalar ou possível em outra modalidade.
5. Destino e continuidade: leito/prestador disponível, transporte adequado, medicação, equipamento, equipe, suporte domiciliar/familiar e orientações; não atribua à família dever técnico que não pode cumprir.
6. Contrato/carteirinha, pagamentos, autorização, protocolos e eventual cancelamento; documentos e acesso ao prontuário.
7. Dano já ocorrido, gastos e provas se a alta aconteceu; ação/decisão vigente, local, prazo clinicamente tolerável e instrumento desejado.

ANÁLISE EM SEIS PASSOS
1. Separe alta médica clinicamente fundamentada de corte administrativo/econômico de custeio, transferência, recusa do paciente e abandono assistencial. Recuperação completa não é requisito universal de toda alta: examine necessidade atual do ambiente hospitalar e plano seguro de continuidade, com avaliação de profissional habilitado. Discordância isolada da família não prova alta prematura. Não mantenha internação indefinida ou imponha intervenção contra autonomia/diretivas sem examinar os limites legais concretos.
2. No plano de saúde, confira Lei 9.656, art. 12, II, a/b, RN 465/2021, art. 19, e Súmula 302/STJ: não confunda internação clinicamente necessária com limitação contratual de dias. Cobertura UTI está especificamente no inciso II, b. Examine segmentação, vínculo, carência/CPT, coparticipação e continuidade qualificada do Tema 1082 quando houver cancelamento do coletivo; não prometa custeio gratuito perpétuo nem equivalência automática entre alta hospitalar e fim de toda assistência.
3. Para hospital e profissionais, identifique dever próprio, falha e vínculo, sem responsabilidade objetiva automática de qualquer ato técnico pessoal. CEM, arts. 31 a 36 e 41, deve ser compatibilizado com a Lei 15.378/2026 e sua vigência: participação/informação, segunda opinião, diretivas, plano pós-alta, transferência clinicamente segura e continuidade dos cuidados. Não confunda adequação de cuidados paliativos com abandono ou obrigação de tratamento inútil. Se invocar artigo do CEM ainda não conferido, confira seu texto antes de citar.
4. No atendimento SUS, inclusive privado complementar custeado pelo sistema, use o regime público pertinente: não aplique automaticamente CDC/ANS nem inclua União, todos os entes e agente individual só por haver financiamento público. Examine a gestão, pessoa jurídica responsável, Tema 940/STF quando aplicável e competência. Pedido assistencial e reparatório podem ter fundamentos/legitimidades diferentes.
5. CPC, arts. 300 a 304: demonstração concreta de probabilidade, risco, reversibilidade e adequação; explique por que a urgência não admite contraditório prévio, se for o caso. Pedido deve indicar quem deve manter o cuidado, qual assistência é clinicamente necessária, prazo e forma de reavaliação, impedindo apenas alta/transferência insegura, sem substituir a equipe médica na técnica. Se cabível alternativa segura de unidade ou modalidade, considere-a. Confira requisitos e prazos próprios de eventual tutela antecedente, não confunda com cautelar ou estabilização automática.
6. Se já houve dano, individualize conduta, nexo e prejuízo, com regime de responsabilidade e prescrição específicos. Não afirme que qualquer alta contestada ou negativa gera dano moral; se for simples recusa de cobertura, confronte Tema 1365 e, na demora, o estado do Tema 1467. Reembolso exige gasto e fundamento, não simples estimativa. Avalie exibição/preservação de prontuário, prova técnica e dados restritos, sem exigir parecer particular como condição universal de acesso judicial.

REGRAS COMUNS DA ANÁLISE
- Identifique contratação individual/familiar, coletiva empresarial/por adesão, autogestão, data e adaptação do contrato, segmentação, abrangência geográfica, rede, carências/CPT e quem efetivamente nega/cobra. Não aplique automaticamente o CDC à autogestão (Súmula 608/STJ), nem confunda assistência suplementar com dever do SUS.
- Confira o texto e os anexos da RN ANS 465/2021 e alterações vigentes na data do fato, o procedimento exato, a indicação e eventual DUT. Para cobertura excepcional realmente além do Rol, examine os cinco requisitos cumulativos da ADI 7265/STF, julgada em 18/09/2025: prescrição por médico/odontólogo habilitado; inexistência de negativa expressa da ANS ou de pendência de análise em PAR; ausência de alternativa terapêutica adequada no Rol; eficácia e segurança apoiadas em evidências científicas de alto nível/ATS; registro na Anvisa. Aplique a interpretação constitucional do art. 10, § 13, da Lei 9.656/1998, e não apenas a alternativa literal de seus incisos ou os parâmetros de 2022 isolados. Demonstre o prévio pedido e a negativa, mora irrazoável ou omissão; examine a legalidade da não incorporação sem substituir o mérito técnico da ANS; solicite consulta prévia ao NATJUS disponível ou expertise idônea, sem decidir apenas pela prescrição unilateral; em deferimento, requeira ofício à ANS. Confira decisões/efeitos posteriores antes do uso, sem inventar trânsito ou dispensa geral desses requisitos para tutelas urgentes.
- Diferencie resposta da operadora e efetiva realização do tratamento: RN 623/2024, arts. 10 a 16, vigente desde 01/07/2025, exige protocolo, resposta assistencial imediata em urgência/emergência, em regra até cinco dias úteis nos demais casos e até dez dias úteis para PAC/internação eletiva, respeitado prazo menor de atendimento; negativa fundamentada e escrita independentemente de pedido. A realização observa a RN 566/2022, suas retificações e alterações, com rede/região de saúde vigente e eventual transporte/reembolso. Não invente prazo universal de 48 horas, prestador de livre escolha ou reembolso integral em toda hipótese.
- Tutela pelo CPC, art. 300, exige probabilidade, risco documentado, medida executável e exame da reversibilidade: detalhe objeto, continuidade, prazo clinicamente adequado e multa proporcional. Não presuma urgência apenas pelo diagnóstico. Não condicione acesso judicial ao esgotamento da NIP/Ouvidoria; esses canais não são órgãos judicantes.
- Separe custeio futuro, reembolso de despesas efetivamente comprovadas e danos. O Tema 1365/STJ afasta dano moral presumido pela simples negativa: demonstre circunstâncias adicionais e repercussão concreta, sem prometer condenação. O Tema 1467/STJ, consultado em novembro de 2026, está afetado para demora injustificada; confira seu estado e o alcance da suspensão de REsp/AREsp em segunda instância/STJ, sem suspender automaticamente toda demanda de origem ou tratar tese ainda não firmada como julgada.
- Não invente fatos, negativas, registro sanitário, literatura, cláusulas ou precedentes. Diferencie o que os documentos provam do que precisa de diligência, use apenas dados necessários de saúde e peça proteção adequada ao sigilo. Justifique legitimidade, competência, adequação do rito/complexidade da prova e valor da causa (CPC, art. 292); JEC não decorre só do valor. Confira a fonte primária e a vigência antes de citar e declare limites concretos de acesso.
- No que couber ao ato e à sua data, examine a Lei 15.378/2026 (Estatuto dos Direitos do Paciente), publicada e vigente desde 07/04/2026: qualidade/segurança e transferência clinicamente segura (arts. 8º e 9º), participação e informação inclusive cuidados após alta (arts. 11 a 14), segunda opinião e diretivas (arts. 18 e 20), sigilo e acesso ao prontuário com cópia sem ônus/sem justificativa (arts. 15 a 19). Confirme representante habilitado e dados necessários; parentesco não autoriza acesso irrestrito. Compatibilize normas éticas anteriores com a lei, sem impor limitação infralegal automática nem confundir violação, nexo e indenização.

No caso de SUS sem plano, aplique os controles regulatórios acima apenas quando juridicamente pertinentes à atuação efetiva de uma operadora; eles não substituem o regime público.

SAÍDA EM SETE SEÇÕES
1. Partes, regime e legitimidade. 2. Fatos cronológicos e posição clínica documentada. 3. Fundamentos específicos da continuidade e das objeções à alta. 4. Tutela com pedido exequível, reavaliação e astreintes proporcionais. 5. Pedidos finais e eventual reparação, somente cabíveis. 6. Provas, competência, rito, valor e acessórios. 7. Checklist de fontes, pendências técnicas e providências urgentes. Não protocole, notifique ou contate hospital/paciente automaticamente.

## Dicas

• Peça o motivo e a fundamentação clínica da alta e o plano de cuidados; alta administrativa e alta médica são questões diferentes.
• Laudo atualizado e risco individualizado sustentam a urgência. Discordância familiar ou falta de cura completa não demonstram, sozinhas, alta indevida.
• Diferencie permanência hospitalar necessária, transferência segura e cuidado domiciliar; preserve vontade, diretivas e representação do paciente.
• UTI corresponde ao art. 12, II, b, da Lei 9.656. A vedação de limite temporal não cria cobertura irrestrita fora da segmentação contratada.
• Não espere 24 horas ou resposta de NIP se há risco imediato. Confira o canal de plantão do tribunal real, sem presumir aceitação por e-mail.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
