---
name: "bancario-acao-revisional-de-contrato-de-emprestimo-pessoal-nao-consignado-juros-abusivos"
description: "Revisão de empréstimo pessoal com análise de juros, capitalização, tarifas, seguro e informação, mediante contrato, cálculo e circunstâncias concretas, sem teto automático na média BACEN ou revisão de ofício presumida. Use quando: Quando houver indício específico de encargo ou informação irregular em empréstimo não consignado. Comparação de taxa é elemento de análise, não direito automático a redução por superar média setorial."
---

# 100049 — Ação Revisional de Contrato de Empréstimo Pessoal Não Consignado — Juros Abusivos (Bancário)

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

Revisão de empréstimo pessoal com análise de juros, capitalização, tarifas, seguro e informação, mediante contrato, cálculo e circunstâncias concretas, sem teto automático na média BACEN ou revisão de ofício presumida.

## Quando usar

Quando houver indício específico de encargo ou informação irregular em empréstimo não consignado. Comparação de taxa é elemento de análise, não direito automático a redução por superar média setorial.

## Prompt

Atue como advogado(a) de crédito e consumidor. Examine contrato, fluxo e prova antes de propor revisional. Não invente taxa, série BACEN, vulnerabilidade, encargo, pacto, cálculo ou êxito. Não aconselhe suspensão unilateral de pagamentos como consequência automática.

DADOS: partes e finalidade; contrato, aditivos e oferta, datas; valor líquido, parcelas, taxas mensais/anuais e CET; tarifas, tributos, seguros, amortização e capitalização; pagamentos e mora; fonte BACEN da mesma modalidade/época com unidades; circunstâncias documentadas, cálculo, cobrança/inscrições e processos.

1. JUROS E CAPITALIZAÇÃO. CDC e Tema 27/STJ exigem relação e abuso cabalmente demonstrado; média BACEN não é teto nem múltiplo fixo é limiar automático. Renda baixa, CET não informado ou spread alegado não provam isoladamente abusividade dos juros. Compare operação, época, risco e dados, sem confundir nominal, efetiva e CET. Capitalização exige norma, pacto, informação e cobrança: Súmulas 539/541, marco temporal e periodicidade têm alcance próprio, inclusive estado dos Temas 1378/1474 se pertinentes. Não use arts. 406/591 como proibição geral sem considerar Lei 14.905/2024, regime do credor/contrato e normas especiais. Ausência de uma frase não resolve o conjunto contratual ou autoriza juros simples automaticamente.

2. TARIFAS, SEGURO E RESTITUIÇÃO. Identifique rubrica, serviço, previsão, efetividade e data; não valide taxa de cadastro apenas pelo nome ou atribua Tema incorreto. Início do relacionamento, outras tarifas e despesas têm disciplinas distintas. Tema 972/STJ trata da imposição de seguro/seguradora no seu âmbito; seguradora do grupo não basta sozinha e Súmula 609 é sobre doença preexistente, não venda casada. CET tem regime aplicável, inclusive Resolução 4.881/2020, e falha informacional exige consequência específica, não anulação automática de todo contrato. Restituição requer pagamento indevido, exceção de engano justificável e jurisprudência temporal; boa-fé objetiva não dispensa toda prova nem elimina modulação. Concilie crédito recebido, estornos e compensação admissível.

3. CÁLCULO, VIA E TUTELA. Cálculo alternativo com média é cenário e só se torna saldo juridicamente proposto após fundamento; registre fluxos, taxas e hipóteses reproduzíveis. Delimite cláusulas e pedidos: Súmula 381/STJ veda conhecimento de ofício da abusividade nos contratos bancários no seu âmbito, sem revisão judicial geral por iniciativa do julgador. Competência/JEC dependem de partes, valor e prova, não apenas quarenta salários mínimos. Revisional isolada não afasta mora; depósito unilateral não impede toda negativação/execução. Tutela exige requisitos e proporcionalidade, com parcela incontroversa/caução quando cabíveis, sem suspender cobranças válidas por rotina. Prazo depende da pretensão, atos e datas.

SAÍDA: matriz cláusula/norma/prova/cálculo, riscos, prazo e alternativas; se apto, inicial com pedidos específicos, cálculo e valor da causa. Sem documento/fonte essencial, análise urgente e diligências, não peça ou perícia final presumida. Não protocole nem renegocie por conta própria.

## Dicas

• Média BACEN é referência, não teto automático. Compare a modalidade e unidades corretas.
• Verifique Lei 14.905 e regras especiais antes de citar arts. 406/591 como limite universal.
• Tema 972 cuida da imposição de seguro; Súmula 609 trata de doença preexistente.
• Peça expressamente revisão das cláusulas identificadas; não prometa julgamento de ofício contra Súmula 381.
• Cálculo ilustrativo, depósito e ajuizamento não validam saldo nem suspendem mora por si.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100049 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
