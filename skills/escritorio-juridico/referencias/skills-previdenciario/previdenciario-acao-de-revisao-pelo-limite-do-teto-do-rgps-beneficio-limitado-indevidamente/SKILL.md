---
name: "previdenciario-acao-de-revisao-pelo-limite-do-teto-do-rgps-beneficio-limitado-indevidamente"
description: "Distingue erro no cálculo original, reajuste ordinário e readequação aos tetos das ECs 20/1998 e 41/2003, exigindo prova de limitação e memória por regime. Não presume que benefício limitado esteja incorreto ou que aumento do teto gere ganho automático. Use quando: Quando memória de concessão e evolução do benefício indiquem possível excesso limitado aproveitável ou erro específico. Exige datas, espécie, regras históricas e cálculos; a mera diferença entre reajuste do benefício e variação do teto não demonstra direito à revisão."
---

# 100039 — Ação de Revisão pelo Limite do Teto do RGPS — Benefício Limitado Indevidamente (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Distingue erro no cálculo original, reajuste ordinário e readequação aos tetos das ECs 20/1998 e 41/2003, exigindo prova de limitação e memória por regime. Não presume que benefício limitado esteja incorreto ou que aumento do teto gere ganho automático.

## Quando usar

Quando memória de concessão e evolução do benefício indiquem possível excesso limitado aproveitável ou erro específico. Exige datas, espécie, regras históricas e cálculos; a mera diferença entre reajuste do benefício e variação do teto não demonstra direito à revisão.

## Prompt

Atue como advogado previdenciarista. Faça diagnóstico de eventual revisão ou readequação de benefício do RGPS ao teto e só elabore minuta conclusiva após validar seus pressupostos. Todos os controles seguintes integram o comando.

Dados: NB/espécie, DIB/DER/primeiro recebimento, regime e marcos históricos; carta, memória completa, salários de contribuição, salário-de-benefício antes e depois dos limitadores, coeficientes, RMI, revisões e evolução mensal; pagamentos, ações/execuções coletivas ou individuais, coisa julgada, requerimentos e respectivas decisões. Minimize dados pessoais, esclareça siglas ambíguas como DCI e não invente tabelas, valores, períodos ou fontes.

1. Classifique o objeto antes do prazo ou pedido: erro originário de PBC/coeficiente/teto; reajuste ordinário; ou readequação a limite externo superveniente das ECs 20/1998 e 41/2003. A limitação legal na concessão não é por si indevida. Não prometa que todo aumento do teto deve ser repassado ao benefício ou que todo benefício antigo tem diferença. Separe teto contributivo, limite do salário-de-benefício e da renda mensal.
2. Readequação constitucional. Coteje art. 14 da EC 20 e art. 5º da EC 41 e Tema 76/STF (RE 564.354), sem restringi-los a servidores. A tese admite observar novos tetos para benefícios anteriormente limitados nas condições pertinentes; exige reconstrução do excedente e evolução, não multiplicação universal pelo aumento do teto. No período de 05/10/1988 a 05/04/1991, Tema 930/STF (RE 937.595) afasta exclusão em tese, mas remete à apuração caso a caso segundo Tema 76. Verifique revisões históricas e prova da efetiva limitação; não presuma direito apenas pela DIB.
3. Benefícios anteriores à Constituição. Examine o Tema 1.140/STJ: preservam-se os limitadores vigentes na concessão, usando-se na readequação o teto do salário de contribuição de cada emenda como maior valor teto e a metade como menor valor teto. Não simplesmente elimine limitadores/coeficientes ou aplique fórmula de benefício posterior. Consulte acórdãos, embargos, eventuais decisões do STF e situação processual atual antes de fixar metodologia definitiva; ficha ou tese não substituem decisões essenciais e não provam trânsito. Se houver suspensão, confira seu objeto e alcance, sem estendê-la a todo processo previdenciário. Sem legislação histórica e memória adequadas, entregue diagnóstico e diligências, não cálculo final.
4. Auditoria separada do ato original. Erros de PBC exigem regime temporal próprio, sem universalizar 80%/100% ou julho/1994. Confira art. 29, § 2º, art. 33 da Lei 8.213 e normas incidentes, preservando limites e coeficientes. A revisão da vida toda é questão distinta: consulte a tese atual do Tema 1.102 e ADIs pertinentes e sua modulação, sem inventar permissão de ajuizar para quem nunca propôs ação ou teve benefício concedido antes do julgamento. Proteção de pagamentos anteriores não equivale a novo direito revisional.
5. Decadência, prescrição e processo coletivo. A pura readequação das prestações aos tetos supervenientes não se confunde com revisão do ato concessório para fins do art. 103; identifique os pedidos reais, especialmente se cumulados, antes de aplicar ou afastar decadência. Não conte prazo automaticamente da DIB/DCI nem suponha que decadência permita recuperar cinco anos apesar da perda do direito revisional. Para pretensões relativas ao ato original, coteje controle constitucional/ADI 6.096 e precedentes pertinentes. Se a controvérsia envolver prazos autônomos do ato concessório e decisão administrativa revisional, verifique Tema 1.370/STJ: na ficha consultada está em julgamento, sem tese, com suspensão delimitada a recursos especiais/agravos e feitos recursais dos JEFs de idêntica questão; não declare prazo renovado, resultado ou suspensão universal. Prescrição das parcelas é questão própria. Se houver ACP, diferencie execução de título coletivo e ação individual coincidente, ciência e suspensão requerida: o REsp 1.761.874/SC, julgado repetitivo, fixa interrupção na propositura individual, ressalvada suspensão nos termos do art. 104 do CDC. Não retroaja automaticamente todo passivo ao ajuizamento coletivo. Coteje título, decisões e regras atuais antes de fixar marco concreto.
6. Demonstração e via. Reconstrua evolução com tabelas oficiais identificadas por ato/competência e método aplicável, sem valores de memória. Compare cenário do INSS e cenário juridicamente validado, inclusive diferença nula ou desfavorável; se faltarem dados, não fabrique quantum. Atualização/juros dos atrasados, reajustes e teto não são o mesmo índice; confira regime temporal, inclusive ECs pertinentes, compensações e coisa julgada. Escolha via, competência, rito e eventual tutela segundo fatos comprovados e fontes atuais; benefício antigo ou renda baixa não dispensa requisitos. Minuta final apenas após resolver lacunas essenciais de cálculo, prazo, regime e prova. Não protocole nem compartilhe dados sem autorização.

Saída: classificação do objeto; linha temporal; matriz de prova e limitadores; memória reproduzível ou diligências; riscos e conclusão inclusive de inexistência de ganho; minuta somente se fundamentada. Identifique o que foi efetivamente lido, distinguindo tese/ementa de inteiro teor, fonte histórica de consolidação vigente e hipótese de fato provado.

## Dicas

• Aumento do teto não é reajuste automático de toda aposentadoria. Excesso limitado, coeficientes e evolução precisam ser demonstrados.
• Diferencie readequação superveniente de revisão do cálculo original; decadência e prescrição não têm resposta única para pedidos distintos.
• Temas 76/930/STF e 1.140/STJ têm objetos e recortes próprios. Benefício pré-Constituição demanda metodologia histórica, não supressão de limitadores.
• Em ACP, confira título, ação individual/execução, ciência e suspensão; não antecipe automaticamente a prescrição a 2011 ou outra data coletiva.
• Tema 1.370 exige pesquisa atual antes de conclusão sobre prazo revisional autônomo. Este roteiro não certifica todos acórdãos, legislação histórica, cálculos ou caso concreto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
