---
name: "administrativo-acao-de-cobranca-de-rpv-requisicao-de-pequeno-valor-contra-ente-publico"
description: "Analisa cumprimento de sentença e requisição de pequeno valor contra a Fazenda Pública, conferindo título, rito, teto, cálculo e fase processual antes de preparar pedido de RPV. Use quando: Quando houver crédito judicial exigível contra ente sujeito ao regime da Fazenda Pública e possível enquadramento em RPV, sem presumir teto, tempestividade ou autorização para renunciar ao excedente."
---

# 100028 — Ação de Cobrança de RPV (Requisição de Pequeno Valor) contra Ente Público (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa cumprimento de sentença e requisição de pequeno valor contra a Fazenda Pública, conferindo título, rito, teto, cálculo e fase processual antes de preparar pedido de RPV.

## Quando usar

Quando houver crédito judicial exigível contra ente sujeito ao regime da Fazenda Pública e possível enquadramento em RPV, sem presumir teto, tempestividade ou autorização para renunciar ao excedente.

## Prompt

Examine o crédito e o rito antes de redigir. Prepare minuta de cumprimento de sentença ou expedição de RPV apenas no estágio cabível; se faltar pressuposto, indique lacuna ou providência sem inventar valor, pagamento ou decisão.

1. DADOS E TÍTULO. Identifique exequente e representação/sucessão, ente e personalidade jurídica, processo/juízo de origem, competência da execução, rito comum/JEF/Juizado da Fazenda Pública, título/acórdãos, trânsito em julgado e alcance, decisões de liquidação/impugnação, valor e data-base, pagamentos/descontos, titular de honorários e limites da obrigação. Não presuma que toda empresa pública ou dívida do ente siga o mesmo regime. Diferencie título judicial de extrajudicial (CPC910 exige análise própria). Não proponha nova ação de cobrança de título já executável sem justificar a via.

2. TETO E FRACIONAMENTO. Verifique CF100§§3–4/8, lei específica do ente, alterações e jurisprudência sobre marco temporal e aplicabilidade ao título antes de definir teto. Lei10259art17§1 remete ao limite do JEF (60salários mínimos); para Estados/DF e Municípios, examine lei própria e subsidiariamente ADCT87/Lei12153art13§3 (40/30salários mínimos), respeitado piso constitucional e âmbito. Não confunda competência do Juizado com teto local de RPV nem use salário mínimo de qualquer data sem fonte. Individualize credores e créditos juridicamente autônomos conforme regime; não divida artificialmente execução para misturar RPV/precatório. Não use Súmula252STJ: trata de correção do FGTS, não fracionamento de RPV. Questões de honorários, litisconsórcio, sucessão, créditos distintos ou parcelas incontroversas exigem fonte específica antes de concluir autonomia/enquadramento. Não converta superpreferência em RPV fracionada; confira Tema1156 quando pertinente.

3. RENÚNCIA. Se total superar teto, examine precatório e eventual faculdade de renúncia ao excedente nos dispositivos aplicáveis. Exponha valor perdido, saldo, alcance e alternativas; não presuma vantagem econômica nem inclua renúncia na minuta sem instrução específica do titular e poderes necessários. Não use renúncia fictícia/provisória seguida de cobrança do excedente.

4. CÁLCULO. No rito comum, observar CPC534: demonstrativo discriminado por credor, índices, taxas, termos inicial/final, eventual capitalização juridicamente permitida e descontos. Respeite título e regime temporal, EC113 com redação EC136/2025, atos atuais e decisões vinculantes aplicáveis. Diferencie fase anterior à requisição e posterior, natureza tributária/não tributária, ente, juros/atualização e período de graça, evitando soma indevida de Selic com outros encargos ou IPCA-E universal. ProvCNJ207/2025 e normasCJF/local deverão ser cotejados quanto ao âmbito, inclusive distinção entre precatório e RPV; não transponha regra específica de precatório sem fundamentação. Se faltar fonte decisiva, memória verificável ou dado, mantenha cálculo/enquadramento pendentes, sem total inventado. Honorários só conforme título e regime, sem percentual automático. CPC534§2 afasta multa523§1 contra Fazenda.

5. FASE E PRAZOS. No rito comum, CPC535 prevê30dias para impugnação, não para pagamento espontâneo. Confira intimação válida à representação, rito e calendário. Não impugnada ou rejeitadas as arguições, §3II prevê pagamento de obrigação de pequeno valor em2meses da entrega da requisição. JEF: Lei10259art17 prevê60dias da entrega; JuizadoFazenda: Lei12153art13 prevê prazo máximo60dias da entrega. Não trate2meses e60dias como sinônimos universais, nem conte automaticamente desde trânsito ou petição. Identifique prova do recebimento, vencimento e eventual depósito antes de afirmar inadimplemento. Não replique automaticamente todas etapas do CPC aos Juizados sem examinar compatibilidade e regras próprias. Parcela incontroversa, definitividade necessária e efeitos de impugnação exigem cotejo específico; não autorize requisição fundada apenas em condenação provisória.

6. PEDIDOS. Conforme fase comprovada, pedir processamento/demonstrativo e contraditório, decisão das questões pendentes e expedição de RPV somente quando cabível, com dados do beneficiário e destinatário corretos. O comando é dirigido à autoridade/fluxo competente para pagamento, não 'expedido diretamente ao exequente' como se ele fosse devedor. Não repetir intimação/expedição já cumprida. Se houver descumprimento comprovado, examine medida específica: Lei10259art17§2/Lei12153art13§1 preveem sequestro nos respectivos âmbitos; não transplante automaticamente para toda execução/conta pública. Fundamente alcance e quantia necessários, sem bloqueio preventivo compulsório ou movimentação por conta própria.

7. VALIDAÇÃO. Confira título, competência, rito, teto/lei/marco, memória, legitimidade e honorários, renúncia expressa se existente, intimações e comunicações. Documente fontes e pendências, sem garantir data de recebimento. Não protocole, renuncie, saque, transfira valores nem envie comunicações. Entregue minuta condicionada à revisão jurídica; não declare cálculo/caso ou toda legislação auditados.

## Dicas

• CPC535:30dias de impugnação; pagamento após requisição segue2meses no rito comum ou60dias nos Juizados, segundo dispositivo e prova de entrega.
• Súmula252STJ versa FGTS, não fracionamento. O teto depende da lei e marco aplicáveis; não calcular por tabela genérica.
• Renúncia ao excedente é decisão do titular, não providência automática do redator.
• Diferencie requisição de pequeno valor, superpreferência e precatório. Honorários/parcelas autônomas exigem exame próprio.
• Cálculos pósEC136 e normasCJF/CNJ/local precisam ser conferidos quanto ao âmbito de RPV; sem fonte essencial, não concluir total nem enquadramento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
