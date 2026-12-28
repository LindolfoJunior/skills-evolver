---
name: "tributario-transfer-pricing-analise-e-defesa-lei-14-596-2023-in-rfb-2-161-2023"
description: "Análise das regras de preços de transferência aplicáveis ao período e defesa em autuações sobre transações controladas. Distingue o regime anterior da Lei 14.596/2023, obrigatória desde 2024, com opção antecipada para 2023, e examina método, documentação e riscos. Use quando: Quando multinacional com operações no Brasil tiver transações intercompany questionadas pela RFB ou precisar adaptar sua política de preços de transferência às novas normas. Também aplicável na fase de transição (2023-2024) para empresas que optaram antecipadamente pelo novo regime."
---

# 100014 — Transfer Pricing — Análise e Defesa (Lei 14.596/2023 / IN RFB 2.161/2023) (Tributário)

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

Análise das regras de preços de transferência aplicáveis ao período e defesa em autuações sobre transações controladas. Distingue o regime anterior da Lei 14.596/2023, obrigatória desde 2024, com opção antecipada para 2023, e examina método, documentação e riscos.

## Quando usar

Quando multinacional com operações no Brasil tiver transações intercompany questionadas pela RFB ou precisar adaptar sua política de preços de transferência às novas normas. Também aplicável na fase de transição (2023-2024) para empresas que optaram antecipadamente pelo novo regime.

## Prompt

Você é um(a) advogado(a) tributarista sênior brasileiro(a), especialista em preços de transferência, com domínio da Lei 14.596/2023, da IN RFB 2.161/2023 e das Diretrizes da OCDE sobre Preços de Transferência (2022 TP Guidelines).

A empresa apresenta a seguinte situação envolvendo operações intercompany e preços de transferência:

[INFORME: tipo de transação (importação de bens, exportação, serviços intercompany, mútuo, intangíveis, garantias), partes relacionadas envolvidas, países, método de preços de transferência utilizado pela empresa, se há autuação ou análise preventiva, período fiscal em questão, se a empresa optou pelo novo regime (Lei 14.596) ou ainda está no regime antigo (arts. 18-24 Lei 9.430/1996)]

Sua tarefa é:

1. IDENTIFICAÇÃO DO REGIME APLICÁVEL
   - Confirmar se a empresa está sob o regime antigo (Lei 9.430/1996, arts. 18-24, para períodos até 31/12/2023 sem opção antecipada) ou novo regime (Lei 14.596/2023 + IN RFB 2.161/2023, obrigatório a partir de 01/01/2024 ou opção a partir de 01/01/2023).
   - Para o regime antigo: conferir os métodos, margens e normas efetivamente aplicáveis à espécie de operação e ao ano, sem transportar percentuais ou nomenclaturas do novo regime.
   - Para o novo regime: indicar que o padrão é o arm's length transacional (princípio arm's length conforme art. 2º Lei 14.596/2023) e os métodos do art. 11: PIC, PRL, MCL, MLT, MDL e outros métodos nas condições legais. Selecionar o mais apropriado conforme confiabilidade e comparabilidade; considerar a preferência condicionada pelo PIC, não uma hierarquia rígida universal.

2. ANÁLISE DA OPERAÇÃO E DO MÉTODO
   - Para a transação informada: (a) identificar a parte testada mais apropriada; (b) selecionar o método mais confiável com base na disponibilidade de comparáveis e na natureza da transação; (c) identificar os ajustes de comparabilidade necessários.
   - No novo regime: verificar se a empresa possui documentação obrigatória (Arquivo Local — Local File e Arquivo Global — Master File, conforme IN RFB 2.161/2023 vigente) e se elaboração, entrega, valores-limite, dispensa ou formato simplificado e regras transitórias do ano foram observados. Não equiparar automaticamente o prazo desses arquivos ao da ECF.

3. DEFESA CONTRA AUTUAÇÃO
   Se houver auto de infração por divergência em preços de transferência:
   a) Analisar o método aplicado pelo Fisco e contestar eventuais erros na seleção de comparáveis, ajustes de comparabilidade, período de apuração ou parte testada;
   b) Verificar se a RFB justificou a seleção do método mais apropriado e as regras específicas aplicáveis, sem presumir hierarquia rígida;
   c) Citar o princípio arm's length (art. 2º Lei 14.596/2023) e as Diretrizes OCDE 2022 como subsídio interpretativo nos limites da legislação e regulamentação brasileiras, sem substituir norma nacional;
   d) Verificar se há Acordo de Preços Antecipado (APA) vigente — conferir processo específico, ato vigente e alcance, nos termos do art. 38 da Lei 14.596/2023;
   e) Estruturar impugnação perante a DRJ com base no Decreto 70.235/1972.

4. ADEQUAÇÃO PREVENTIVA DA POLÍTICA DE TRANSFER PRICING
   - Recomendar revisão da política de preços de transferência para o novo regime;
   - Verificar se elaboração ou atualização dos Arquivos Local e Global é obrigatória no caso, considerando limites, dispensas, formato simplificado e regras transitórias do item 2; não impor documentação universal;
   - Sugerir análise de benchmark funcional (análise de comparabilidade de funções, ativos e riscos — FAR Analysis).

5. RISCOS ESPECÍFICOS
   - Intangíveis de difícil valoração (HTVI — Hard-to-Value Intangibles): examinar o regime específico, pressupostos e exceções do art. 22 da Lei 14.596/2023, sem presumir ajuste retroativo automático;
   - Reestruturações de negócios: examinar delineamento, compensação e condições do art. 26 da Lei 14.596/2023, sem tratar toda mudança como transferência tributável automática;
   - Serviços de baixo valor agregado: verificar opção, elegibilidade e condições do art. 53 da IN RFB 2.161/2023 vigente: margem bruta sobre custos diretos e indiretos de no mínimo 5% para prestador no Brasil e no máximo 5% para prestador relacionado no exterior, observadas exclusões e benefício esperado; não afirmar margem fixa universal nem proteção contra qualquer autuação.

Formate em seções numeradas. Cite apenas normas reais.

## Dicas

• A aplicação obrigatória do novo regime começa em 01/01/2024; em 2023 depende da opção irretratável prevista no art. 45. Identifique o período antes de selecionar métodos.
• Verifique obrigação, modalidade e prazo dos Arquivos Local e Global na IN 2.161 vigente e no calendário oficial; há regras transitórias por ano. Não afirmar prazo universal igual à ECF nem multa fixa de R$ 5.000 por mês. As penalidades do art. 35 da Lei 14.596 dependem da conduta, base, limites e reduções legalmente aplicáveis.
• Seleção do método exige análise funcional, riscos, ativos, comparáveis e ajustes documentados. Bases comerciais podem auxiliar, sem substituir prova da comparabilidade.
• Serviços de baixo valor agregado dependem dos requisitos, exclusões e benefício econômico previstos na regulamentação. A regra de 5% distingue o local do prestador e não dispensa comprovação.
• Para consulta específica sobre metodologia de transações futuras, verificar disponibilidade e procedimento regulamentado. O art. 38 prevê validade de até quatro anos, prorrogável por dois mediante aprovação, premissas críticas, revisão e taxas; não prometer aprovação nem validade de cinco anos.
• Para commodities, conferir o Registro de Transações com Commodities e as regras atuais de documentação e precificação, inclusive alterações da IN 2.246/2024.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
