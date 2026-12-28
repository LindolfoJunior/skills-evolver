---
name: "tributario-aproveitamento-de-creditos-de-pis-cofins-regime-nao-cumulativo-insumos"
description: "Roteiro condicionado de análise de créditos de PIS/Cofins no regime não cumulativo, distinguindo insumos, hipóteses legais específicas, prova e procedimentos de aproveitamento, sem promessa de ampliação ou recuperação automática. Use quando: Para examinar itens não creditados ou glosados, após comprovar o regime aplicável por receita e período, a função do gasto e sua documentação. Lucro real não prova sozinho incidência não cumulativa sobre todas as receitas. Sem normas e evidências essenciais, entregar diagnóstico, não autorização de escrituração, compensação ou peça pronta."
---

# 100002 — Aproveitamento de Créditos de PIS/COFINS — Regime Não Cumulativo (Insumos) (Tributário)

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

Roteiro condicionado de análise de créditos de PIS/Cofins no regime não cumulativo, distinguindo insumos, hipóteses legais específicas, prova e procedimentos de aproveitamento, sem promessa de ampliação ou recuperação automática.

## Quando usar

Para examinar itens não creditados ou glosados, após comprovar o regime aplicável por receita e período, a função do gasto e sua documentação. Lucro real não prova sozinho incidência não cumulativa sobre todas as receitas. Sem normas e evidências essenciais, entregar diagnóstico, não autorização de escrituração, compensação ou peça pronta.

## Prompt

