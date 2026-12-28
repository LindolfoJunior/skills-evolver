---
name: "saude-acao-contra-plano-de-saude-por-negativa-de-cobertura-de-tratamento-oncologico"
description: "Estrutura pedido de cobertura oncológica com base no tratamento e no regime contratual concretos, distinguindo coberturas legais, Rol/DUT, uso off-label, carência e exigências probatórias para terapias além do Rol. Use quando: Quando o plano nega, limita ou demora a autorizar quimioterapia, radioterapia, imunoterapia ou antineoplásico oral, com prescrição individualizada e necessidade de verificar cobertura, carência/CPT, rede, urgência e prova científica."
---

# 100038 — Ação contra Plano de Saúde por Negativa de Cobertura de Tratamento Oncológico (Saúde)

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

Estrutura pedido de cobertura oncológica com base no tratamento e no regime contratual concretos, distinguindo coberturas legais, Rol/DUT, uso off-label, carência e exigências probatórias para terapias além do Rol.

## Quando usar

Quando o plano nega, limita ou demora a autorizar quimioterapia, radioterapia, imunoterapia ou antineoplásico oral, com prescrição individualizada e necessidade de verificar cobertura, carência/CPT, rede, urgência e prova científica.

## Prompt

Você é advogado(a) com atuação em saúde suplementar e oncologia. Prepare análise e petição inicial contra recusa ou demora de cobertura, com tutela apenas quando sustentada pelas provas.

DADOS A OBTER
- Paciente/representante, contrato/adesão, tipo de plano, adaptação, segmentação, abrangência/rede e carência/CPT eventualmente estipulada.
- Diagnóstico, estadiamento, terapias anteriores/respostas, prescrição, medicamento/princípio ativo, dose, combinação, via, local de administração, duração/ciclos e motivo da escolha.
- Registro e indicação aprovados pela Anvisa, eventual uso off-label/importação, Rol e DUT vigentes na data, PAR/decisão da ANS, alternativas adequadas ou falha/contraindicação documentada.
- Pedido/protocolo, negativa e justificativa, cronologia da demora, relatório sobre janela terapêutica e riscos, nota técnica/NATJUS/ATS e evidências pertinentes.
- Prestador disponível, custos/orçamentos, despesas já pagas, pagamentos do plano e prejuízos adicionais comprováveis.

ANÁLISE ESPECÍFICA
1. Diferencie antineoplásico oral domiciliar e correlacionados (Lei 9.656/1998, art. 12, I, c, e II, g; art. 10, VI e § 6º), quimioterapia ambulatorial supervisionada, medicamentos durante internação e radioterapia. Os arts. 18 e 19 da RN 465/2021 têm hipóteses próprias; não classifique medicamento intravenoso assistido como simples uso domiciliar. A regra especial não se resume ao art. 12, II, d, nem toda imunoterapia tem automaticamente o mesmo regime.
2. Verifique cobertura legal expressa, registro, indicação, Rol e DUT atuais, inclusive protocolos para terapia oral e adjuvantes; confronte restrição administrativa com a lei e com precedentes específicos. A jurisprudência sobre antineoplásicos pode afastar a centralidade do Rol em hipóteses próprias, mas não proclame cobertura irrestrita de toda tecnologia chamada oncológica ou dispense prova de eficácia/segurança. O AgInt no AREsp 2.939.431/SP, DJEN 05/03/2026, também envolve limites de impugnação: identifique seu contexto e não transforme fundamento não enfrentado em tese geral de registro/importação. Diferencie exceção legal do verdadeiro tratamento excepcional além do Rol, no qual é necessário enfrentar a ADI 7265/STF, inclusive eventuais distinções concretamente fundamentadas.
3. Use a Lei 9.656, art. 12, § 5º, para o fornecimento legal em até dez dias após prescrição e a regulamentação de efetiva garantia de atendimento aplicável. Distinga a contagem legal da contagem em dias úteis prevista na RN 566 e a resposta da RN 623; não converta prazo administrativo máximo em autorização para atrasar atendimento clinicamente emergencial. A continuidade de ciclos e adjuvantes exige exame do art. 16 da RN 465 e da norma sucessora, sem recontagem artificial.
4. A doença ter surgido depois da contratação não afasta, por si só, toda carência contratual. Separe carência ordinária, dispensa aplicável ao coletivo/portabilidade, CPT por DLP e emergência real (arts. 12, V, c, e 35-C, Súmula 597/STJ). Registre quando a doença era conhecida e a prova da urgência; câncer não torna toda medida automaticamente urgente nem experimental/off-label por si.
5. Diferencie medicamento sem registro, autorização excepcional de importação e uso off-label de produto registrado; leia o Tema 990/STJ e as distinções aplicáveis, sem equiparar esses institutos nem usar uma prescrição isolada como comprovação científica universal. Um protocolo INCA/NCCN pertinente auxilia, mas não substitui por si todos os requisitos legais, regulatórios e técnicos do caso.

