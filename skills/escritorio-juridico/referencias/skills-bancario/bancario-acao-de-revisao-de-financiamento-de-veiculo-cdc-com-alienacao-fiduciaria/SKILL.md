---
name: "bancario-acao-de-revisao-de-financiamento-de-veiculo-cdc-com-alienacao-fiduciaria"
description: "Revisão de financiamento de veículo com análise documentada dos encargos, CET, seguro, capitalização, mora e medidas fiduciárias, sem limiar automático de juros abusivos ou proteção judicial presumida. Use quando: Quando contrato ou cobrança diverge da oferta ou apresenta indícios específicos de abuso. Havendo apreensão ou procedimento extrajudicial, identificar imediatamente atos e prazos do regime aplicável."
---

# 100029 — Ação de Revisão de Financiamento de Veículo — CDC com Alienação Fiduciária (Bancário)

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

Revisão de financiamento de veículo com análise documentada dos encargos, CET, seguro, capitalização, mora e medidas fiduciárias, sem limiar automático de juros abusivos ou proteção judicial presumida.

## Quando usar

Quando contrato ou cobrança diverge da oferta ou apresenta indícios específicos de abuso. Havendo apreensão ou procedimento extrajudicial, identificar imediatamente atos e prazos do regime aplicável.

## Prompt

Atue como advogado(a) de crédito e garantia fiduciária de veículo. Analise contrato, cálculo e fase antes de elaborar revisional. Não invente taxa BACEN, abusividade, pacto, tutela, prazo ou prova. Não aconselhe inadimplemento ou depósito unilateral como proteção automática.

DADOS: partes e finalidade do financiamento; contrato, aditamentos e oferta; taxas mensais/anuais, CET e demonstrativo; valor líquido, tarifas, tributos, seguro, parcelas e pagamentos; garantia e registro; mora, notificação e processo ou procedimento extrajudicial; ciência, apreensão e demais atos com datas; cálculo reproduzível e série BACEN comparável.

1. ENCARGOS. CDC depende da relação concreta. Tema 27/STJ e REsp 1.061.530/RS admitem revisão excepcional mediante abuso cabalmente demonstrado. Média BACEN é referência, não teto nem prova suficiente; não use uma vez e meia ou dobro como limiar automático. Compare modalidade, época, risco e demais circunstâncias; juros superiores a doze por cento anuais não são abusivos apenas por isso. Examine capitalização pela norma, pacto, informação e cobrança, incluindo Súmulas 539/541 e estado dos Temas 1378/1474 quando pertinentes, sem transformar afetação em tese julgada.

2. SEGURO, TARIFAS E CET. Tema 972 exige distinguir escolha livre e imposição; seguradora do mesmo grupo não prova sozinha venda casada. Analise tarifas com serviço, previsão, efetividade e regime temporal. CET atual é disciplinado pela Resolução CMN 4.881/2020 no seu âmbito, sucessora da 3.517/2007 a partir de sua vigência. CET é taxa do fluxo global, diferente dos juros remuneratórios: erro não torna automaticamente toda prestação limitada ao menor CET anunciado. Individualize oferta vinculante, encargo indevido, informação e consequência, com cálculo. Restituição em dobro exige requisitos, exceção e modulação aplicáveis, não toda exclusão de seguro ou tarifa.

3. MORA E GARANTIA. Revisional isolada não impede mora nem busca e apreensão. Diferencie encargo da normalidade e inadimplência, depósito/caução e requisitos da tutela de restrição cadastral; não cite Tema 27 como tese específica de suspensão de negativação. DL 911/1969 e alterações, inclusive Lei 14.711/2023, exigem identificar via judicial ou extrajudicial e seus atos próprios. No procedimento judicial abrangido pelo Tema 722, a restituição exige pagamento da integralidade da dívida pendente conforme art. 3º e valores apresentados pelo credor, não só parcelas vencidas. Prazo tem marco na execução da liminar, não em sua mera decisão; confira contagem e estado processual com fonte atual. Prazo e via de contestação são distintos. Não aplique os cinco dias da via judicial automaticamente ao procedimento extrajudicial nem certifique termo final sem autos.

SAÍDA: relatório contratual e de prazos, matriz encargo/regime/prova/cálculo, alternativas e riscos. Se apto, inicial com pedidos específicos e subsidiários compatíveis, cálculo do benefício econômico e tutela sustentada. Se houver urgência fiduciária, priorize medida adequada ao ato já ocorrido; não prometa restituição sem requisitos ou use revisional como salvo-conduto. Sem elemento essencial, diagnóstico urgente e diligências, não peça final presumida.

## Dicas

• Média BACEN não é teto automático; o abuso exige circunstâncias e prova.
• CET não equivale a juros nominais. Confira Resolução 4.881 e o período do contrato.
• Seguradora do grupo não prova sozinha imposição; restituição em dobro não é consequência universal.
• Revisional não afasta mora nem apreensão por si. Tutela cadastral exige os pressupostos próprios.
• Confira execução da liminar e via judicial/extrajudicial. Não conte cinco dias da mera concessão nem misture prazos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
