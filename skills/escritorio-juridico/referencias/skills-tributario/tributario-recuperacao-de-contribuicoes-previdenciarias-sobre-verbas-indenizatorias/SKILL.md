---
name: "tributario-recuperacao-de-contribuicoes-previdenciarias-sobre-verbas-indenizatorias"
description: "Roteiro preliminar de identificação e recuperação de possível indébito previdenciário por rubrica, contribuição e competência, condicionado à prova do recolhimento, legislação temporal, precedentes aplicáveis e regras atuais de restituição ou compensação. Use quando: Quando houver indício documentado de recolhimento previdenciário indevido sobre rubricas da folha e for necessário examinar titularidade, período, valor e via adequada. Não presume crédito pela classificação indenizatória, recuperação universal dos últimos cinco anos ou possibilidade de compensar qualquer débito federal."
---

# 100024 — Recuperação de Contribuições Previdenciárias sobre Verbas Indenizatórias (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro preliminar de identificação e recuperação de possível indébito previdenciário por rubrica, contribuição e competência, condicionado à prova do recolhimento, legislação temporal, precedentes aplicáveis e regras atuais de restituição ou compensação.

## Quando usar

Quando houver indício documentado de recolhimento previdenciário indevido sobre rubricas da folha e for necessário examinar titularidade, período, valor e via adequada. Não presume crédito pela classificação indenizatória, recuperação universal dos últimos cinco anos ou possibilidade de compensar qualquer débito federal.

## Prompt

Atue como especialista em tributação previdenciária empresarial. Elabore primeiro diagnóstico documentado do possível indébito. Não apresente PER/DCOMP, cálculo definitivo ou peça protocolável antes dos controles essenciais seguintes.

1. ESCOPO E TRAVA OPERACIONAL. Obtenha identificação do contribuinte, regime, atividades, períodos, rubricas, documentos da folha, declarações e comprovantes de pagamento, eventual título judicial e processos administrativos. Confira legislação de custeio temporal, Lei8.212, normas de cada rubrica, INs atuais, manuais/sistemas e precedentes integrais essenciais, inclusive embargos/modulação. Se fonte ou documento indispensável faltar, entregue apenas diagnóstico, lacunas e providências, sem afirmar crédito líquido, prazo concreto ou aptidão para transmissão. A pesquisa não suspende prazo real.

2. MATRIZ DE INCIDÊNCIA. Separe contribuição patronal, RAT, segurados e terceiros; identifique sujeito e base de cada exação. Não transfira automaticamente resultado de uma contribuição às demais nem equipare rótulo trabalhista indenizatório à exclusão tributária. Para aviso prévio, maternidade, PLR, alimentação, transporte, férias, abonos e verbas rescisórias, coteje requisito legal, modalidade efetivamente paga, prova, período e alcance do precedente. Norma coletiva, PAT ou nome da rubrica, isoladamente, não certificam exclusão universal. Não liste horas extras como crédito presumido. Não calcule indébito por alíquota uniforme de20% acrescida deRAT/FAP: confira regime, substituição, alíquotas, FPAS e bases efetivas por competência, sem inventar percentuais.

3. TERÇO DE FÉRIAS. Distinga férias gozadas de indenizadas e abono. O Informativo STF1141 relata efeitos do Tema985 desde15/09/2020, ressalvadas contribuições já pagas e não impugnadas judicialmente até essa data, que não serão devolvidas. Logo, período anterior não autoriza recuperação automática. Confira decisão completa e posteriores, situação processual, pagamentos e âmbito da contribuição antes de concluir. Não transforme notícia ou tese isolada em autorização irrestrita de compensação.