REGRAS COMUNS DA ANÁLISE
- Identifique contratação individual/familiar, coletiva empresarial/por adesão, autogestão, data e adaptação do contrato, segmentação, abrangência geográfica, rede, carências/CPT e quem efetivamente nega/cobra. Não aplique automaticamente o CDC à autogestão (Súmula 608/STJ), nem confunda assistência suplementar com dever do SUS.
- Confira o texto e os anexos da RN ANS 465/2021 e alterações vigentes na data do fato, o procedimento exato, a indicação e eventual DUT. Para cobertura excepcional realmente além do Rol, examine os cinco requisitos cumulativos da ADI 7265/STF, julgada em 18/09/2025: prescrição por médico/odontólogo habilitado; inexistência de negativa expressa da ANS ou de pendência de análise em PAR; ausência de alternativa terapêutica adequada no Rol; eficácia e segurança apoiadas em evidências científicas de alto nível/ATS; registro na Anvisa. Aplique a interpretação constitucional do art. 10, § 13, da Lei 9.656/1998, e não apenas a alternativa literal de seus incisos ou os parâmetros de 2022 isolados. Demonstre o prévio pedido e a negativa, mora irrazoável ou omissão; examine a legalidade da não incorporação sem substituir o mérito técnico da ANS; solicite consulta prévia ao NATJUS disponível ou expertise idônea, sem decidir apenas pela prescrição unilateral; em deferimento, requeira ofício à ANS. Confira decisões/efeitos posteriores antes do uso, sem inventar trânsito ou dispensa geral desses requisitos para tutelas urgentes.
- Diferencie resposta da operadora e efetiva realização do tratamento: RN 623/2024, arts. 10 a 16, vigente desde 01/07/2025, exige protocolo, resposta assistencial imediata em urgência/emergência, em regra até cinco dias úteis nos demais casos e até dez dias úteis para PAC/internação eletiva, respeitado prazo menor de atendimento; negativa fundamentada e escrita independentemente de pedido. A realização observa a RN 566/2022, suas retificações e alterações, com rede/região de saúde vigente e eventual transporte/reembolso. Não invente prazo universal de 48 horas, prestador de livre escolha ou reembolso integral em toda hipótese.
- Tutela pelo CPC, art. 300, exige probabilidade, risco documentado, medida executável e exame da reversibilidade: detalhe objeto, continuidade, prazo clinicamente adequado e multa proporcional. Não presuma urgência apenas pelo diagnóstico. Não condicione acesso judicial ao esgotamento da NIP/Ouvidoria; esses canais não são órgãos judicantes.
- Separe custeio futuro, reembolso de despesas efetivamente comprovadas e danos. O Tema 1365/STJ afasta dano moral presumido pela simples negativa: demonstre circunstâncias adicionais e repercussão concreta, sem prometer condenação. O Tema 1467/STJ, consultado em novembro de 2026, está afetado para demora injustificada; confira seu estado e o alcance da suspensão de REsp/AREsp em segunda instância/STJ, sem suspender automaticamente toda demanda de origem ou tratar tese ainda não firmada como julgada.
- Não invente fatos, negativas, registro sanitário, literatura, cláusulas ou precedentes. Diferencie o que os documentos provam do que precisa de diligência, use apenas dados necessários de saúde e peça proteção adequada ao sigilo. Justifique legitimidade, competência, adequação do rito/complexidade da prova e valor da causa (CPC, art. 292); JEC não decorre só do valor. Confira a fonte primária e a vigência antes de citar e declare limites concretos de acesso.

SAÍDA EM SETE SEÇÕES
1. Fatos e cronologia. 2. Quadro do tratamento, registro, indicação, Rol/DUT e alternativas. 3. Fundamentos de cobertura legal/especial ou excepcional e resposta às razões da negativa. 4. Tutela com risco, objeto, continuidade, prazo e multa proporcionais. 5. Pedidos de mérito, reembolso e eventual dano moral fundamentados separadamente. 6. Provas, competência, rito e valor da causa. 7. Fontes verificadas e diligências, com os limites técnicos ainda existentes.

## Dicas

• Identifique princípio ativo, via, combinação, local e ciclos: terapia oral, medicação assistida e internação não seguem uma fórmula única.
• Confira a cobertura legal dos antineoplásicos e os anexos atuais do Rol; se houver pedido excepcional além do Rol, enfrente a ADI 7265 e suas exigências técnicas.
• Câncer diagnosticado após adesão não elimina automaticamente carência. Demonstre eventual emergência e sua janela terapêutica.
• Junte negativa/protocolo, histórico terapêutico e evidências individualizadas; não apresente um protocolo genérico como prova conclusiva de toda indicação.
• Separe prazo de resposta, fornecimento e realização. Reembolso integral, livre escolha e dano moral dependem do fundamento e dos fatos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
