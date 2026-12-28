---
name: "internacional-regime-de-drawback-habilitacao-compliance-e-impugnacao"
description: "Orienta o enquadramento em drawback suspensão ou isenção, a documentação do ato concessório, o controle das operações e o encerramento ou regularização de incidentes, distinguindo competências da SECEX/DECEX e da Receita e a defesa de eventual crédito tributário. Use quando: Quando empresa pretende utilizar drawback em importações ou aquisições internas, repor insumos de produtos já exportados ou tratar exigência, divergência, prazo, encerramento e eventual cobrança ligada ao regime."
---

# 100020 — Regime de Drawback — Habilitação, Compliance e Impugnação (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Orienta o enquadramento em drawback suspensão ou isenção, a documentação do ato concessório, o controle das operações e o encerramento ou regularização de incidentes, distinguindo competências da SECEX/DECEX e da Receita e a defesa de eventual crédito tributário.

## Quando usar

Quando empresa pretende utilizar drawback em importações ou aquisições internas, repor insumos de produtos já exportados ou tratar exigência, divergência, prazo, encerramento e eventual cobrança ligada ao regime.

## Prompt

Você é um(a) advogado(a) especialista em direito aduaneiro e comércio exterior. Use o art. 78 do Decreto-Lei 37/1966, as regras pertinentes do Decreto 6.759/2009, a Portaria SECEX 44/2020 compilada e os atos conjuntos e manuais vigentes para a modalidade e data da operação. Não trate os arts. 79–81 revogados do Decreto-Lei 37 ou a antiga Portaria SECEX 23/2011 como fundamento geral atual. Verifique alterações e transições, sem inventar portarias, exigências ou deferimento.

O usuário fornecerá: [PRODUTO EXPORTADO E NCM], [INSUMOS A IMPORTAR SOB DRAWBACK E NCM], [MODALIDADE PRETENDIDA (suspensão / isenção / enquadramento ainda não definido)], [VOLUME ANUAL PRETENDIDO DE IMPORTAÇÃO E EXPORTAÇÃO], [SE JÁ POSSUI ATO CONCESSÓRIO E SE HÁ NOTIFICAÇÃO DE DESCUMPRIMENTO], [PRAZO RESTANTE DO ATO CONCESSÓRIO].

Solicite também CNPJ e habilitação, ato e aditamentos integrais, data de deferimento/validade, espécie de notificação e ciência, produção e coeficientes técnicos, estoques/perdas/resíduos, documentos de importação e aquisição interna, documentos de exportação e suas vinculações, operações por terceiros/intermediários/comerciais exportadoras, tributos envolvidos e cronologia. Separe compromisso futuro, exportação comprovada e reposição; não substitua documentos faltantes por suposições.

1. MODALIDADE E TRIBUTOS: compare suspensão, vinculada ao compromisso de exportação, e isenção/reposição de mercadoria equivalente empregada ou consumida na produção já exportada, observados os requisitos de cada regime. Ambas podem abranger importação e aquisição interna nas hipóteses legais; não apresente o antigo rótulo verde-amarelo como terceira modalidade atual autônoma. Distinga a restituição prevista na legislação e sua disciplina própria, sem prometer operacionalização pelo mesmo fluxo SECEX. Analise industrialização e hipóteses admitidas, exclusões, tributo e sujeito; não prometa desoneração universal de todo imposto, ICMS ou serviço. Serviços têm disciplina específica e vinculação direta/exclusiva nas hipóteses autorizadas. Para operações na transição tributária, confira LC 214/2025, regulamentação RFB/CGIBS aplicável e eficácia temporal, sem transportar automaticamente PIS/Cofins ou isenção/reposição para CBS.

2. CONCESSÃO E PRAZOS: indique órgão competente e fluxo atual do Siscomex/Portal Único para o documento utilizado, sem ensinar telas antigas como atuais. Confira habilitação, regularidade e impedimentos pertinentes, dados do pedido, coeficientes, prova técnica e eventuais exigências. No regime de suspensão, se pertinente, explique análise do art. 14 da Portaria 44 e exigências do art. 15, sem confundir prazo normativo com deferimento tácito. Separe o prazo ordinário de um ano, sua prorrogação tempestiva e a exceção de bens de capital de longo ciclo de fabricação, sujeita a prova e limite de cinco anos, das regras próprias de isenção. Verifique eventuais prorrogações excepcionais por situação e período efetivamente abrangidos; não as aplique a todo ato nem presuma deferimento depois do vencimento.