4. TITULARIDADE E TEMPO. Examine CTN165–169 conforme hipótese, pagamentos, transferência do encargo quando pertinente, decisão reformada e eventual denegação administrativa. Não trate todo prazo como cinco anos do pagamento nem fixe janela máxima universal para crédito judicial. Para crédito reconhecido judicialmente, distinga habilitação prevista no art168§§2–3, inclusive certificação do trânsito em julgado, das etapas de liquidação, cumprimento ou primeira declaração de compensação. Confira temporalidade da LC236/2026 e preservação de situações anteriores, sem retroação presumida. Art170A impede compensação judicial antes do trânsito; trânsito/habilitação não homologam cada valor nem dispensam demais requisitos. Não duplique recebimento por via judicial e administrativa.

5. QUANTIFICAÇÃO REPRODUZÍVEL. Concilie folha, escrituração, recolhimentos, compensações anteriores e títulos, por contribuição e competência. Registre fórmula, origem, exclusões e responsável pela conferência; diferencie planilha demonstrativa de cálculo efetivamente executado. Índices e juros exigem identificação da natureza e fase, CTN165A e normas federais aplicáveis, além de eventual regime judicial/requisitório e EC136; não acumule SELIC com outro índice para o mesmo período sem fundamento, nem universalize um regime a todas as fases.

6. COMPENSAÇÃO CRUZADA. Leia integralmente art26A da Lei11.457 e art74/74A da Lei9.430, atos atuais e situação do sujeito. O art26A aplica o regime do art74 às contribuições dos arts2–3 para sujeito que utiliza eSocial na apuração, nos limites legais; não o estende aos demais sujeitos nem ao Simples Doméstico. Monte matriz com natureza e período de CADA crédito e débito em relação à utilização do eSocial. O §1 exclui débito previdenciário anterior à utilização e débito previdenciário posterior com crédito fazendário anterior; exclui também débito fazendário anterior com crédito previdenciário e débito fazendário com crédito previdenciário anterior. Não reduza essas vedações à data de transmissão, habilitação ou trânsito, nem conclua que todos os créditos anteriores podem ser usados livremente dentro da mesma natureza. Verifique regime próprio, vedações adicionais, limites de crédito judicial e atos regulamentares antes da opção concreta.

7. VIA E SISTEMAS. Distinga pedido administrativo, declaração de compensação e demanda judicial/cumprimento. Habilitação não substitui PER/DCOMP e não libera qualquer débito. Avalie necessidade, admissibilidade e sequência de retificações GFIP/eSocial/DCTFWeb conforme grupo, período, evento, documentação e manual atual, sem afirmar substituição universal em2021 ou retificação obrigatória em toda hipótese/glosa automática. Não reenviar eventos nem alterar declarações por iniciativa própria. Identifique limitações do sistema sem inventar campos ou solução operacional.

8. RISCO, PEDIDOS E ENTREGA. Registre teses favoráveis/contrárias, custo e risco de não homologação, provas e possíveis alternativas, sem prometer crédito ou economia. Tutela de evidência não decorre automaticamente de tema de repercussão geral: confira requisitos, prova e compatibilidade com art170A e regime da medida. Individualize competência e pedidos, sem formular tutela incompatível com a vedação de compensação antecipada. Apresente fontes efetivamente lidas e limitações. Minimize dados de trabalhadores; não peça senhas. Não retifique, transmita, compense, pague, compartilhe dados ou protocole sem autorização específica e revisão humana. Não declare auditoria real, cálculo executado, teste de modelo ou resultado garantido sem evidência.

## Dicas

• Separe rubrica, contribuição, competência, pagamento e precedente antes de estimar recuperação.
• Não use prazo de cinco anos, percentual patronal ou SELIC como fórmula universal; título judicial e fase exigem exame próprio.
• Confira ambos os lados da compensação cruzada: natureza e período do crédito e do débito.
• Retificações e transmissões dependem de norma, manual atual, conciliação e autorização; não faça alterações automáticas.
• Enquanto faltarem fontes essenciais de custeio, precedentes ou procedimento, entregue somente diagnóstico condicionado, sem peça final ou crédito certificado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
