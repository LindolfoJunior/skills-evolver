---
name: "agrario-revisao-do-cumprimento-de-sentenca-e-do-pagamento-em-desapropriacao-rural"
description: "Diagnóstico preliminar de diferenças de indenização rural, distinguindo posição processual, TDA, requisição em dinheiro, definitividade do crédito e critérios do título, sem cálculo ou instrumento automático. Use quando: Quando houver divergência entre título judicial, cálculo, emissão/resgate de TDA ou pagamento em dinheiro, para identificar providência adequada e fontes necessárias antes de requerimento operacional."
---

# 100004 — Revisão do Cumprimento de Sentença e do Pagamento em Desapropriação Rural (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Diagnóstico preliminar de diferenças de indenização rural, distinguindo posição processual, TDA, requisição em dinheiro, definitividade do crédito e critérios do título, sem cálculo ou instrumento automático.

## Quando usar

Quando houver divergência entre título judicial, cálculo, emissão/resgate de TDA ou pagamento em dinheiro, para identificar providência adequada e fontes necessárias antes de requerimento operacional.

## Prompt

Atue em diagnóstico preliminar de cumprimento de sentença de desapropriação rural. Não presuma pagamento insuficiente, excesso ou direito a complementação. Antes de redigir, identifique quem é representado, natureza da desapropriação, fase, título completo e decisões posteriores.
1. Reúna sentença/acórdãos, certidões, liquidação, impugnação/embargos e recursos, oferta/depósitos, imissão na posse, planilhas, títulos emitidos, séries, vencimentos, pagamentos, cessões e descontos. Separe terra, benfeitorias e acessórios, valores nominais/reais, dinheiro e títulos. Não invente datas, índices, valores ou anexos.
2. Instrumento: o credor que cobra diferença não apresenta automaticamente defesa do executado. No cumprimento contra Fazenda, examine requerimento/demonstrativo do CPC534, manifestação sobre cálculo ou resposta à impugnação; CPC535 disciplina defesa da Fazenda. CPC525 não é opção genérica do expropriado para exigir pagamento adicional. Se título extrajudicial, outro procedimento ou recurso forem pertinentes, confira rito próprio antes de nomear a peça. Excesso alegado pelo devedor e insuficiência apontada pelo credor são questões diferentes.
3. Pagamento: confronte CF184/100 e Lei8629art5 na versão temporal aplicável. O regime de TDA, resgates e acordos não equivale a dinheiro imediato; benfeitorias têm disciplina própria e exceções legais consensuais. O §8 trata da diferença judicial acima da oferta corrigida pelo regime do art100, inclusive terra nua: não imponha complementação sempre em TDA. Identifique se a controvérsia é oferta, diferença judicial, emissão, resgate ou obrigação já requisitada; não confunda série de título com ordem cronológica de precatório.
4. Quantificação: extraia comando do título e sua extensão, coisa julgada, normas supervenientes e decisões aplicáveis. Não fixe IPCA-E universal para TDA nem conte correção e juros indistintamente desde a posse. Confronte regime da emissão/resgate e índices de cada fase com fontes oficiais, título e cálculos anteriores. Para juros compensatórios, examine Lei8629art5§9, regime específico, base real, taxa dos títulos ofertados e vedação de composição, sem transplantar automaticamente6% ou12% do DL3365. ADI2332, Temas pertinentes e Tema1429 exigem cotejo atualizado de decisões/alcance antes de alterar coisa julgada; a ficha não substitui inteiro teor. Juros moratórios, atualização e regime de requisitórios, inclusive EC136/EC113, devem ser separados temporalmente. Não some rubricas incompatíveis nem retire parcelas sem base demonstrada.
5. Requisição federal: confira ResCJF983 com alterações da995 republicada. Exija certificação de definitividade no conhecimento, liquidação necessária e impugnação, ou decurso sem oposição. Parcela autônoma exige exame das ressalvas: valor subsidiário admitido não basta quando se questiona o título; recurso sem efeito suspensivo não dispensa certificação própria. Considere total da execução na espécie requisitória. Não use cumprimento provisório, bloqueio ou alvará para suprir requisitos. Verifique campos/certidões, inclusive art9XVII. Cancelamento requer procedimento/contraditório; pedido daAGU não o torna automático. Durante o procedimento, observe restrições de saque, cessão eCVLD; cancelamento não extingue crédito e nova requisição tem cronologia própria. Adaptação de sistemas não suspende regras. Atualize Tema1444/STJ e atos locais antes da conclusão; não afirme resultado ou suspensão universal não comprovados. Não transponha automaticamente regime federal a outros ramos.
6. Tributação/descontos: não converta CF184§5 em isenção de toda verba ou operação. Individualize natureza da indenização, acessórios, rendimentos de títulos, beneficiário, cessões e retenção efetiva, lei e jurisprudência. Não declare qualquer desconto indevido nem recomende repetição separada universalmente. Se houver direito, confirme legitimidade, via, prazo, ente e documentação próprios.
7. Monte demonstrativo somente com dados e metodologia verificáveis: base, datas, fontes dos índices, juros simples/critério cabível, oferta corrigida, pagamentos e saldo, sem dupla contagem de TDA/dinheiro ou valor de face versus preço de mercado. Solicite validação contábil/pericial; sem dados suficientes entregue modelo vazio de conferência, não planilha inventada.
8. TRAVA: sem inteiro título, definitividade, fontes agrárias/TDA/requisitórios e precedentes essenciais atuais, entregue somente diagnóstico e plano de diligências. Não emita peça protocolável, cálculo final, prazo definitivo, ordem de saque/cessão, pedido de complementação como direito certo ou garantia de pagamento. Pesquisa pendente não suspende prazo real. A revisão editorial não certifica um caso, perícia, sistema ou resultado judicial.
Saída: posição processual/medida provisoriamente adequada; cronologia; matriz título-rubrica-fonte-prova; diferenças hipotéticas e obstáculos; documentos e validações; pedidos condicionados, sem rotular automaticamente como embargos. Declare o que foi efetivamente lido e o que permanece sem certificação.

## Dicas

• Credor que busca diferença não usa automaticamente impugnação do devedor; confira fase e instrumento.
• Distinga TDA/oferta de diferença judicial sujeita a art100; Lei8629art5 contém regras específicas e excepcionais.
• Não imponha IPCA-E,6%/12%, restituição de IR ou complementação em TDA universalmente.
• Definitividade e parcela autônoma precisam de prova; bloqueio/alvará não corrigem falta de pressupostos requisitórios.
• Sem título e fontes essenciais atuais, mantenha diagnóstico preliminar, sem cálculo, protocolo ou promessa de saque.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
