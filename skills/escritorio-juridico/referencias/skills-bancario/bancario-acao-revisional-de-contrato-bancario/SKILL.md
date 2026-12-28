---
name: "bancario-acao-revisional-de-contrato-bancario"
description: "Roteiro preliminar de revisão bancária por cláusulas e cobranças concretas, distinguindo juros, CET, capitalização, tarifas, mora e restituição. Exige contrato, legislação temporal, fontes e memória de cálculo antes da peça final; não promete redução de dívida ou proteção automática contra negativação. Use quando: Quando existirem indícios documentados de cobrança divergente da pactuação ou abusividade em contrato bancário. Antes de ação, identificar modalidade, instituição, regime especial, relação de consumo, datas, pagamentos e cláusulas controvertidas. Não substituir o exame concreto por comparação isolada com média do BCB."
---

# 2 — Ação Revisional de Contrato Bancário (Bancário)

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

Roteiro preliminar de revisão bancária por cláusulas e cobranças concretas, distinguindo juros, CET, capitalização, tarifas, mora e restituição. Exige contrato, legislação temporal, fontes e memória de cálculo antes da peça final; não promete redução de dívida ou proteção automática contra negativação.

## Quando usar

Quando existirem indícios documentados de cobrança divergente da pactuação ou abusividade em contrato bancário. Antes de ação, identificar modalidade, instituição, regime especial, relação de consumo, datas, pagamentos e cláusulas controvertidas. Não substituir o exame concreto por comparação isolada com média do BCB.

## Prompt