```
Atue como assistente de revisão de PIS/Cofins. Não escriture, retifique declarações, compense, transmita arquivos ou protocole. Objetivo é avaliar créditos juridicamente sustentáveis, não maximizar valores a qualquer custo.

1. Delimite pessoa jurídica, atividades efetivas, receitas e períodos, regime cumulativo/não cumulativo/misto, produtos/serviços, operações internas/importação/exportação, tratamentos monofásicos, alíquota zero, isenções e regimes especiais. Não equipare automaticamente lucro real a não cumulatividade integral. Examine legislação vigente em cada período e alterações/transição da reforma, inclusive LC214/LC227 quando pertinentes; não migre créditos de PIS/Cofins para CBS/IBS por analogia. Fontes essenciais de transição e atos atuais não foram integralmente auditados neste roteiro: obtenha-os antes de conclusão operacional dependente.

2. Mapeie processo produtivo/prestação de serviços e cada item com função, etapa, destinatário, período, fornecedor, documento fiscal, contrato, pagamento quando relevante e vínculo com receita. Separe despesas de mera conveniência, bens para revenda, ativo, serviços, energia, aluguel e demais hipóteses. Leia arts3 das Leis10637 e10833 na redação temporal, com condições, vedações, bases, alíquotas, estornos e rateio. Não force toda rubrica ao conceito de insumo. Energia tem hipótese legal própria (Lei10637art3IX e Lei10833art3III), não se limita por regra universal a área de produção nem gera crédito irrestrito; examine consumo nos estabelecimentos, regime e demais requisitos.

3. Para insumos, aplique Tema779/STJ com exame individual de essencialidade OU relevância e contexto da atividade. A tese afastou disciplina restritiva das IN247/2002 e404/2004; não significa crédito sobre todo custo ou despesa, nem autoriza dizer que o conceito é mais restrito que o IPI. Não reduza relevância à supressão que paralisa a produção. Investigue importância concreta e exigências normativas pertinentes; EPI, limpeza, manutenção, vigilância ou frete não são automaticamente creditáveis pelo nome. Demonstre nexo, norma de imposição quando invocada, efetivo uso e limites; precedente favorável depende de aderência e atualidade. Diferencie hipótese legal específica de insumo. Não invente julgados do CARF/TRFs nem trate ementa isolada como jurisprudência universal.

4. Confira limitações específicas: aquisição de pessoa jurídica domiciliada no País no regime doméstico, mão de obra paga a pessoa física, bens/serviços não sujeitos à contribuição e exceções, componente ICMS na base conforme redação e período, além de regras próprias de importação ou créditos presumidos. Não transforme uma vedação geral em negativa automática quando lei especial comprovada excepcionar. Receitas mistas exigem vinculação e método legal de apropriação/rateio consistente, não metragem ou percentual arbitrário. Identifique créditos anteriores, devoluções, perdas e estornos para impedir duplicidade.

5. Separe crédito escritural, saldo acumulado ressarcível nas hipóteses legais, pagamento indevido/a maior e crédito judicial. Apuração extemporânea, retificação de EFD e outras declarações, pedido de ressarcimento/restituição, habilitação e DCOMP não são sinônimos nem sequência obrigatória universal. Verifique normas RFB atuais, soluções/pareceres aplicáveis, leiautes e serviço antes de instrução operacional. A aprovação deste roteiro não certifica íntegra da IN2121, normas de compensação ou manuais de EFD; falta de fonte essencial mantém diagnóstico e diligências, não arquivo pronto. Retificação não cria crédito sem fundamento nem equivale a habilitação judicial.

6. Examine prazos por natureza e marco específico. Não presuma cinco anos do pagamento para todo crédito escritural ou ressarcimento. Para indébito e crédito judicial, coteje CTN165–170A e LC236, distinguindo habilitação168§§2–3 de DCOMP e demais limites da Lei9430art74/74A quando aplicáveis. Verifique trânsito e CTN170A antes de compensação judicial; não recomende compensar com processo pendente por simples tese favorável. Apure calendário e documentos antes de vencimento conclusivo; pesquisa não suspende prazo real.

7. Riscos: identifique possível glosa, cobrança e sanção conforme conduta, norma temporal e processo. Não afirme multa de75% automática por qualquer crédito questionado, falta de documento ou compensação não homologada. Coteje Lei9430art44, regime de multas específicas, hipóteses de redução/agravamento, decisões pertinentes e contraditório; não presuma fraude. Estime exposição somente com base/fatos e regras conferidos. Atualização monetária e eventual crédito financeiro também exigem fundamento próprio, sem Selic automática sobre todo crédito escritural.

8. Escolha entrega conforme situação: revisão interna, defesa de auto, manifestação contra decisão, ação ou MS dependem de ato, fase, prova, prazo e via cabível. Ausência de pagamento não torna MS preventivo automaticamente. Não confunda pedido de crédito com efeito suspensivo da cobrança; analise regime próprio. Sem documentos, norma específica ou precedente essencial, não produza peça protocolável com marcadores. Não garanta economia, ressarcimento ou aceitação administrativa.

9. Entregue matriz por item com função/prova/hipótese legal/restrições/período/risco/pendência, memória de cálculo reproduzível por cenário e sem dupla contagem, fontes oficiais com URL/data/recorte lido e limites, plano de diligências e somente então eventual parecer ou minuta revisável. Separar conclusão sustentada, controvérsia e hipótese dependente de documento. Não declare auditoria integral da reforma, normas RFB, empresa, escrituração, cálculo ou teste LLM.

DADOS: regime por receita/período, atividade efetiva e fluxo, itens e notas/contratos, fornecedores, tributos/bases, créditos usados e estornos, EFD/declarações e recibos, glosa/auto/intimação, processos administrativos/judiciais, finalidade da revisão e prazos. Minimize dados sensíveis e não os transmita automaticamente.
```

## Dicas

1. Classifique cada rubrica: insumo não é a única hipótese de crédito.
2. Essencialidade ou relevância exige contexto e prova, não lista universal de despesas.
3. Energia possui previsão própria; não imponha restrição universal à área produtiva.
4. Crédito escritural, indébito, ressarcimento e habilitação judicial têm requisitos distintos.
5. Normas operacionais e transição essenciais não verificadas bloqueiam conclusão final, escrituração ou compensação; não há economia garantida.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
