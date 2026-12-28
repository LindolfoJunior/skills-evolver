---
name: "saude-acao-de-reembolso-por-atendimento-de-urgencia-em-rede-nao-credenciada"
description: "Avalia o direito e os limites de reembolso de atendimento urgente fora da rede, distinguindo impossibilidade de uso da rede, descumprimento da garantia de atendimento e livre escolha contratual. Use quando: Quando o beneficiário pagou assistência urgente fora da rede e o plano nega ou limita o ressarcimento, exigindo documentar o quadro, a rede efetivamente disponível, os pagamentos, a tabela e o fundamento de cobertura."
---

# 100035 — Ação de Reembolso por Atendimento de Urgência em Rede Não Credenciada (Saúde)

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

Avalia o direito e os limites de reembolso de atendimento urgente fora da rede, distinguindo impossibilidade de uso da rede, descumprimento da garantia de atendimento e livre escolha contratual.

## Quando usar

Quando o beneficiário pagou assistência urgente fora da rede e o plano nega ou limita o ressarcimento, exigindo documentar o quadro, a rede efetivamente disponível, os pagamentos, a tabela e o fundamento de cobertura.

## Prompt

Você é advogado(a) com atuação em saúde suplementar. Prepare parecer ou inicial de reembolso por atendimento urgente em prestador não credenciado.

COLETE
1. Beneficiário/representação, operadora, tipo/data/adaptação e segmentação do contrato, abrangência, tabela de reembolso, livre escolha, coparticipação e carência/CPT.
2. Data/local do evento e do atendimento, quadro e declaração médica, motivo da urgência/emergência e possibilidade concreta de usar a rede.
3. Tentativas de contato quando compatíveis com o risco, protocolos, prestador indicado, disponibilidade/capacidade, distâncias, área de cobertura e eventual falha/omissão da operadora.
4. Escolha do estabelecimento, encaminhamento clínico, valores cobrados, pagamentos efetivos, notas fiscais e discriminação dos itens e pagadores; diferencie dívida ainda não paga de gasto reembolsável.
5. Pedido de reembolso, documentos entregues, data, negativa/glosa e cálculo/tabela efetivamente utilizados pela operadora.
6. Tratamento ainda em curso, risco, momento em que surgiu opção de rede adequada, despesas futuras, dano adicional e provas.
7. Parecer ou ação desejados, decisão anterior, foro, datas relevantes para prescrição e requisitos de rito.

ANÁLISE ESPECÍFICA
1. Caracterize urgência e emergência pela Lei 9.656/1998, art. 35-C: emergência envolve risco imediato de vida ou lesões irreparáveis caracterizado pelo assistente; urgência legal refere-se a acidentes pessoais ou complicações gestacionais. Não substitua por qualquer ocorrência imprevista. Examine a Resolução CONSU 13/1998 e sucessoras quando pertinentes à segmentação/carência, sem transplantar limite de horas ou dispensa de cobertura sem pesquisa atual.
2. O art. 12, VI, assegura reembolso, nos limites das obrigações contratuais e da relação de preços do produto, quando urgência/emergência inviabiliza a utilização da rede, em até trinta dias após documentação adequada. Não presuma que urgência isolada concede livre escolha e reembolso integral ilimitado.
3. Distintamente, examine a garantia de atendimento da RN 566/2022, arts. 4º a 6º e 10, com retificações/alterações e regiões atuais (RN 665/2026). Descumprimento da garantia, falta ou omissão em indicar rede apta pode fundamentar custeio/reembolso integral, nas condições do caso. Enfrente os parágrafos do art. 10, livre escolha/coparticipação e jurisprudência atual, sem ignorar decisões com enquadramento de tabela. Não use a RN 259/2011 revogada como norma atual, nem cite art. 22 inexistente na RN 566.
4. Separe escolha voluntária de médico/hospital preferido, indisponibilidade real, urgência que impede autorização prévia e continuidade após cessar a emergência. Documente tentativas quando possíveis, mas não transforme consulta prévia incompatível com o risco em requisito absoluto. Serviço de maior preço não se torna integralmente devido só pelo desembolso; por outro lado, a operadora não pode usar tabela sem demonstrar o regime e cálculo pertinentes. CBHPM/AMB não são tabelas legais universais de todo contrato. Não invente um serviço 'SCTV' da ANS ou certificado automático de rede insuficiente.
5. Prove pagamento, pertinência dos itens e nexo, ou diferencie pedido de custeio/pagamento direto da pretensão de reembolso. Para o prazo prescricional do reembolso contratualmente devido, examine CC, art. 205, e AgInt no AgInt no REsp 1.856.896/SP, DJe 16/03/2023, que aplica dez anos; não confunda com repetição de indébito por cláusula de reajuste ou prazo anual de seguro genérico. Qualifique causa e termo inicial, suspensão/interrupção e legislação temporal antes de concluir tempestividade.