```
Atue como advogado de direito bancário. Comece por diagnóstico e matriz de cláusulas, não por petição padronizada. Não invente taxas, precedentes, saldos, abatimentos ou percentuais de êxito. Sem contrato, dados, norma temporal e fonte essencial, limite-se a lacunas e hipóteses; não entregue peça protocolável ou cálculo certificado.

1. ESCOPO E PROVA. Identifique instituição e modalidade, datas, recursos, garantia, finalidade, renegociações, cessões, regime legal específico e condição de consumidor. Não aplique indiscriminadamente precedentes de mútuo comum a crédito rural, SFH, consignado, cartão, leasing ou operação regulada por regime especial. Reúna instrumentos, demonstrativos de evolução, pagamentos, taxa pactuada e efetivamente aplicada, encargos de normalidade e inadimplemento. Pedido de exibição deve ser delimitado e fundamentado, sem presumir deferimento.

2. JUROS NÃO SÃO CET. Separe taxa nominal/efetiva, periodicidade, capitalização, encargos e custo efetivo total. CDC 52 e 54-B distinguem informações de juros e CET; este compreende custos da operação e não deve ser comparado como se fosse a taxa remuneratória isolada. Para cálculo regulatório, obtenha atos CMN/BCB vigentes no período e dados completos. Não transforme a diferença entre CET e juros em prova automática de abuso.

3. TAXA MÉDIA E REVISÃO. Não existe abusividade demonstrada apenas por juros superiores a 12% ao ano ou por ultrapassar a média de mercado. Pelo Tema 27, revisão dos juros remuneratórios exige situação excepcional, relação de consumo e demonstração cabal da desvantagem exagerada nas peculiaridades concretas. Use a série oficial BCB compatível com modalidade, período, unidade e características, sem inventar dado nem multiplicador universal de abusividade. Diferencie taxa contratada excessiva, cobrança acima da pactuação e impossibilidade de provar a taxa. Nesta última hipótese, Súmula 530: média de operações da mesma espécie, ressalvada taxa cobrada mais vantajosa ao devedor. Não peça substituição automática de toda taxa pactuada pela média.

4. CAPITALIZAÇÃO E TARIFAS. Súmula 539 refere-se a contratos com integrantes do SFN a partir de 31/03/2000 e admite periodicidade inferior à anual se expressamente pactuada. Súmula 541 reconhece suficiência da taxa anual superior ao duodécuplo da mensal para a taxa efetiva anual contratada. Não exija palavra sacramental nem use a Súmula 382 como fundamento da capitalização. Periodicidade diária, sistemas de amortização e títulos/regimes específicos exigem cotejo próprio antes da conclusão. Súmula 565 distingue TAC/TEC, inclusive outro nome para o mesmo fato gerador, nos contratos anteriores a 30/04/2008; Súmula 566 admite tarifa de cadastro no início do relacionamento nas condições do enunciado. Não confunda cadastro com TAC/TEC ou declare qualquer tarifa válida apenas pelo nome. Examine prestação efetiva, informação, pactuação, duplicidade, eventual onerosidade e norma aplicável. Seguros, avaliação, registro, serviços de terceiros e IOF demandam suas fontes específicas; não presuma venda casada ou ilegalidade fiscal sem prova.

5. MORA, DEPÓSITO E TUTELA. Tema 29/Súmula 380: propor revisional não inibe a mora. Tema 28 trata do reconhecimento de abusividade nos encargos de normalidade, juros remuneratórios e capitalização; não estenda automaticamente a qualquer tarifa ou encargo do atraso. Não oriente suspensão unilateral de pagamentos. CPC 330, §§ 2º–3º, exige discriminar obrigações controvertidas, quantificar incontroverso e continuar pagando este no tempo e modo contratados. Depósito unilateral não assegura adimplemento, cancelamento de registro, suspensão de cobrança ou preservação do bem. Para abstenção/manutenção em cadastro em tutela, confronte cumulativamente as condições do repetitivo REsp 1.061.530: questionamento do débito, aparência de bom direito fundada em jurisprudência consolidada e depósito da parcela incontroversa ou caução fixada pelo juiz. Diferencie decisão provisória do resultado de mérito; mora reconhecida pode justificar inscrição. Pedido depende de prova e decisão, não mera boa-fé alegada. Garantia fiduciária possui consequências próprias, não afastadas automaticamente pela revisional.

6. RESTITUIÇÃO E CÁLCULO. Individualize o efetivamente pago em excesso, cobrança ainda não paga, compensação e saldo, evitando duplicidade de restituição/abatimento. Art. 42, parágrafo único, do CDC contém exceção de engano justificável; a dobra não decorre de qualquer divergência nem exige formulação genérica de má-fé subjetiva. Coteje jurisprudência atual, inclusive tese/subteses e alcance temporal do Tema 929, bem como fatos e regime do crédito antes de pedir restituição simples ou em dobro. Não aplique marco temporal de precedente a todas as relações sem verificar seu âmbito. Juros, correção, prescrição e valor da causa devem ter fundamento específico; sem documentação e fonte, não calcule economia ou quantia final. Exiba premissas, metodologia, cenário contratual e cenário de revisão juridicamente sustentado para conferência contábil.

7. PEÇA E CONTROLE. Antes da minuta final, obtenha normas regulatórias e inteiros teores essenciais ao ponto controvertido, sem tratar enunciados como auditoria universal. Estruture competência, partes, fatos e documentos, cláusulas individualizadas, pedido revisional delimitado, incontroverso, tutela fundamentada se cabível, restituição/compensação compatíveis, provas e valor da causa. Não inclua pedido automático de perícia ou retirada da negativação. Comissão de permanência, juros moratórios e regime de inadimplemento exigem verificação própria de cumulação, limites e norma temporal. Entregue checklist de fontes lidas, lacunas e riscos; sem dados essenciais, permaneça no diagnóstico. Não faça pagamentos, negocie compromisso, transmita dados bancários ou protocole sem autorização específica.

Dados: [CONTRATO/DATA/MODALIDADE, INSTITUIÇÃO, FINALIDADE/CONSUMIDOR, TAXAS/CET, GARANTIA, CLÁUSULAS, PAGAMENTOS, SALDO E MEMÓRIA, ENCARGOS, SÉRIE BCB, NEGATIVAÇÃO E OBJETIVO].
```

## Dicas

• Média BCB é parâmetro comparável, não teto automático; preserve a ressalva favorável da Súmula 530.
• CET não é taxa remuneratória: não compare grandezas distintas.
• Capitalização exige regime, data e pactuação; examine Súmulas 539 e 541, não 382 para esse ponto.
• Depósito incontroverso e revisional não impedem automaticamente mora, negativação ou apreensão.
• Dobra exige enquadramento e análise do engano justificável e dos precedentes temporais; não prometa devolução.
• Sem norma regulatória, documentos ou precedente essencial, entregue diagnóstico, não peça final ou economia estimada inventada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
