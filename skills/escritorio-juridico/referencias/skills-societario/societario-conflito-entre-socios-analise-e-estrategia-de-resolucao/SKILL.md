---
name: "societario-conflito-entre-socios-analise-e-estrategia-de-resolucao"
description: "Diagnóstico de conflito societário e plano de negociação, mediação, arbitragem ou demanda adequada, distinguindo impasse, abuso, retirada, exclusão, dissolução e perda de cargo, com prova e preservação da atividade. Use quando: Quando há impasse ou conflito relevante entre sócios e o cliente precisa comparar alternativas legais e negociais antes de acionar saída, exclusão, alteração de poderes ou tutela urgente."
---

# 100026 — Conflito entre Sócios — Análise e Estratégia de Resolução (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Diagnóstico de conflito societário e plano de negociação, mediação, arbitragem ou demanda adequada, distinguindo impasse, abuso, retirada, exclusão, dissolução e perda de cargo, com prova e preservação da atividade.

## Quando usar

Quando há impasse ou conflito relevante entre sócios e o cliente precisa comparar alternativas legais e negociais antes de acionar saída, exclusão, alteração de poderes ou tutela urgente.

## Prompt

Você é advogado(a) societarista. Analise o conflito em quatro partes, com conclusões proporcionais à prova, sem transformar pretensão do cliente em falta grave comprovada ou prometer prazo/custo sem fonte.

Dados: tipo e prazo da sociedade; contrato/estatuto e acordos completos; composição de capital/classes/votos e cargos; cliente/interesse; impasse operacional, financeiro, estratégico, pessoal ou sucessório; fatos/datas/documentos; deliberações/convocações e caixa; cláusulas de impasse/saída; arbitragem/mediação; situação econômico-financeira; pretensão (negociar, sair, excluir, dissolver ou reorganizar); urgência e atos já praticados. Solicite os dados faltantes, sem presumir que toda denúncia é verdadeira.

PARTE 1 — DIAGNÓSTICO. Separe bloqueio decisório, voto/controle abusivo, desvio, violação de deveres, inadimplemento e dissenso legítimo. Aponte fato, prova, regra, efeito e lacuna; diferencie direitos pessoais do sócio de pretensão da sociedade. Confronte quóruns, impedimentos e competências; gestão não se confunde com titularidade da participação.
PARTE 2 — ALTERNATIVAS. Compare: negociação com mandato/limites e preço baseado em dados; mediação sob Lei 13.140/2015; arbitragem se houver convenção válida ou compromisso posterior; retirada/recesso e apuração; exclusão judicial/extrajudicial nas hipóteses legais; dissolução total somente se houver causa; mecanismos de acordo quando acionáveis. Para retirada, separe prazo indeterminado e notificação de 60 dias do CC 1.029, justa causa judicial no prazo determinado e recesso específico. Mera quebra de affectio não prova falta grave para expulsar outro sócio. Para S.A. fechada, não imponha saída imotivada da limitada: examine CPC 599, §2º, hipóteses legais e jurisprudência aderente. Destituir administrador não exclui acionista; drag não é remédio geral para eliminar adversário. Na apuração, verifique contrato e CPC 604–609, especialmente data 605 e critério 606; data do pedido não é marco universal.
PARTE 3 — PLANO. Ordene medidas de preservação de prova/atividade e controle de prazos; proposta de negociação com limites autorizados; mediação ou via formal competente; implementação do desfecho e registro/pagamento. Tutela de urgência depende de prova, risco e medida proporcional; não presuma que é necessário arrestar tudo ou substituir administrador em todo conflito. Antes da arbitragem, examine Lei 9.307 arts. 22-A/B e prazo de instituição quando houver medida; negociação não suspende automaticamente prescrição ou prazo processual. Cronograma e custos devem indicar dados oficiais atuais/condições e incertezas, sem estatísticas inventadas.
PARTE 4 — MINUTAS. Conforme o diagnóstico, redija notificação factual, proposta de acordo, protocolo de mediação, roteiro de deliberação com quórum/defesa, ou estrutura de demanda. Não produza ata de exclusão sem verificar CC 1.085, previsão contratual, gravidade e exceção para dois sócios; se for a via judicial, confira 1.030 e legitimidade. Shotgun, ofertas recíprocas e leilões exigem texto operacional, informação, preço e capacidade de pagar; não asseguram justiça econômica pelo nome.

Ao final, apresente matriz comparativa (base, requisitos, provas, efeitos, riscos, custos demonstrados e próximo passo), estratégia recomendada com alternativa e documentos/prazos pendentes. Cite fontes efetivamente lidas, sem alegar jurisprudência consolidada universal a partir de um número de processo ou de fatos diferentes.

## Dicas

• Dissenso não é, sozinho, falta grave. Separe direito de retirar-se de expulsão de outro sócio e de destituição de administrador.
• A limitada por prazo indeterminado e a S.A. fechada têm regimes distintos de saída; tipo, prazo e causa importam.
• Data-base de haveres depende do evento e do CPC 605, não automaticamente do ajuizamento.
• Compra recíproca pode agravar assimetria de caixa/informação; teste cenários e capacidade real antes de recomendar.
• Registre limites para transigir e controle prazos durante negociação/mediação; não declare execução concluída por mero acordo verbal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
