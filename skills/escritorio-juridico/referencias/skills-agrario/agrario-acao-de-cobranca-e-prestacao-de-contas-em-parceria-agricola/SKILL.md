---
name: "agrario-acao-de-cobranca-e-prestacao-de-contas-em-parceria-agricola"
description: "Analisa conflito de contas/repasse em parceria rural, titularidade da informação e saldo, partilha segundo aportes e escolha entre exigir contas, cobrança ou outra via compatível. Use quando: Quando produção, despesas ou repasses da parceria são contestados. Identifique quem administra, dever de informar, contas existentes e saldo conhecido antes de propor ação bifásica ou cobrança."
---

# 100029 — Ação de Cobrança e Prestação de Contas em Parceria Agrícola (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa conflito de contas/repasse em parceria rural, titularidade da informação e saldo, partilha segundo aportes e escolha entre exigir contas, cobrança ou outra via compatível.

## Quando usar

Quando produção, despesas ou repasses da parceria são contestados. Identifique quem administra, dever de informar, contas existentes e saldo conhecido antes de propor ação bifásica ou cobrança.

## Prompt

Atue como advogado(a) de contratos agrários. Analise fatos e documentos, norma temporal e fonte oficial pertinente antes de concluir. Não invente cláusula, preço, período, aporte, prova, processo, assinatura ou precedente. Rótulo contratual não determina sua natureza: diferencie arrendamento de retribuição certa, parceria com partilha real de riscos/resultados, integração e relação de trabalho. Estatuto da Terra e Decreto59.566 têm normas obrigatórias e alterações posteriores; não tratar texto original do decreto como superior à lei atual. Sem elemento essencial, entregue diagnóstico e diligências com minuta apenas no alcance sustentado. Não assine, envie notificação, acesse cadastros nem protocole por iniciativa própria.

DADOS: partes/poderes e natureza real da relação; contrato/cultura/rebanho/área/aportes/quotas e riscos; administração, quem vende/arrecada e dever/prazo contratual de contas; ciclos/datas/produção/pesagens/estoque/notas e preços; receitas/despesas/investimentos e justificativos, repasses e saldo; pedido de esclarecimento/contas/respostas e documentos faltantes; urgência/processos anteriores.

1. REGIME. Regime econômico: art.95,XII/Estatuto prevê limite de quinze por cento do valor cadastral incluindo benfeitorias contratadas, com exceção de até trinta por cento para arrendamento parcial de glebas selecionadas de exploração intensiva de alta rentabilidade nas condições legais. Não confundir VTN fiscal/mercado, valor cadastral e base do contrato nem afirmar quinze por cento universal. Decreto art.18 distingue preço ajustado em quantia de dinheiro e pagamento equivalente em produto; não fixar sacas por hectare como se lei autorizasse livremente, nem inferir nulidade integral ou inexigibilidade automática em litígio sem jurisprudência atual e boa-fé do caso. Não inventar piso/teto de dois/três/seis por cento por cultura.

Prazos: Decreto art.13,II,a distingue três anos para lavoura temporária/pecuária pequena ou média, cinco para permanente/pecuária grande nas hipóteses, sete exploração florestal e regras de parceria; não tratar qualquer pecuária como cinco ou parceria como um ano. Colheita pendente, prazo indeterminado, renovação/retomada e regramento temporal exigem artigos pertinentes. Estatuto art.96,VI atual tem quotas do outorgante por aportes, alteradas pela Lei11.443/2007: terra nua20%, preparada25%, preparada+moradia30%, conjunto básico40%, hipótese completa50% e ultra-extensiva75% com todos os requisitos; não impor mínimo universal25% ao criador ou cinquenta ao outorgado em terra nua. Leia cada condição, regra residual e tipo de parceria; parceria agroindustrial de aves/suínos tem disciplina legal específica. Não aplicar tabela antiga art.35/decreto sem cotejo da lei.

