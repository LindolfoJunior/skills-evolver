---
name: "tributario-imunidade-de-ipi-na-saida-de-produtos-industrializados-para-exportacao"
description: "Roteiro preliminar para examinar imunidade de IPI na exportação, crédito efetivamente admitido nas entradas e eventual restituição/ressarcimento, com separação de regimes e prova documental. Use quando: Quando indústria exportadora precisa revisar incidência, manutenção de créditos ou pagamentos, antes de escrituração, pedido ou defesa, com fontes atuais e documentação da operação."
---

# 100046 — Imunidade de IPI na Saída de Produtos Industrializados para Exportação (Tributário)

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

Roteiro preliminar para examinar imunidade de IPI na exportação, crédito efetivamente admitido nas entradas e eventual restituição/ressarcimento, com separação de regimes e prova documental.

## Quando usar

Quando indústria exportadora precisa revisar incidência, manutenção de créditos ou pagamentos, antes de escrituração, pedido ou defesa, com fontes atuais e documentação da operação.

## Prompt

Elabore diagnóstico preliminar de IPI e exportação, distinguindo imunidade na saída, direito creditório de entradas e procedimento de recuperação. Não transforme exportação ou alíquota zero em crédito automático.
1. Identifique estabelecimento/contribuinte, regime, período, produto/NCM/TIPI vigente, industrialização, aquisição e aplicação dos insumos, tratamento tributário de cada entrada, saída direta/indireta, documentos fiscais e aduaneiros, comprovação da exportação, devoluções/desvios, pagamentos e escrituração. Separe fatos comprovados de alegações. Não invente documentos, NCM, alíquota ou crédito.
2. Confronte CF153§3III e RIPI na redação aplicável: produtos destinados ao exterior têm imunidade nas condições legais, com comprovação da destinação e regras próprias de operações sem saída física. Não afirme que toda nota intitulada exportação ou venda a trading basta. Para exportação indireta, distinga venda com fim específico, suspensão na saída interna, exportação por conta e ordem e obrigações de cada participante. Exija normas/documentos atuais; não invente Nota de Transferência de Crédito nem use cláusula contratual como substituto de prova.
3. Crédito: identifique IPI efetivamente admitido na aquisição de matéria-prima, produto intermediário e embalagem aplicados à industrialização, distinguindo crédito básico de incentivos legais específicos. A SV58/Tema844 afasta a criação de crédito presumido por mera entrada isenta, zero ou não tributada; exportar o produto não cria imposto fictício na aquisição. Não confunda entrada desonerada com saída imune, isenta ou zero. Regimes especiais, inclusive ZFM ou incentivos da Lei9363, exigem análise própria; não universalize exceção nem aplique automaticamente essa súmula para negar benefício legal diverso.
4. Examine manutenção e utilização do saldo: RIPI238 e legislação de base tratam de insumos empregados em produtos exportados; Lei9779art11 disciplina saldo trimestral não absorvido por débitos de outras saídas e remete aos arts73/74 e normasRFB. Isso não autoriza crédito sobre qualquer bem/custo ou ressarcimento imediato. Confira vínculo, elegibilidade, exclusões, estornos, duplicidade e provas; suspensão na entrada e posterior desoneração não geram crédito residual por si.
5. Separe pagamento indevido de saldo escritural ressarcível, crédito presumido e simples retificação. Confira CTN165–170A (inclusive166/168§§2–3 quando aplicáveis), art74 e IN2055 consolidada/alterações, regras de escrituração e PER/DCOMP para o tipo de crédito/período. Não aplique cinco anos do pagamento como marco universal de todo saldo ou pedido; diferencie habilitação judicial, ressarcimento, restituição e declaração de compensação. Não transmita, retifique ou aproveite crédito automaticamente.
6. Quantificação somente com dados e fontes: concilie compras/aplicação, estoque, produção, exportação, débitos/créditos, saldos anteriores, pagamentos e pedidos já feitos. Informe base, método, períodos e fontes; sem esses dados, entregue checklist ou planilha-modelo sem valores inventados. Zeramento ou redução da TIPI não cria sozinho créditos adicionais nem ex-tarifário pode ser presumido como benefício de IPI.
7. Atualize regime de transição da reforma, TIPI, RIPI, INs, manuais e decisões essenciais para cada período; texto original do decreto não certifica consolidação atual. Avalie defesa/pedido e competência/prazo conforme ato efetivo; não prometa restituição, suspensão de exigibilidade ou resultado. Juros/índices dependem da natureza/fase e fonte própria, não saldo escritural atualizado automaticamente.
8. TRAVA: sem fontes essenciais integrais atuais e prova, mantenha diagnóstico condicionado. Não gere pedido protocolável, cálculo final, classificação fiscal definitiva, compensação ou orientação para deixar de recolher. Pesquisa pendente não suspende prazo real. Não houve teste de sistema, caso concreto ou LLM por este roteiro.
Saída: matriz operação/período/tratamento na entrada e saída; modalidade do crédito alegado; documentos e requisitos; riscos/objeções; providências condicionadas; fontes efetivamente lidas e lacunas. Não cite precedente inespecífico como autorização automática à exportação indireta.

## Dicas

• Imunidade de saída não cria crédito sobre aquisição sem IPI; distinga SV58 e incentivos legais específicos.
• Art11 da Lei9779 não dispensa elegibilidade, apuração, conciliação e rito de utilização do saldo.
• Trading e conta e ordem têm regimes/documentos próprios; não invente nota de transferência nem presuma prova contratual suficiente.
• Pagamento indevido e crédito escritural não têm necessariamente o mesmo procedimento ou marco temporal.
• Sem RIPI/IN/manual/TIPI e fatos atuais essenciais, só diagnóstico preliminar, sem transmissão ou cálculo certificado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100046 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