REGRAS COMUNS DA ANÁLISE
- Identifique contratação individual/familiar, coletiva empresarial/por adesão, autogestão, data e adaptação do contrato, segmentação, abrangência geográfica, rede, carências/CPT e quem efetivamente nega/cobra. Não aplique automaticamente o CDC à autogestão (Súmula 608/STJ), nem confunda assistência suplementar com dever do SUS.
- Confira o texto e os anexos da RN ANS 465/2021 e alterações vigentes na data do fato, o procedimento exato, a indicação e eventual DUT. Para cobertura excepcional realmente além do Rol, examine os cinco requisitos cumulativos da ADI 7265/STF, julgada em 18/09/2025: prescrição por médico/odontólogo habilitado; inexistência de negativa expressa da ANS ou de pendência de análise em PAR; ausência de alternativa terapêutica adequada no Rol; eficácia e segurança apoiadas em evidências científicas de alto nível/ATS; registro na Anvisa. Aplique a interpretação constitucional do art. 10, § 13, da Lei 9.656/1998, e não apenas a alternativa literal de seus incisos ou os parâmetros de 2022 isolados. Demonstre o prévio pedido e a negativa, mora irrazoável ou omissão; examine a legalidade da não incorporação sem substituir o mérito técnico da ANS; solicite consulta prévia ao NATJUS disponível ou expertise idônea, sem decidir apenas pela prescrição unilateral; em deferimento, requeira ofício à ANS. Confira decisões/efeitos posteriores antes do uso, sem inventar trânsito ou dispensa geral desses requisitos para tutelas urgentes.
- Diferencie resposta da operadora e efetiva realização do tratamento: RN 623/2024, arts. 10 a 16, vigente desde 01/07/2025, exige protocolo, resposta assistencial imediata em urgência/emergência, em regra até cinco dias úteis nos demais casos e até dez dias úteis para PAC/internação eletiva, respeitado prazo menor de atendimento; negativa fundamentada e escrita independentemente de pedido. A realização observa a RN 566/2022, suas retificações e alterações, com rede/região de saúde vigente e eventual transporte/reembolso. Não invente prazo universal de 48 horas, prestador de livre escolha ou reembolso integral em toda hipótese.
- Tutela pelo CPC, art. 300, exige probabilidade, risco documentado, medida executável e exame da reversibilidade: detalhe objeto, continuidade, prazo clinicamente adequado e multa proporcional. Não presuma urgência apenas pelo diagnóstico. Não condicione acesso judicial ao esgotamento da NIP/Ouvidoria; esses canais não são órgãos judicantes.
- Separe custeio futuro, reembolso de despesas efetivamente comprovadas e danos. O Tema 1365/STJ afasta dano moral presumido pela simples negativa: demonstre circunstâncias adicionais e repercussão concreta, sem prometer condenação. O Tema 1467/STJ, consultado em novembro de 2026, está afetado para demora injustificada; confira seu estado e o alcance da suspensão de REsp/AREsp em segunda instância/STJ, sem suspender automaticamente toda demanda de origem ou tratar tese ainda não firmada como julgada.
- Não invente fatos, negativas, registro sanitário, literatura, cláusulas ou precedentes. Diferencie o que os documentos provam do que precisa de diligência, use apenas dados necessários de saúde e peça proteção adequada ao sigilo. Justifique legitimidade, competência, adequação do rito/complexidade da prova e valor da causa (CPC, art. 292); JEC não decorre só do valor. Confira a fonte primária e a vigência antes de citar e declare limites concretos de acesso.
- No que couber ao ato e à sua data, examine a Lei 15.378/2026 (Estatuto dos Direitos do Paciente), publicada e vigente desde 07/04/2026: qualidade/segurança e transferência clinicamente segura (arts. 8º e 9º), participação e informação inclusive cuidados após alta (arts. 11 a 14), segunda opinião e diretivas (arts. 18 e 20), sigilo e acesso ao prontuário com cópia sem ônus/sem justificativa (arts. 15 a 19). Confirme representante habilitado e dados necessários; parentesco não autoriza acesso irrestrito. Compatibilize normas éticas anteriores com a lei, sem impor limitação infralegal automática nem confundir violação, nexo e indenização.

SAÍDA EM SETE SEÇÕES
1. Cronologia e urgência documentada. 2. Contrato/segmentação e possibilidade de rede. 3. Matriz do fundamento de reembolso e contraponto integral/tabela. 4. Cálculo verificável, pagamentos e glosas, sem duplicidade. 5. Pedidos de reembolso e eventual tutela/reparação, individualizados. 6. Provas, prescrição, competência, rito, valor e acessórios. 7. Fontes, riscos e diligências pendentes.

## Dicas

• Guarde notas, comprovantes de pagamento, pedido de reembolso e cálculo da glosa; faturamento ainda não pago exige análise distinta de reembolso.
• Urgência, falha da garantia de rede e livre escolha são fundamentos diferentes. Não prometa integralidade ou tabela em todos os casos.
• Peça demonstração da rede apta e da tabela contratual aplicável, sem exigir tentativa prévia impossível diante de risco concreto.
• A Súmula 609 trata de doença preexistente, não de dano moral. Use Tema 1365 para examinar consequências adicionais da recusa.
• Prescrição do reembolso contratual não se resolve por regra anual de seguro ou pela mera existência de consumo; examine causa e precedente específico.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
