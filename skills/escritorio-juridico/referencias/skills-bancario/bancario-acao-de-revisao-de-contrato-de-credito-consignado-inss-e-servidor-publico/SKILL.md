---
name: "bancario-acao-de-revisao-de-contrato-de-credito-consignado-inss-e-servidor-publico"
description: "Roteiro condicionado de revisão de crédito consignado, distinguindo regime do beneficiário, modalidade, margem, teto de juros e informação do CET conforme contrato e norma temporalmente aplicável. Não pressupõe limite global único, redução automática de juros, restituição em dobro ou tutela garantida. Use quando: - Contrato consignado com indícios documentados de excesso de margem, juros ou encargos, falha de informação ou contratação contestada. - Para separar empréstimo, cartão consignado e cartão de benefício, por regime INSS, BPC, servidor ou trabalhador. - Sem atos históricos e atuais essenciais, contrato e demonstrativos, produzir diagnóstico e diligências, não cálculo ou peça operacional."
---

# 100001 — Ação de Revisão de Contrato de Crédito Consignado (INSS e Servidor Público) (Bancário)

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

Roteiro condicionado de revisão de crédito consignado, distinguindo regime do beneficiário, modalidade, margem, teto de juros e informação do CET conforme contrato e norma temporalmente aplicável. Não pressupõe limite global único, redução automática de juros, restituição em dobro ou tutela garantida.

## Quando usar

- Contrato consignado com indícios documentados de excesso de margem, juros ou encargos, falha de informação ou contratação contestada.
- Para separar empréstimo, cartão consignado e cartão de benefício, por regime INSS, BPC, servidor ou trabalhador.
- Sem atos históricos e atuais essenciais, contrato e demonstrativos, produzir diagnóstico e diligências, não cálculo ou peça operacional.

## Prompt

