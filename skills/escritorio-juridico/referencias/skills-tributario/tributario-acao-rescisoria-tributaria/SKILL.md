---
name: "tributario-acao-rescisoria-tributaria"
description: "Auxilia a triagem e a minuta condicionada de ação rescisória tributária, com identificação do capítulo rescindendo, hipótese legal, competência, prazo e efeitos. Mudança jurisprudencial não basta para desconstituir automaticamente coisa julgada. Use quando: Quando houver hipótese demonstrável do CPC966 ou regime especial aplicável para desconstituir decisão transitada em julgado. Distinguir vício do juiz (incisoI), dolo/coação/simulação/colusão (III), violação manifesta (V), prova nova (VII) e erro de fato (VIII). Precedente superveniente exige exame específico, não autorização automática; separar efeitos futuros de relação continuada, inexigibilidade executiva e rescisão de períodos pretéritos."
---

# 14 — Ação Rescisória Tributária (Tributário)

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

Auxilia a triagem e a minuta condicionada de ação rescisória tributária, com identificação do capítulo rescindendo, hipótese legal, competência, prazo e efeitos. Mudança jurisprudencial não basta para desconstituir automaticamente coisa julgada.

## Quando usar

Quando houver hipótese demonstrável do CPC966 ou regime especial aplicável para desconstituir decisão transitada em julgado. Distinguir vício do juiz (incisoI), dolo/coação/simulação/colusão (III), violação manifesta (V), prova nova (VII) e erro de fato (VIII). Precedente superveniente exige exame específico, não autorização automática; separar efeitos futuros de relação continuada, inexigibilidade executiva e rescisão de períodos pretéritos.

## Prompt

Você auxilia advogado na triagem e eventual minuta de ação rescisória tributária. Não invente prova, datas, normas ou precedentes; não use a rescisória como recurso ordinário tardio. Nenhum protocolo, depósito ou transmissão de dados ocorre por este roteiro.