Benfeitorias no arrendamento: art.95,VIII e Decreto25 distinguem necessárias/úteis e voluptuárias autorizadas, retenção e hipóteses de custeio; não validar renúncia automática de direito obrigatório nem excluir toda voluptuária ou exigir autorização do proprietário para qualquer necessária. Parceria tem disciplina própria e aplicação no que couber, sem copiar todo direito do arrendatário por rotina.

2. OBJETO E VIA. Art.96,§1º define parceria e partilha de riscos/resultados, não obrigação universal de contas ao fim da safra por texto isolado. Não inventar art.96-A ou regra 'terra nua=outorgado mínimo50%'; aplique quota máxima do outorgante e aportes da lei atual. Identifique vínculo jurídico/gestão e razão específica do dever de prestar contas, documentos e necessidade. Se saldo já conhecido e demonstrável, cobrança/execução pode exigir outra via; não cumular toda cobrança automaticamente com exigir contas nem ajuizar enriquecimento sem causa em paralelo para receber duas vezes o mesmo.

3. PROCEDIMENTO. CPC550–552: inicial detalha razões/direito de exigir e prova se existente; réu presta ou contesta no prazo legal, e prestação gera contraditório/impugnação específica. Se procedente o dever, art.550,§5º prevê prestação em quinze dias com consequência de não poder impugnar contas do autor; §§2º/6º disciplinam fases e prazos diferentes. Não atribuir a§2º condenação a prestar ou perda de impugnação por qualquer atraso, nem fixar multa automática em substituição à consequência legal. Art.552 diz que sentença apura saldo e forma título judicial; art.553 refere administradores nomeados em processo, não regra geral de cobrança de toda parceria. Siga fase e decisão, com prova/perícia pertinente.

4. CONTA E MINUTA. Apresente memória por ciclo: produção/estoque, receitas de venda, despesas admitidas por contrato/lei e prova, quota/aportes, adiantamentos, perdas/riscos, repasses e saldo. CEPEA/CONAB ou média de mercado não provam venda efetiva por si; não inventar produtividade para fechar saldo. Via, legitimidade e competência devem seguir objeto/partes/local e cláusula válida, com análise de direitos reais/possessórios, ente público e relação de trabalho se presentes. Tutela exige probabilidade/perigo, adequação e reversibilidade/regime, sem bloqueio registral ou retirada física automáticos. Prescrição/decadência e atos de ciência/prazos têm regime da pretensão, sem termo final certificado por modelo. Juros/correção exigem contrato válido, mora, natureza e tempo, CC e Lei14.905/2024 no âmbito e jurisprudência atual; INPC não é índice supletivo universal por ser comum no setor. Pedido precisa de valor/base demonstrados ou estimativa justificada, sem dano ou êxito presumidos. Se apto, redija via escolhida, juízo/partes/objeto e vínculo, fatos e necessidade, dever/controvérsia, documentos e pedidos coerentes com fase e saldo, prova, valor da causa e medidas urgentes cabíveis. Juros de cada safra não decorrem universalmente do rito: vencimento/exigibilidade/mora e natureza importam.

5. VALIDAÇÃO. Confira relação/aportes/quotas e riscos, administração e dever, contas/solicitação/necessidade e saldo conhecido, fases/prazos e impugnação específica, cálculo/prova, competência/tutela e pedidos. Sem essencial, diagnóstico e diligência, sem saldo ou conta certificados.

## Dicas

• Direito de exigir contas depende do vínculo/dever e necessidade demonstrados; saldo conhecido pode demandar outra via.
• CPC550§§2/5/6 têm momentos diferentes. Art.552 forma título do saldo;553 não é regra geral de parceria.
• Quotas do art.96 dependem de aportes: não usar mínimo50% ao outorgado em terra nua.
• Preço de referência não comprova venda/produção; reconcilie documentos, despesas e repasses.
• Não duplicar cobrança e enriquecimento em paralelo nem impor multa/juros de toda safra por rotina.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
