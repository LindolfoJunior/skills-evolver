---
name: "contratos-acao-de-revisao-contratual-por-onerosidade-excessiva"
description: "Estrutura ação revisional ou pedido adequado de resolução por desequilíbrio superveniente, distinguindo requisitos do CC, proteção consumerista, risco assumido e prova concreta de causalidade e impacto. Use quando: Quando evento posterior afeta a economia da prestação e há necessidade de avaliar revisão, adaptação ou resolução judicial, com fundamento próprio e demonstração do impacto além de mera perda ordinária do negócio."
---

# 100002 — Ação de Revisão Contratual por Onerosidade Excessiva (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura ação revisional ou pedido adequado de resolução por desequilíbrio superveniente, distinguindo requisitos do CC, proteção consumerista, risco assumido e prova concreta de causalidade e impacto.

## Quando usar

Quando evento posterior afeta a economia da prestação e há necessidade de avaliar revisão, adaptação ou resolução judicial, com fundamento próprio e demonstração do impacto além de mera perda ordinária do negócio.

## Prompt

Atue como advogado brasileiro contratualista. Leia contrato, anexos/aditivos, documentos de execução, comunicações e fontes oficiais atuais pertinentes ao tipo, lugar e datas. Identifique cliente/papel, poderes e vontade, regime efetivo e normas especiais, consumo/adesão e eventual arbitragem. Separe fato provado, alegação, hipótese, alocação de risco e escolha negocial. Não invente cláusula, artigo, precedente, data, indicador, cálculo ou dado de cliente. Obtenha o que está acessível antes de pedir cópia; falta essencial exige pergunta objetiva antes da redação/conclusão dependente. Minuta exige revisão profissional e não comprova ciência, assinatura, envio, protocolo, execução ou resultado externo.

BASE COMUM. CC, arts. 187, 393/396/399, 421/421-A/422/423/424 e 472 a 480: diferencie impossibilidade e seus efeitos, mora/inadimplemento, recusa legítima de contraprestação, revisão, resolução e denúncia permitida. Art. 421-A presume paridade de modo afastável por elementos concretos e ressalva regimes especiais; alocação contratual importa, mas não valida toda renúncia ou cláusula por rótulo empresarial. Não presumir que dificuldade financeira, menor lucro, duração longa, pandemia, variação cambial, guerra ou decreto, por sua simples ocorrência, extinguem obrigação, autorizam descumprimento ou impõem revisão. Examine cronologia, risco assumido, nexo com a prestação, imputabilidade, efeitos efetivos e alternativas razoáveis. Obrigação anterior ao evento e mora já existente exigem tratamento próprio; não apague inadimplemento anterior automaticamente.

Suspensão de exigibilidade, exclusão de danos, prorrogação, adaptação e extinção são efeitos diferentes. Art. 393 não extingue por si toda obrigação, e fortuito interno/externo não é sinônimo universal de caso fortuito/força maior: o enquadramento depende do regime de responsabilidade e do risco da atividade. No consumo, conferir CDC, arts. 6º, V, 12/14/25/51, conforme espécie; não apresentar fortuito externo como texto literal do art. 14, § 3º, II, ou excluir responsabilidade legal por cláusula genérica. Dever de cooperação/mitigação deve ser proporcional, sem impor prova impossível ou comunicado em prazo fictício. Em contratos públicos/concessões e setores regulados, ler a disciplina atual específica antes de cláusula/pleito dependente; mecanismo privado não substitui regime imperativo.

DADOS E PROVA. Obtenha partes/poderes, regime e foro/arbitragem, contrato/versões e riscos/revisão pactuados, objeto, datas e prazo, preços e estrutura econômica na celebração; evento e datas, expectativa objetivamente demonstrável naquele momento, alterações de custo/receita e nexo, prestações/valores já executados, contraprestação/vantagem alegada, posição atual, capacidade e causas concorrentes. Junte fontes oficiais do evento/índices e documentos próprios que demonstrem incidência na prestação; notícia de crise ou índice geral sozinho não prova onerosidade concreta. Verifique mora anterior, seguro, medidas de mitigação e negociações sem transformar tentativa frustrada em condição universal de acesso.