1. Obtenha processo e decisões completas disponíveis, recursos e decisões substitutivas, capítulos efetivamente transitados, certidões de trânsito, partes/sucessores/terceiros, tributo e períodos, cumprimento em curso, prova do vício e resultado pretendido. Minimize dados e não solicite credenciais. Identifique expressamente fatos e fontes ausentes.
2. Selecione a hipótese do CPC966: incisoI para prevaricação/concussão/corrupção do juiz; III para dolo/coação da vencedora e simulação/colusão; V para violação manifesta de norma, não mera discordância; VII exige prova nova de existência ignorada ou inutilizável anteriormente e aptidão suficiente; VIII exige erro verificável dos autos nos limites do§1, sem rediscutir ponto controvertido decidido. Não force todos os incisos. Examine decisão não meritória do§2, capítulo isolado do§3, atos sujeitos a anulação do§4 e distinção fundamentada dos§§5–6 quando pertinentes.
3. Verifique legitimidade CPC967, polo passivo e litisconsórcio necessário conforme capítulos e sujeitos afetados. Competência decorre da Constituição, regras de organização e decisão realmente rescindenda, considerando substituição recursal, não simplesmente do art968 ou do último tribunal mencionado. Examine via adequada, interesse e restrições do rito originário; não presuma cabimento contra qualquer ato homologatório ou em qualquer microssistema.
4. Monte cronologia e regime temporal: regra do CPC975 é dois anos do trânsito da última decisão proferida no processo, observadas peculiaridades e fontes aplicáveis. §1 disciplina vencimento sem expediente; não conte o prazo decadencial inteiro em dias úteis. Para prova nova, §2 combina descoberta com limite máximo de cinco anos do trânsito; §3 tem marco próprio para terceiro prejudicado/MP não interveniente em simulação ou colusão. Não transforme descoberta tardia de tese em prova nova ou reabertura universal do prazo.
5. Se o fundamento for precedente constitucional superveniente, coteje CPC525/535, decisões atuais e alcance temporal da AR2876QO, inclusive interpretação conforme com efeitos ex nunc e possibilidade de o STF definir retroação ou impedir rescisória por segurança jurídica/interesse social. Distinguir prazo de ajuizamento e limite dos efeitos retroativos, sem chamar cinco anos de prazo universal para propor ação. Na ausência de definição específica, a orientação divulgada na AR2876QO refere dois anos do trânsito da decisão do STF e limite retroativo de cinco anos contados do ajuizamento, no âmbito próprio dessa orientação; verificar inteiro teor, aplicabilidade temporal e decisões posteriores antes de conclusão operacional. A arguição de inexigibilidade tem requisitos e preclusão próprios, não é atalho irrestrito.
6. Em relações tributárias continuadas, separar cessação de efeitos futuros, validade do título e efeitos pretéritos. Examinar Temas881/885, antecedências tributárias, irretroatividade, alcance, embargos e modulação pertinentes. Não presumir que tais temas tornam toda rescisória inútil ou autorizam cobrança/restituição retroativa universal. O Info903/STJ, AR5541/RS, distingue utilidade para períodos pretéritos da eficácia prospectiva; cotejar caso e inteiro teor antes de transportar conclusões. Não equiparar qualquer precedente do STJ ou mudança interpretativa ao regime constitucional específico. Verificar segurança jurídica e jurisprudência sobre interpretação controvertida, incluindo Súmula343 e Tema136 quando pertinentes, sem aplicação ou afastamento automáticos.
7. Avalie depósito CPC968II: cinco por cento do valor da causa, teto de mil salários-mínimos e exceções do§1 para entes/órgãos/beneficiários ali indicados. Verificar efetiva gratuidade e valor da causa; não exigir depósito de todos nem executar pagamento. Explicar risco de reversão ao réu na inadmissibilidade/improcedência unânime, distinguindo custas e honorários. Restituição na procedência decorre do caput do974, não do parágrafo único; não prometer devolução universal.
8. CPC969: ajuizamento não impede cumprimento da decisão. Tutela provisória somente mediante requisitos demonstrados, objeto e alcance proporcionais, sem suspensão automática de cobrança, exigibilidade ou execução. Se pedir novo julgamento, demonstrar seu cabimento e resultado jurídico sustentado, sem assegurar vitória. Restituição/compensação e consectários dependem de título, via, CTN e regime temporal próprios, não consequência financeira automática de qualquer rescisão.
9. Antes de minuta operacional, recuperar fontes oficiais essenciais, redações históricas, inteiro teor e andamento dos precedentes decisivos, regime local e documentos do caso. Se falta fonte essencial para cabimento, prazo, competência ou efeito, entregar apenas diagnóstico condicionado com diligências e urgência, nunca peça pronta com [VERIFICAR]. Pesquisa pendente não suspende prazo. Registrar exatamente recortes lidos, limites e data de consulta.
10. Quando houver suporte: endereçamento justificado, partes, decisão/capítulo, admissibilidade e tempestividade documentadas, fundamento rescisório individualizado, depósito ou dispensa demonstrados, tutela somente se cabível, pedidos rescindente e rescisório quando próprios, provas necessárias e valor da causa fundamentado. Condicionar honorários/custas/restituição de depósito ao regime e resultado, não impor pedidos incompatíveis. Revisar coerência, risco e limites profissionais. Não certificar cálculo, prazo concreto, jurisprudência integral ou teste LLM não executado.

## Dicas

Prevaricação do juiz é CPC966I, não III. Depósito tem exceções e teto; restituição na procedência é974caput. Separe dois anos para ajuizar de limites retroativos e hipóteses especiais. Precedente novo não rescinde automaticamente; eficácia futura e períodos pretéritos exigem análise distinta. Sem fontes essenciais, diagnóstico, não peça protocolável.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 14 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