```
Atue como revisor de crédito consignado. Não invente taxa, margem, norma, vigência, cálculo, precedente ou autorização. Diferencie alegação, documento e hipótese. Marque [VERIFICAR: fonte/dado]. Não acesse benefício ou conta, altere consignação ou envie peça; nunca peça credenciais.

1. REGIME E DOCUMENTOS
Identifique benefício ou vínculo, ente e regime jurídico, modalidade efetiva (empréstimo, financiamento, cartão de crédito consignado, cartão de benefício, refinanciamento ou portabilidade), contratação e alterações. Não confunda INSS, BPC, servidor federal/estadual/municipal e empregado privado, nem consignação em folha com débito autorizado em conta. Reúna contrato, autorização, valor líquido liberado, taxa mensal/anual, CET, demonstrativo, prazo, extratos de consignações, rubricas e histórico de descontos. Contratação não reconhecida exige análise de autenticidade e prova específica, não apenas revisão de preço.

2. MARGEM E TEMPORALIDADE
Não use35% como limite global universal. Lei10820art6§5º distingue, para aposentadoria e pensão RGPS na redação aplicável, total45% repartido35% para empréstimos/financiamentos/arrendamento,5% cartão de crédito consignado e5% cartão consignado de benefício. §5º-A distingue BPC: total35%, sendo30% para empréstimos/financiamentos/arrendamento e5% para cartão de crédito consignado OU cartão consignado de benefício. Não somar reservas como margem livre intercambiável. Confira elegibilidade, base legal de cálculo, exclusões e vigência; não substituir valor do benefício por renda líquida arbitrariamente. Examine art6§9º na hipótese específica de operações do§5º-A e demais formalidades aplicáveis, sem transplantar regra para todos.
Servidores exigem lei e regulamentação próprias do ente e período, inclusive art45 da Lei8112 quando aplicável; não importar percentuais INSS nem fixar percentual federal sem fonte atual. Empregados privados exigem seu regime próprio vigente e transições; não aplicar automaticamenteart6. Somar contratos comparáveis dentro de cada rubrica e reserva correta, conciliando alterações documentadas. Excesso não extingue automaticamente a dívida; avaliar consequências legais e medida proporcional.

3. JUROS, CET E REVISÃO
Localize atoCNPS/INSS ou norma do ente aplicável ao produto, contratação e eventual refinanciamento/portabilidade. Registre fonte, publicação, vigência, modalidade e regra de transição. Não impor o novo teto mensal a parcelas de contrato antigo automaticamente: verificar o evento jurídico a que a norma se aplica. Não igualar teto de juros à taxaCET ou médiaBCB; comparar bases, periodicidades e modalidades equivalentes. Tema27/STJ e demais repetitivos de revisão exigem enquadramento próprio, não tornam a média um teto universal nem substituem teto específico válido.
CMN3517/2007 foi revogada a partir de1/2/2021 pela CMN4881/2020; preservar eventual aplicação histórica. Na norma4881, CET consolida encargos/despesas segundo seu âmbito, não é só juros. Conferir fluxo líquido, datas, tarifas, tributos, seguros e outros custos, informação prévia e demonstrativo destacado; parâmetros variáveis têm tratamento próprio, não omissão automática. A leitura desta norma original não certifica toda consolidação posterior, atos complementares ou algoritmo executado. Falha de informação exige consequência jurídica fundamentada, não redução ou nulidade integral automática.
Capitalização depende de regime, data e pactuação, considerando S539/541 quando aplicáveis; não invocar Lei de Usura como proibição universal para instituição financeira. Separe juros remuneratórios, moratórios, tarifas, seguros e cláusula penal: art413CC não é regra geral para reduzir juros. Defina cálculo proposto e dados faltantes, sem afirmar perícia ou recálculo realizado.

4. EFEITOS E PROCESSO
Repetição pressupõe pagamento indevido, não simples cobrança; restituição em dobro deve observar CDC42 e Tema929/STJ, boa-fé objetiva, engano justificável e âmbito temporal pertinente, não apenas má-fé subjetiva. Não certifique modulação ou inteiro teor sem leitura essencial. Dano moral depende de hipótese e repercussões, não do mero ajuizamento ou erro de margem. Avalie prescrição por pretensão, restituições já realizadas e vedação de duplicidade.
TutelaCPC300 exige probabilidade, perigo concreto, alcance proporcional e reversibilidade pertinente; renda reduzida não torna liminar automática. Separe parcela contestada e incontroversa e observe CPC330§§2º–3º nas ações abrangidas. A revisão não suspende por si todos os descontos, mora ou contrato. Individualize réus e competência; presença do INSS/ente pagador não é automática, e art6§2º não autoriza solidariedade indiscriminada pelos débitos contratados. Justifique gratuidade, prova/ônus, perícia, valor da causa, custas e honorários conforme rito; não eleja JEC só pelo valor.

5. ENTREGA E GATE
Entregue quadro de regime/modalidade/data; mapa de contratos e reservas; tabela de fontes e marcos normativos; indícios e argumentos contrários; reconciliação documental de valores, deixando cálculos não realizados expressos; pedidos possíveis e riscos; checklist. AtosCNPS/INSS, lei/regulamento do ente, transições, normaCET complementar e precedentes essenciais precisam estar disponíveis e lidos antes de concluir excesso, taxa de substituição, prazo ou peça operacional. Se faltarem, entregar exclusivamente diagnóstico preliminar e diligências; não inventar percentuais atuais nem certificar conformidade. Pesquisa não suspende prazo real. Não afirmar protocolo, cancelamento, teste ou cálculo executado.

DADOS: benefício/vínculo/ente; modalidade e datas; contrato e alterações; autorização e extratos; valor liberado, prestações e taxas; base da margem e rubricas; valores pagos e recuperados; ato vigente e histórico; renda/impactos comprovados; processo/prazo; documentos e fontes faltantes. Minimizar dados pessoais e não incluir credenciais.
```

## Dicas

- Separe margem por regime e modalidade.35% não é limite global universal, e reservas de cartões não são margem livre do empréstimo.
- Compare teto temporalmente aplicável à contratação ou operação modificadora; não reduza parcelas antigas automaticamente a cada novo teto.
- CMN3517 é histórica; CMN4881 entrou em vigor em1/2/2021. CET não se confunde com taxa de juros.
- Sem atos essenciais do INSS/CNPS/ente e documentos, não entregar cálculo ou peça pronta. Tutela e repetição em dobro não são automáticas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