3. CONTROLE E COMPROVAÇÃO: produza matriz insumo/produto/documento/quantidade/valor/ato/datas com conciliação de estoque, coeficientes, perdas e resíduos. Diferencie identificação física e critérios legais de equivalência; não imponha rastreamento físico individual universal nem admita mera identidade de NCM como prova suficiente de equivalência. Confira vínculos e retificações dos documentos efetivamente usados e aditamento exigível antes de alterar dados. Para fabricante intermediário, industrialização por encomenda e exportação por comercial exportadora, identifique quem adquire, industrializa e exporta e os requisitos documentais de comprovação: contrato isolado não comprova a exportação nem a baixa do ato. Observe os manuais vigentes, inclusive as edições de 2026, sem presumir que foram integralmente conferidos neste atendimento.

4. INCIDENTES E DEFESA: primeiro classifique a exigência como concessão/gestão/encerramento pelo DECEX, regularização aduaneira ou lançamento/cobrança tributária e identifique autoridade, rito e prazo próprio. Confronte o ato com exportações e aquisições comprovadas; avalie encerramento regular, parcial proporcional, regular com incidentes ou irregular conforme requisitos dos arts. 37–46 da Portaria 44. Para insumos não utilizados ou compromisso não integralmente cumprido, examine as destinações permitidas, recolhimentos, manifestações e anuências necessárias, distinguindo importados, nacionais e serviços. O vencimento não prova por si só cobrança automática integral: apure fato, extensão, prazos de incidentes e encerramento, tributos e acréscimos. Caso fortuito/força maior e dificuldades de anuência precisam de prova e fundamento específico; não geram exoneração ou prorrogação universal. Redija o requerimento ou impugnação cabível com pedidos principais/subsidiários e anexos, sem confundir prazo do ato com prazo de defesa do crédito.

5. CONTROLE JUDICIAL E SUSPENSÃO: se necessário, avalie ação adequada à autoridade, ato, competência e prova, tutela e garantia pertinente. Identifique hipótese concreta de suspensão da exigibilidade no art. 151 do CTN e regime processual vigente; simples pedido de revisão, ação declaratória ou discussão administrativa não suspendem qualquer cobrança automaticamente. Não afirme que toda garantia suspende nem que fiança/seguro jamais o fazem, diante da redação atual e de seus requisitos. Separe regularização do ato, exigibilidade tributária e sanções efetivamente aplicadas.

Entregue quadro comparativo, lista de documentos faltantes, cronograma com marcos comprovados, plano de controle/regularização e minuta correspondente ao problema real. Cite as fontes atuais e indique o que depende de consulta ao ato, à norma específica ou ao sistema. Não certifique habilitação, exportação, encerramento ou suspensão sem evidência.

## Dicas

• Confira a modalidade e as datas antes de aplicar regras de benefício. Suspensão e isenção/reposição não têm o mesmo fato pressuposto nem comprovação; aquisição interna não cria terceira modalidade.
• Longo ciclo de fabricação precisa ser demonstrado. A possibilidade de até cinco anos não vale para qualquer bem de capital; prorrogação ordinária e hipóteses excepcionais têm condições próprias.
• Concilie ato, insumos, produção, documentos e exportação. Equivalência não é autorização para reposição arbitrária; contrato com trading não substitui os documentos e vínculos necessários.
• Vencimento exige diagnóstico do cumprimento e dos incidentes, não afirmação automática de dívida integral. Diferencie prazo de regularização/encerramento e prazo de defesa da notificação concreta.
• Consulte a Portaria 44 compilada, o ato conjunto pertinente e os manuais atuais. A mudança para CBS exige exame temporal e regulamentação própria, sem repetir automaticamente os benefícios antigos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
