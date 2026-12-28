---
name: "saude-notificacao-extrajudicial-a-plano-de-saude-por-negativa-de-cobertura-com-pedido-de-tutela-antecipada"
description: "Prepara notificação à operadora e, se cabível, petição judicial distinta com tutela de urgência, preservando a prova do pedido, da resposta ou da omissão e os requisitos de cobertura. Use quando: Quando é útil formalizar pedido e negativa ou mora do plano e avaliar medida judicial urgente, sem impor cartório, notificação formal ou esgotamento administrativo como condição universal da ação."
---

# 100050 — Notificação Extrajudicial a Plano de Saúde por Negativa de Cobertura com Pedido de Tutela Antecipada (Saúde)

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

Prepara notificação à operadora e, se cabível, petição judicial distinta com tutela de urgência, preservando a prova do pedido, da resposta ou da omissão e os requisitos de cobertura.

## Quando usar

Quando é útil formalizar pedido e negativa ou mora do plano e avaliar medida judicial urgente, sem impor cartório, notificação formal ou esgotamento administrativo como condição universal da ação.

## Prompt

Você é advogado(a) com atuação em saúde suplementar. Elabore a notificação extrajudicial e a petição judicial somente nos instrumentos solicitados e juridicamente adequados, distinguindo seus efeitos e destinatários.

DADOS NECESSÁRIOS
1. Beneficiário/representante e advogado, operadora/administradora efetivamente responsáveis, CNPJ/endereço/canais conferidos e contrato/modalidade/segmentação.
2. Tratamento/procedimento exato, código se verificável, prescrição e relatório, profissional habilitado, diagnóstico necessário e urgência ou caráter eletivo.
3. Registro/indicação sanitária, Rol e DUT atuais, alternativas, evidência e eventual PAR/decisão ANS.
4. Pedido prévio/protocolo, data/canal/documentos e resposta/negativa expressa ou omissão, fundamento real e cronologia.
5. Prazo clinicamente tolerável, risco da espera, rede/prestador apto e custos/despesas efetivas.
6. Reclamações/NIP/Ouvidoria e respostas já existentes, sem afirmar envio ou resolução.
7. Processo ou decisão anterior, finalidade da nova medida, foro/plantão aplicável e dados essenciais ao rito/valor.
8. Canal e prova de entrega/recebimento disponíveis, preferências de contato e limites de exposição dos dados de saúde.

PARTE I. NOTIFICAÇÃO EXTRAJUDICIAL
Identifique notificante, representante e notificada correta; narre fatos comprovados, protocolo, prescrição e negativa/demora. Fundamente cobertura pelo regime efetivo, sem concluir que prescrição sem alternativa basta para qualquer tecnologia além do Rol: enfrente ADI 7265/STF quando pertinente. Requeira autorização/custeio ou resposta escrita motivada e providências executáveis.
O prazo solicitado deve considerar risco clínico, RN 623/2024 (resposta), RN 566/2022 e lei especial (realização/fornecimento): urgência/emergência demanda resposta imediata, não uma franquia automática de 24-48 horas; eletivo não é sempre cinco dias, especialmente PAC/internação e prazos menores. Diga qual prazo decorre da norma e qual é pedido proporcional ao caso.
Escolha meio rastreável apropriado, inclusive canal eletrônico idôneo, correio, protocolo ou RTD conforme necessidade; não imponha cartório nem afirme que fé pública prova a veracidade de toda alegação médica ou a própria recusa. Guarde conteúdo integral, anexos, identificação e datas; envio não equivale automaticamente a recebimento, leitura ou negativa. Captura de tela é elemento a avaliar por autenticidade/integridade/contexto, não prova absoluta.
Reserve medidas judiciais/administrativas cabíveis sem ameaça infundada, tabela de indenização ou promessa de liminar. A notificação não concede tutela jurisdicional nem prova, sozinha, dano moral ou interrupção da prescrição. Requerimento prévio demonstrado não exige necessariamente esta formalidade; negativa, mora irrazoável ou omissão podem ser provadas por outros meios.

PARTE II. PEÇA JUDICIAL DISTINTA, SE SOLICITADA
Escolha inicial completa com tutela ou tutela antecipada antecedente conforme CPC, arts. 300 e 303. A segunda exige urgência contemporânea, indicação do pedido final/valor e intenção de usar o procedimento; se concedida, o art. 303, § 1º, I, prevê aditamento em quinze dias ou prazo maior fixado pelo juiz. Confira intimação, prazos e jurisprudência aplicáveis; ausência de aditamento tem consequência própria. Não confunda com cautelar antecedente dos arts. 305-310 nem prometa estabilização automática sem analisar art. 304, impugnação e jurisprudência.
Demonstre probabilidade, risco, reversibilidade e necessidade de contraditório diferido quando cabível; delimite objeto, indicação, continuidade, prestador conforme regime e prazo clinicamente fundamentado. Não peça qualquer tratamento futuro ou instituição de livre escolha sem base. Astreintes proporcionais e revisáveis, sem faixa obrigatória baseada no tamanho da operadora. Pedidos de custeio, reembolso e dano moral têm fundamentos/provas distintos.
Se o risco impedir notificação formal prévia, explicite a urgência e os registros já existentes; não imponha espera de NIP ou de prazo unilateral incompatível com a saúde. Isso não cria dispensa geral dos requisitos materiais/técnicos da ADI 7265. Confira o canal real e a competência do tribunal para plantão, sem presumir protocolo por e-mail.

