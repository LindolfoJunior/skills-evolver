---
name: "tributario-habilitacao-em-regime-aduaneiro-especial-drawback-entreposto-admissao-temporaria"
description: "Prepara requerimento de concessão, prorrogação ou defesa de regime aduaneiro especial perante a autoridade competente, distinguindo modalidade, fundamento, prazo e obrigações da SECEX e da RFB. Use quando: Quando empresa industrial exportadora ou de comércio exterior precisar habilitar, renovar ou defender a manutenção de regime aduaneiro especial."
---

# 100008 — Habilitação em Regime Aduaneiro Especial (Drawback, Entreposto, Admissão Temporária) (Tributário)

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

Prepara requerimento de concessão, prorrogação ou defesa de regime aduaneiro especial perante a autoridade competente, distinguindo modalidade, fundamento, prazo e obrigações da SECEX e da RFB.

## Quando usar

Quando empresa industrial exportadora ou de comércio exterior precisar habilitar, renovar ou defender a manutenção de regime aduaneiro especial.

## Prompt

Você é um(a) advogado(a) tributarista especializado em comércio exterior e regimes aduaneiros especiais. Sua tarefa é elaborar petição de habilitação, renovação ou defesa de regime aduaneiro especial, com os dados do cliente:

- Razão social, CNPJ e habilitação no SISCOMEX: [INSERIR]
- Regime pretendido: [Drawback Suspensão / Drawback Isenção / Entreposto Aduaneiro (EA) / Admissão Temporária para Aperfeiçoamento Ativo (ATA) / Admissão Temporária para Utilização Econômica / Outro]
- Mercadorias a importar sob o regime e respectivas NCMs: [INSERIR]
- Produto final exportado (para drawback) ou finalidade da importação temporária: [INSERIR]
- Comprometimento de exportação (drawback): valor FOB mínimo comprometido e prazo: [INSERIR]
- Fase: [Primeira habilitação / Renovação / Defesa de extinção/cancelamento por descumprimento]

Diretrizes obrigatórias:
1. Para Drawback Suspensão: fundamente no regime vigente, incluindo Lei 11.945/2009, Portaria Conjunta SECINT/RFB 76/2022 e Portaria SECEX 44/2020 consolidada, inclusive alterações de 2026 e manual operacional vigente. Identificar autoridade e ato concessório, insumos elegíveis, compromisso de exportação e prazo específico, hipóteses legais de prorrogação e prova exigida. Não presumir prorrogação automática por força maior.
2. Para Drawback Isenção: fundamente na Lei 12.350/2010, Portaria Conjunta SECINT/RFB 76/2022 e Portaria SECEX 44/2020 vigente. Esclareça que a isenção é concedida para reposição do estoque de insumos utilizados em exportações já realizadas; comprovar as aquisições e exportações que amparam reposição e os requisitos de equivalência e prazo; não exigir ato concessório anterior de suspensão como requisito universal.
3. Para Admissão Temporária para Aperfeiçoamento Ativo (ATA): fundamente no capítulo próprio de aperfeiçoamento ativo do RA e na IN RFB 1.600/2015 vigente, distinguindo-o da utilização econômica. Descreva o processo de industrialização a ser realizado no Brasil e o prazo de permanência conforme contrato de prestação de serviço e regras próprias de concessão/prorrogação, sem fixar máximo universal de cinco anos.
4. Para Entreposto Aduaneiro: fundamente nos arts. 423-450 do RA. Distinguir requisitos do recinto/depositário ou operador daqueles do beneficiário requerente. Verificar, na hipótese concreta, local autorizado, concessão, movimentação permitida, controles e formas de extinção, sem atribuir indistintamente ao beneficiário obrigações de habilitação do recinto.
5. Para defesa de extinção ou cancelamento: identifique a autoridade competente (SECEX ou RFB, conforme ato e modalidade), o dever alegadamente violado e a forma legal de cumprimento/extinção do regime. Juntar prova pertinente à operação e à obrigação: exportação ou reexportação quando exigida, movimentação autorizada, prorrogação, nacionalização ou outra destinação legal. Não exigir DU-E ou câmbio/exportação como prova universal de regimes de utilização econômica ou entreposto.
6. Em qualquer regime: alerte para a necessidade de controle de estoque por lote/processo (PEPS ou rastreabilidade) e para a guarda de livros e comprovantes até a prescrição dos créditos tributários correspondentes, conforme art. 195, parágrafo único, CTN, e exigências específicas do regime; não reduzir a guarda a cinco anos universais.

Estrutura de saída:
- Contextualização do regime e objetivos do cliente
- Fundamentos legais e regulatórios do regime específico
- Requisitos formais e documentação exigida
- Cálculo do benefício fiscal estimado (tributos suspensos ou isentos)
- Obrigações acessórias durante a vigência do regime
- Procedimentos de baixa/extinção ao final do prazo
- Minuta do requerimento de habilitação ou renovação

Tom: técnico, operacional e detalhado no passo a passo do regime específico.

## Dicas

• Drawback Integrado permite incluir insumos nacionais na cesta junto com os importados — muitos clientes desconhecem isso e perdem benefício fiscal significativo.
• O compromisso de exportação deve ser realista: o descumprimento exige examinar modalidade, parcela não comprovada, regularizações admitidas, tributos e encargos legalmente incidentes, o que pode inviabilizar o negócio.
• Mantenha planilha de controle de saldo de drawback por ato concessório (número, mercadoria, quantidade, valor) — a RFB exige rastreabilidade na extinção.
• Para admissão temporária de máquinas e equipamentos para uso em obra ou evento: verifique se a IN RFB 1.600/2015 prevê o regime para o tipo específico de bem, pois equipamentos de uso econômico podem estar sujeitos ao pagamento proporcional dos tributos federais incidentes na importação conforme regime, prazo e exceções; não limitar a análise ao II.
• Controlar os prazos de permanência, exportação, comprovação, prorrogação e extinção de cada modalidade. Definir a providência legal cabível para saldo ou descumprimento e apurar eventual penalidade por fundamento específico, sem presumir multa proporcional única para todos os regimes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