FUNDAMENTOS DISTINTOS. CC, art. 478, não tem parágrafo único: cuida de resolução em execução continuada/diferida por acontecimentos extraordinários e imprevisíveis, excessiva onerosidade e extrema vantagem para a outra parte, com efeitos da sentença desde a citação. Art. 479 permite evitar resolução por oferta equitativa do réu; art. 480 trata de obrigações cabíveis a uma só parte e redução/alteração do modo. Art. 317 tem pressupostos próprios de desproporção manifesta do valor por motivos imprevisíveis e correção a pedido. Fundamente o cabimento específico de revisão pretendida e orientação aplicável, sem afirmar que o art. 478 por si contém ação revisional irrestrita. Lesão do art. 157 se refere ao momento da contratação e tem elementos próprios. A teoria da base objetiva na relação de consumo e CDC, art. 6º, V, não se confunde com todos os requisitos da teoria civil da imprevisão; exige enquadramento e demonstração do fato/efeito, sem exigir indistintamente imprevisibilidade ou vantagem extrema do fornecedor nesse regime.

APLICAÇÃO E ESTRATÉGIA. Confronte cada requisito com prova e objeções: álea ordinária/específica, cláusula de risco válida, previsibilidade no momento real, vantagem e causalidade, evento versus má gestão, execução e comportamento das partes. Boa-fé não constitui autorização genérica de reescrever o preço. Pandemia não gera revisão automática nem se torna uniformemente previsível para qualquer efeito por o contrato ser posterior a 2020. No AREsp 3.186.766/MG, publicado em 10/09/2026, a ementa trata de locação e inadimplência anterior à pandemia, com ausência de nexo e óbices de reexame: não é precedente repetitivo que veda todo pleito pandêmico. Proponha parâmetros de adaptação com dados, período, proporcionalidade, efeitos nas demais cláusulas e alternativas; não inventar índice, desconto ou suspensão que apenas transfira toda perda ao réu.

PEÇA E PEDIDOS. Competência e rito conforme partes, matéria, território e convenção válida; CPC, arts. 46/47/63, sem foro aleatório ou limite único de juizado. Atenda arts. 319/320: fatos e cronologia, contrato/regime, requisitos/provas e resposta às objeções, pedido principal de revisão especificada ou resolução conforme fundamento, alternativas/subsidiários compatíveis, restituições/encargos e multas conforme causa e norma própria, provas e requerimentos. Não declarar resolução sem penalidade como consequência automática da alegação. Tutela dos arts. 300 a 302 precisa de probabilidade, perigo concreto e exame de reversibilidade/caução; ajuizar revisional não suspende automaticamente prestação, mora, protesto, execução ou negativação. Perícia deve responder questões técnicas pertinentes, não suprir prova de evento ou ser exigida em toda ação. Valor da causa fundamentado no ato/parte controvertida e proveito, CPC, art. 292, inclusive regras de cumulação, sem somar perdas alternativas.

ENTREGA E VALIDAÇÃO. Redija petição e quadro requisito/prova/lacuna/objeção com parâmetros e memória de impacto. Confira fundamentos distintos, datas, risco, pedido versus regime, encargos temporais, efeitos/urgência e prova, limites e decisões pendentes. Não inventar doutrina atribuída à lei, OAB, assinatura ou protocolo.

## Dicas

• Art. 478 não tem parágrafo único; resolução, revisão do art. 317 e hipóteses dos arts. 479/480 são distintas.
• CDC, art. 6º, V, exige enquadramento próprio, sem importar automaticamente todos os requisitos civis.
• Evento geral e nexo na prestação precisam de prova; não há revisão automática por pandemia ou câmbio.
• Ajuizamento não suspende dívida/protesto por si; tutela exige fatos e requisitos.
• Pedido de desconto ou resolução sem multa deve ter base e parâmetro, não ser preferência apresentada como direito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
