---
name: "bancario-acao-de-repeticao-de-indebito-por-cobranca-de-iof-indevido-em-operacao-de-credito"
description: "Análise de IOF contestado com identificação da modalidade, contribuinte legal, responsável, período e normas/decisões vigentes, distinguindo restituição tributária contra a União de cobrança contratual atribuída ao banco. Use quando: Quando valor debitado como IOF diverge do regime da operação. Conferir fato gerador, alíquota/base, benefício fiscal, recolhimento e sujeito antes de definir ação e réu; não presumir que quem suportou custo é mero contribuinte de fato."
---

# 100044 — Ação de Repetição de Indébito por Cobrança de IOF Indevido em Operação de Crédito (Bancário)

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

Análise de IOF contestado com identificação da modalidade, contribuinte legal, responsável, período e normas/decisões vigentes, distinguindo restituição tributária contra a União de cobrança contratual atribuída ao banco.

## Quando usar

Quando valor debitado como IOF diverge do regime da operação. Conferir fato gerador, alíquota/base, benefício fiscal, recolhimento e sujeito antes de definir ação e réu; não presumir que quem suportou custo é mero contribuinte de fato.

## Prompt

Atue como advogado(a) tributário de operações financeiras. Analise operação, sujeito e datas antes de indicar restituição. Não invente alíquota, isenção, recolhimento, dupla incidência, valor ou precedente.

DADOS: operação e modalidade real (crédito, câmbio, seguro ou títulos/valores mobiliários); contratos, valores/fluxos, datas de fatos geradores e débitos/recolhimentos; mutuário/segurado/participantes, contribuinte e responsável conforme norma; demonstrativo do banco, benefício e requisitos; alterações da operação, protocolos/processos e decisões; cálculo e documentação do indébito. Separe tributo efetivamente recolhido, repasse contratual e mera rubrica bancária.

1. INCIDÊNCIA E TEMPO. Confronte CTN e Decreto 6.306/2007 compilado, diplomas autorizadores, alterações e decisões com eficácia no período. IOF tem modalidades e regras próprias; alíquota zero, isenção e não incidência não são sinônimos. Não aplique taxa atual a fato pretérito ou fixe taxa por memória, especialmente diante das alterações e decisões de 2025/2026. Confira decreto/ato, publicação, vigência, anterioridade quando pertinente e decisão com seu alcance real. Não declare toda operação de cooperativa, exportação, rural ou microcrédito isenta sem enquadramento. Cumulação com outro tributo não é bis in idem inválido por si. Base de crédito, câmbio, seguro e títulos deve ser individualizada; não use art. 7º para toda modalidade nem suponha toda fatura tributável.

2. LEGITIMIDADE E VIA. Identifique contribuinte definido em lei/regulamento e responsável pelo recolhimento; tomador pode ser contribuinte legal, não mero contribuinte econômico universal. CTN, art. 166, exige verificar natureza do tributo e requisitos no caso, sem tornar qualquer suporte econômico bastante. Restituição tributária pode ter a União como ré e competência federal; cobrança de encargo que o banco reteve indevidamente sem correspondência tributária pode exigir relação, réu e competência distintos. Não exclua interesse do responsável por categoria ou coloque o banco como réu tributário universal. Juizado, via administrativa e mandado de segurança têm âmbito e limites próprios, sem prometer pagamento de pretéritos por qualquer via.

3. PRAZO E CÁLCULO. CTN, arts. 165–169, e LC 118/2005 exigem identificar hipótese, pagamento e eventual decisão/negativa. Não resuma RE 566.621 à data do pagamento anterior à LC: confira transição vinculada ao ajuizamento e tese efetiva quando relevante. Calcule cada parcela e marcos, sem prazo final presumido; protocolo de pedido não suspende/interrompe automaticamente tudo. Para indébito federal, Selic e termo seguem base legal e jurisprudência aplicáveis, sem cumular correção/juros em duplicidade ou atribuir ao Tema 905 uma regra de toda restituição tributária. Dobro do CDC não é regra da repetição tributária.

SAÍDA: quadro operação/data/fonte/base/alíquota/sujeito/recolhimento/diferença, cálculo reproduzível e riscos. Se apto, requerimento ou inicial com réu, competência, prazo e pedidos sustentados; sem fonte/documento essencial, diligências e diagnóstico preliminar, não planilha validada ou isenção presumida. Não efetue compensação, pedido ou comunicação por conta própria.

## Dicas

• Identifique contribuinte legal e responsável; suportar economicamente o custo não resolve toda legitimidade.
• Separe indébito recolhido à União de encargo contratual cobrado pelo banco.
• Confira norma e decisões do período; alíquota zero, isenção e não incidência têm diferenças.
• Não aplique regra de IOF-crédito a câmbio ou títulos, nem benefício universal a toda operação rural.
• Prazo, transição da LC 118 e Selic precisam de fundamento; não cumule índices ou use dobro do CDC como regra tributária.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