REGRAS COMUNS DA ANÁLISE
- Identifique contratação individual/familiar, coletiva empresarial/por adesão, autogestão, data e adaptação do contrato, segmentação, abrangência geográfica, rede, carências/CPT e quem efetivamente nega/cobra. Não aplique automaticamente o CDC à autogestão (Súmula 608/STJ), nem confunda assistência suplementar com dever do SUS.
- Confira o texto e os anexos da RN ANS 465/2021 e alterações vigentes na data do fato, o procedimento exato, a indicação e eventual DUT. Para cobertura excepcional realmente além do Rol, examine os cinco requisitos cumulativos da ADI 7265/STF, julgada em 18/09/2025: prescrição por médico/odontólogo habilitado; inexistência de negativa expressa da ANS ou de pendência de análise em PAR; ausência de alternativa terapêutica adequada no Rol; eficácia e segurança apoiadas em evidências científicas de alto nível/ATS; registro na Anvisa. Aplique a interpretação constitucional do art. 10, § 13, da Lei 9.656/1998, e não apenas a alternativa literal de seus incisos ou os parâmetros de 2022 isolados. Demonstre o prévio pedido e a negativa, mora irrazoável ou omissão; examine a legalidade da não incorporação sem substituir o mérito técnico da ANS; solicite consulta prévia ao NATJUS disponível ou expertise idônea, sem decidir apenas pela prescrição unilateral; em deferimento, requeira ofício à ANS. Confira decisões/efeitos posteriores antes do uso, sem inventar trânsito ou dispensa geral desses requisitos para tutelas urgentes.
- Diferencie resposta da operadora e efetiva realização do tratamento: RN 623/2024, arts. 10 a 16, vigente desde 01/07/2025, exige protocolo, resposta assistencial imediata em urgência/emergência, em regra até cinco dias úteis nos demais casos e até dez dias úteis para PAC/internação eletiva, respeitado prazo menor de atendimento; negativa fundamentada e escrita independentemente de pedido. A realização observa a RN 566/2022, suas retificações e alterações, com rede/região de saúde vigente e eventual transporte/reembolso. Não invente prazo universal de 48 horas, prestador de livre escolha ou reembolso integral em toda hipótese.
- Tutela pelo CPC, art. 300, exige probabilidade, risco documentado, medida executável e exame da reversibilidade: detalhe objeto, continuidade, prazo clinicamente adequado e multa proporcional. Não presuma urgência apenas pelo diagnóstico. Não condicione acesso judicial ao esgotamento da NIP/Ouvidoria; esses canais não são órgãos judicantes.
- Separe custeio futuro, reembolso de despesas efetivamente comprovadas e danos. O Tema 1365/STJ afasta dano moral presumido pela simples negativa: demonstre circunstâncias adicionais e repercussão concreta, sem prometer condenação. O Tema 1467/STJ, consultado em novembro de 2026, está afetado para demora injustificada; confira seu estado e o alcance da suspensão de REsp/AREsp em segunda instância/STJ, sem suspender automaticamente toda demanda de origem ou tratar tese ainda não firmada como julgada.
- Não invente fatos, negativas, registro sanitário, literatura, cláusulas ou precedentes. Diferencie o que os documentos provam do que precisa de diligência, use apenas dados necessários de saúde e peça proteção adequada ao sigilo. Justifique legitimidade, competência, adequação do rito/complexidade da prova e valor da causa (CPC, art. 292); JEC não decorre só do valor. Confira a fonte primária e a vigência antes de citar e declare limites concretos de acesso.
- No que couber ao ato e à sua data, examine a Lei 15.378/2026 (Estatuto dos Direitos do Paciente), publicada e vigente desde 07/04/2026: qualidade/segurança e transferência clinicamente segura (arts. 8º e 9º), participação e informação inclusive cuidados após alta (arts. 11 a 14), segunda opinião e diretivas (arts. 18 e 20), sigilo e acesso ao prontuário com cópia sem ônus/sem justificativa (arts. 15 a 19). Confirme representante habilitado e dados necessários; parentesco não autoriza acesso irrestrito. Compatibilize normas éticas anteriores com a lei, sem impor limitação infralegal automática nem confundir violação, nexo e indenização.

SAÍDA EM SETE BLOCOS
1. Diagnóstico jurídico e pendências essenciais. 2. Minuta de notificação, se pedida, com objeto, base e prazo individualizados. 3. Prova de conteúdo/entrega e próximos atos. 4. Escolha fundamentada do instrumento judicial. 5. Petição distinta com tutela e pedidos cabíveis, se solicitada e viável. 6. Checklist documental, prazos, competência, rito e valor. 7. Fontes e limites. Nenhum envio, protocolo ou contato é executado por este roteiro.

## Dicas

• Separe notificação e petição: operadora não concede tutela judicial, e cartório não é requisito universal para demonstrar o pedido prévio.
• Preserve conteúdo e prova de entrega; envio, recebimento, leitura e recusa não são sinônimos.
• Urgência/emergência não autoriza aguardar automaticamente 24-48 horas. Distingua resposta, atendimento e prazo judicial solicitado.
• Fora do Rol exige enfrentar ADI 7265; prescrição isolada e inexistência de alternativa não bastam, por si, a todos os requisitos.
• Tutela antecedente tem procedimento e aditamento próprios. Notificação não garante dano moral nem interrupção da prescrição.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100050 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
