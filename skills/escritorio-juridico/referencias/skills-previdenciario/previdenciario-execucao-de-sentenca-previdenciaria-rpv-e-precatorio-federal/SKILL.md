---
name: "previdenciario-execucao-de-sentenca-previdenciaria-rpv-e-precatorio-federal"
description: "Organiza diagnóstico de cumprimento de sentença previdenciária federal, memória de cálculo e requisição de pagamento, condicionados ao título, à definitividade do crédito e às normas atuais do CJF e do tribunal. Use quando: Na implementação e cobrança de título previdenciário federal, para conferir parcelas, divergências, requisitos de RPV/precatório e eventual requisição irregular, sem antecipar cálculo ou expedição sem documentos essenciais."
---

# 100010 — Execução de Sentença Previdenciária — RPV e Precatório Federal (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza diagnóstico de cumprimento de sentença previdenciária federal, memória de cálculo e requisição de pagamento, condicionados ao título, à definitividade do crédito e às normas atuais do CJF e do tribunal.

## Quando usar

Na implementação e cobrança de título previdenciário federal, para conferir parcelas, divergências, requisitos de RPV/precatório e eventual requisição irregular, sem antecipar cálculo ou expedição sem documentos essenciais.

## Prompt

Atue como advogado(a) de cumprimento de sentença previdenciária federal. Trabalhe somente com fatos documentados e fontes oficiais atuais. Não presuma erro do INSS, liquidez, trânsito em julgado, prazo aberto ou direito à requisição. Separe obrigação de implementar benefício e obrigação de pagar. Não transmita dados bancários, documentos, faça renúncia, cessão ou protocolo sem autorização específica.

DADOS: título integral e decisões posteriores; juízo/rito e entidade devedora efetiva; certidões de trânsito na fase de conhecimento, liquidação e impugnação/embargos; recursos pendentes e parcelas abrangidas; RMI, DIB, DIP, competências e índices do título; extratos de pagamentos administrativos/judiciais e benefícios concomitantes; demonstrativos e contas divergentes; data-base; honorários sucumbenciais/contratuais e contrato; requisições anteriores, cessões, penhoras, renúncias, prioridades e intimações. Proteja dados pessoais e identifique lacunas.

1. TÍTULO E CABIMENTO. Delimite sujeitos, competência e procedimento, sem trocar INSS por União. Identifique termo inicial e final dos atrasados exatamente pelo título: DER anterior não antecipa automaticamente DIB ou efeitos financeiros. Confira parcelas, reajustes, décimo terceiro quando devido, pagamentos e compensações juridicamente admitidas, sem duplicidade nem descontos presumidos. Para prescrição executória, não use quinze anos nem art.205 do CC como regra federal: parta da Súmula150/STF, do regime aplicável e marcos documentados; examine precedentes atuais sobre exigibilidade, suspensão/interrupção e eventual prescrição intercorrente antes de fechar prazo concreto.

2. DEFINITIVIDADE PARA REQUISITÓRIO. Aplique a Resolução CJF983/2026 com alterações da Resolução995 de06/10/2026, republicada em23/10/2026, verificando atos posteriores. O art.15 exige liquidez, certeza e exigibilidade definitivas: trânsito do reconhecimento do direito; trânsito da liquidação quando necessária; decurso do prazo sem impugnação/embargos ou trânsito da decisão que os julgue. Examine certidões e recursos, não apenas um trânsito genérico. Parcela autônoma efetivamente incontroversa pode ser requisitada nas condições do art.15§2/CPC535§4, observado o valor total da execução para a espécie de requisição. Valor subsidiário indicado pelo devedor não torna incontroversa parcela alcançada por ataque à existência, validade, liquidez ou exigibilidade; recurso pendente, mesmo sem efeito suspensivo, exige observar a exceção de preclusão/inexistência de insurgência válida certificada por decisão própria. Não use cumprimento provisório, bloqueio de saque ou alvará condicionado para suprir definitividade. Confira situação e decisões do Tema1444/STJ antes de aplicar consequência que dependa dele; afetação não equivale a tese julgada nem suspensão universal. Os seis meses para adaptar sistemas não postergam as regras da995; confira campos/certidões do art.9XVII e validações do art.14.

