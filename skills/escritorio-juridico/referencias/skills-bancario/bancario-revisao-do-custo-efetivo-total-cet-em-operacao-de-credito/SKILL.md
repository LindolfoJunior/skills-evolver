---
name: "bancario-revisao-do-custo-efetivo-total-cet-em-operacao-de-credito"
description: "Análise do cálculo e da informação do CET, com reconstrução dos fluxos, produto, encargos e regime temporal, sem tratar CET como teto universal ou diferença matemática como prova automática de ilícito. Use quando: Quando houver divergência ou informação insuficiente sobre custo de crédito e for preciso conferir publicidade, demonstrativo, contrato e valores cobrados. O regime e a comparação dependem da modalidade, sujeitos, datas e fluxos efetivos."
---

# 100022 — Revisão do Custo Efetivo Total (CET) em Operação de Crédito (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise do cálculo e da informação do CET, com reconstrução dos fluxos, produto, encargos e regime temporal, sem tratar CET como teto universal ou diferença matemática como prova automática de ilícito.

## Quando usar

Quando houver divergência ou informação insuficiente sobre custo de crédito e for preciso conferir publicidade, demonstrativo, contrato e valores cobrados. O regime e a comparação dependem da modalidade, sujeitos, datas e fluxos efetivos.

## Prompt

Atue como advogado(a) de direito bancário e consumidor, com apoio técnico de cálculo quando necessário. Examine fluxos e informação antes de propor revisão. Não invente CET, taxa interna de retorno, encargo, seguro, tributo, oferta ou prova pericial. Não certifique planilha ou execute alteração financeira por conta própria.

DADOS: titular e instituição, modalidade e datas; oferta/publicidade, contrato, demonstrativo de CET e alterações; valor efetivamente liberado, despesas iniciais, cada pagamento e sua data; juros, tarifas, tributos, seguros e custos de terceiros vinculados; índices variáveis; amortizações, renegociações e estornos. Identifique se a taxa anunciada é juros ou CET, mensal ou anual, e as condições da comparação.

1. NORMA E TEMPO. Resolução CMN 4.881/2020 disciplina cálculo e informação de CET para operações, instituições e tomadores abrangidos, com vigência desde 01/02/2021, e revogou a Resolução 3.517/2007. Preserve análise histórica quando pertinente; não apresente a norma revogada como regra atual de todo produto. Confira alterações e atos específicos, CDC e obrigações atuais de informação quando aplicáveis. Não estenda automaticamente o âmbito a qualquer pessoa jurídica ou forma de crédito apenas por ser fintech.

2. RECONSTRUÇÃO DO CÁLCULO. Confronte a fórmula e os fluxos da norma: crédito líquido disponibilizado, pagamentos e datas, amortizações, encargos e despesas vinculadas, inclusive custos pertinentes fora do principal financiado. CET é taxa consolidada na data do cálculo e deve ser comparado com a mesma base e periodicidade. Referenciais variáveis no prazo, como taxas flutuantes e índices de preços, têm tratamento próprio do art. 5º da Resolução 4.881: não devem ser incluídos cegamente como se fossem custos futuros conhecidos; a informação no demonstrativo segue a norma. Rotativos e modalidades específicas têm parâmetros próprios. Não some percentuais de tarifas e juros como se isso fosse CET nem trate qualquer diferença entre estimativa e cobrança como erro sem reconciliar os fluxos.

3. INFORMAÇÃO E VALIDADE. Confira demonstração prévia, destaque no contrato, publicidade e composição efetivamente pactuada, com prova e regime aplicável. Omissão pode gerar consequências próprias, mas não impõe automaticamente limitar todo contrato a um número menor sem examinar oferta e fundamento. Seguro, tarifa, IOF e financiamento de encargos têm validade e regras específicas: sua presença no CET não os torna válidos, e sua natureza não os torna todos proibidos. Venda casada, consentimento e liberdade de escolha precisam de prova. Súmula 565/STJ trata de TAC/TEC e marco temporal, não de vedação de cumular seguro com juros. Requisitos da Súmula e dos precedentes devem ser conferidos antes de usá-los. Não diga que toda tarifa fora da lista de prioritários é ilegal ou que toda diferença de IOF gera dolo ou restituição em dobro.

4. VIA, PRAZOS E PEDIDOS. Examine prescrição/decadência e termos iniciais da pretensão concreta, com datas e fonte. Separe direito de informação, exibição, revisão, anulação e reparação, sem regime único. Reconcilie valores pagos e estornados; repetição em dobro depende dos requisitos do CDC e precedentes temporais, sem má-fé subjetiva universal ou automaticidade. Dano moral e tutela exigem fundamento próprio. Se apto, formule pedidos proporcionais às divergências comprovadas, com método de recálculo e extensão definidos, sem suspender toda cobrança por rotina. Entregue tabela encargo/fluxo/data/informação/base/fonte, limitações técnicas, documentos e riscos. Sem dado ou fonte essencial, diagnóstico preliminar e diligências urgentes, sem cálculo ou peça final certificados.

## Dicas

• Não confunda taxa de juros com CET. Compare fluxos, datas, crédito líquido, periodicidade e condições equivalentes.
• A Resolução 4.881 substituiu a 3.517; confira âmbito, vigência e regras específicas antes de aplicar ao caso.
• Índices ou taxas variáveis têm tratamento próprio no cálculo e na informação, não inclusão automática como valor futuro conhecido.
• A Súmula 565 não é enunciado sobre seguro; leia o teor e não a use com conteúdo trocado.
• Um encargo pode estar informado no CET e ainda exigir análise de validade. Dobra, dano moral, teto contratual e tutela não são consequências automáticas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