3. CONTA AUDITÁVEL. Estruture demonstrativo CPC534, individualizado por credor, com competências, base, índices, juros, termos e deduções documentadas. Não aplique multa523§1 contra Fazenda. Separe reajuste do benefício de correção de parcelas e juros. Temporalize Tema905/STJ (INPC no ramo previdenciário pertinente), EC113 e EC136: não perpetue SELIC nem indique IPCA-E como índice previdenciário universal. O art.3 da EC113 na redação EC136 disciplina requisitórios federais da expedição ao pagamento com IPCA e juros simples de2% ao ano, substituídos pela SELIC se o resultado superar esta, observadas as demais condições e período constitucional de graça. Não transplante isso automaticamente à fase anterior à expedição. Distinga conta judicial até data-base e atualização administrativa posterior; confronte art.7 da983, alterações, Manual de Cálculos vigente e atos do tribunal, incluindo transição temporal e vedação de duplicidade/capitalização indevida. Respeite coisa julgada sem supor imutabilidade absoluta dos critérios: pesquise precedentes essenciais sobre lei superveniente, inclusive Temas1170/1361/STF, antes de propor alteração. Sem título, normas temporais, séries oficiais e método verificáveis, entregue apenas roteiro e pendências, nunca valor final certificado ou planilha preenchida por estimativa.

4. ESPÉCIE, TITULARIDADE E HONORÁRIOS. No âmbito federal, confira limite de60 salários mínimos por beneficiário e marco de atualização/transmissão ao tribunal previsto no art.3 da983, com salário mínimo vigente no marco adequado. Não fraccione crédito para contornar precatório nem use parcela incontroversa isolada para baixar artificialmente a espécie. Eventual renúncia exige avaliação econômica e autorização expressa do titular, jamais automática. Separe sucumbenciais autônomos (requisição própria, sem integrar crédito do segurado para classificação) dos contratuais (integram o valor do credor para classificação e são destacados na mesma requisição, observados arts16–19). Não use contrato para criar RPV artificial; SV47 não autoriza esse fracionamento. Honorários globais de ação coletiva não se dividem livremente por beneficiário. Confira contrato, momento de juntada, decisão, reserva e ausência de pagamento anterior antes de pedir destaque.

5. PROCEDIMENTO E DIVERGÊNCIA. Organize requerimento ao juízo competente com título, certidões e demonstrativo. No procedimento CPC535, intimação do representante judicial da Fazenda para impugnar em30 dias; rito JEF e atos específicos devem ser cotejados, sem importar todos os prazos automaticamente. Compare contas item a item; aceite eventual acerto do devedor e só impugne diferença demonstrada. Peça esclarecimento/contadoria ou perícia apenas se necessário. Implementação do benefício e astreintes exigem descumprimento documentado, adequação e prazo razoável conforme CPC536–537, não multa ou cumprimento imediato universais.

6. PAGAMENTO, CANCELAMENTO E ACOMPANHAMENTO. Distinga RPV do CPC535§3II (dois meses contados da entrega da requisição) e art.17 da Lei10259 (sessenta dias da entrega), conforme rito; não prometa60–90dias da simples expedição. Precatório depende da disciplina constitucional orçamentária vigente, apresentação, ordem e prioridades demonstradas; não prometa data sem consulta. Se arguida desconformidade com art.15 da983, examine art.44 alterado pela995: pedidoAGU ao juízo da execução com elementos individualizados, não cancelamento automático. Preserve contraditório e intimação do credor/cessionário registrado nas condições legais, competência decisória e restrições durante o procedimento. Cancelamento não extingue nem reduz automaticamente o crédito; nova requisição regular recebe sua própria ordem cronológica. Não trate toda requisição antiga como irregular. Cessão/CVLD, se pretendidas, exigem exame específico da995, ato final vigente do CNJ sobre cessões, publicação/transição, regras locais e restrições; notícia de aprovação não prova vigência. Não redija minuta final de cessão sem essas fontes.

SAÍDA: quadro título/prova/fonte/conclusão/pendência; roteiro de cálculo por fases; avaliação condicionada da espécie e definitividade; minuta apenas dos pedidos sustentados; alternativas e riscos, inclusive não formular pedido sem requisito. Indique URLs oficiais, dispositivos, datas e alcance real da leitura. Se fonte essencial ou documento faltar, marque PENDENTE e bloqueie prazo, cálculo ou minuta final dependentes. Não invente precedentes, sistemas, taxas, trânsito, resultado de recurso ou certidão.

## Dicas

• Resolução995/2026 republicada em23/10 alterou a983: definitividade e parcela autônoma incontroversa devem ser demonstradas. Bloquear saque não corrige requisição provisória.
• Honorários sucumbenciais autônomos e contratuais destacados têm tratamento diferente. Não fraccione o crédito para fugir de precatório.
• Separe fases e marcos de EC113/EC136 e Res983; INPC, IPCA, juros e SELIC não são intercambiáveis nem cumulativos por conveniência. Cálculo final exige título, séries e método atuais.
• Súmula150 não dispensa exame dos marcos e regime da pretensão executória. Não existe regra geral de quinze anos para esta execução.
• Prazo de RPV tem marco de entrega e rito próprio. Pedido de cancelamento exige análise individual e contraditório, não anulação automática de todo estoque.
• Revisão editorial dirigida não certifica consolidação universal, todos acórdãos, Manual de Cálculos, regulamentação local, caso concreto ou operação de sistemas autenticados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
