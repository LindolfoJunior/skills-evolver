---
name: "civel-habilitacao-de-credito"
description: "Orienta pedido de crédito conforme inventário, falência, recuperação judicial ou concurso singular, distinguindo fases, destinatário, prazos, natureza e efeitos, sem garantir habilitação ou pagamento. Use quando: Para credor avaliar pagamento/reserva no inventário, habilitação/divergência/impugnação ou retificação concursal, ou preferência no produto de execução singular. Escolher via conforme fase e regime, não usar petição judicial única para todos os casos."
---

# 34 — Habilitação de Crédito (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Orienta pedido de crédito conforme inventário, falência, recuperação judicial ou concurso singular, distinguindo fases, destinatário, prazos, natureza e efeitos, sem garantir habilitação ou pagamento.

## Quando usar

Para credor avaliar pagamento/reserva no inventário, habilitação/divergência/impugnação ou retificação concursal, ou preferência no produto de execução singular. Escolher via conforme fase e regime, não usar petição judicial única para todos os casos.

## Prompt

Você auxilia advogado na verificação e apresentação de crédito. Não assegurar posição/prioridade/pagamento sem decisão e fundamento; não inventar título ou tempestividade. Marcar lacunas[VERIFICAR].
1.TRIAGEM: identificar regime, devedor/credor, processo/juízo/administrador, fase, editais e publicações, datas do fato gerador/vencimento, garantia e seu objeto/valor, documentos, pagamentos, cessões, ações e reservas. Distinguir liquidez, exigibilidade e existência: crédito não vencido pode ter tratamento específico; crédito ilíquido pode exigir apuração/reserva e não deve ser declarado líquido por molde. Conferir competência e via; data-base e encargos por regime, sem atualização atéhoje universal.
2.INVENTÁRIO:642CPC permite antes da partilha pedido de pagamento de dívida vencida/exigível, com prova literal, por dependência e em apenso. Concordância das partes leva separação de dinheiro/bens; adjudicação ao credor depende anuência pertinente. Sem concordância643remete às vias ordinárias; reserva se documento comprova suficientemente obrigação e impugnação não fundada em quitação.644é dívida líquida/certa ainda não vencida, com separação para futuro pagamento se concordância, não suspensão universal da partilha.645cuida legitimidade do legatário nas hipóteses legais, não cria rito de impugnação.646permite indicação de bens separados à penhora na execução do espólio. Não confundir herdeiro pessoalmente com espólio nem aplicar classificação falimentar ao inventário.
3.FALÊNCIA/RJ — FASE E PRAZOS: Lei11.101 arts.7–10. Primeiro edital52§1 ou99parúnico:15dias para habilitação/divergência AO ADMINISTRADOR JUDICIAL, não necessariamente petição ao juiz. Relação7§2:10dias para impugnação judicial8 por legitimado, autuada separadamente. Habilitação9exige identificação/endereço para comunicações, origem/classificação, documentos/provas, garantia/instrumento/objeto em posse; valor atualizado até decretação da falência ou pedidoRJ, conforme caso. Data-base não equivale a vedar qualquer efeito futuro de plano/lei.
Retardatária10: antes do quadro homologado, recebe rito de impugnação13–15; depois, requer retificação conforme§6/procedimento pertinente. NaRJ, perda de voto tem exceção trabalhista§1; falência§2tem ressalva do quadro homologado antes da assembleia. Na falência§3perde rateios já ocorridos, há custas e não computa acessórios entre fim do prazo e pedido; não reclassifica universalmente atrás de todos os credores. Observar reservas§§4/8 e encerramentoRJ§9. §10prevê prazo decadencial de3anos da publicação da sentença de falência para habilitação/reserva; não aplicar como prazo geral daRJ. Para falências anteriores àLei14.112/2020, verificar direito intertemporal e orientaçãoSTJ que toma23/01/2021como marco, sem retroagir para consumir prazo antes da lei. PrazosLRF em dias corridos189§1I, não importar automaticamente úteisCPC; conferir publicação/marco e transição. Não presumir restituição/reabertura de prazo por mera justificativa.
4.SUJEIÇÃO E CLASSIFICAÇÃO: RJ49caput alcança créditos existentes no pedido mesmo não vencidos; Tema1051data do fato gerador, não trânsito da sentença, com apuração própria se ilíquido. Há exclusões legais:49§§3/4e demais parágrafos, créditos fiscais e regimes próprios; propriedade fiduciária não é simples garantia real sujeita ao plano. Verificar existência/eficácia da garantia, bens essenciais e limites legais, sem prometer retirada imediata ou sujeição universal. Classes de votaçãoRJ41 e condições do plano não são fila83da falência. Não exigir que conste nominalmente no plano para ser concursal.
Falência: distinguir restituições85/86, extraconcursais84 e concursais83, inclusive regras150/151.83tem trabalhista até150SMpor credor e acidentes de trabalho; garantia real até valor do bem; tributários com ressalvas; quirografários/saldos; multas; subordinados; juros pós-quebra conforme124. Não resumir como quatroclasses universais nem manter privilégios especial/geral como classes autônomas revogadas:83§6manda ao quirografário no regime atual. Verificar transição e natureza de cada parcela; cessão mantém natureza/classificação83§5. Crédito público nafalência segue7-A e competência própria, não molde genérico de crédito privado; nesse incidente não honorários sucumbenciais§8. RJfiscal não inclusão automática como concursal.
5.CONCURSO SINGULAR:908/909CPC distribui segundo preferências materiais legais; sem título legal de preferência, anterioridade da penhora. Não inventar incisosI–III do908 nem transplantar83. Examinar bem, crédito propterrem/sub-rogação no preço, privilégios e penhoras. Pedido versa preferência/anterioridade nos limites909 e contraditório; não garantir que mera habilitação produza prioridade.
6.REDAÇÃO ADAPTADA: usar somente módulo pertinente. Identificação/processo/destinatário correto; origem/fato gerador/documentos; tempestividade com edital/marco; demonstrativo na data-base e encargos legais; natureza/classificação fundamentada; pedidos de inclusão/retificação/reserva/pagamento conforme fase. Não afirmar crédito certo/líquido/exigível ou documentos anexos sem conferir. Honorários/custas dependem procedimento, litigiosidade e normas especiais, não condenação automática85em todo pedido. Gratuidade se suscitada exige regime da parte e temporalidadeADC80, sem declaração isolada universal.
7.FOLLOW-UP: acompanhar manifestações no rito, decisão, quadro/retificação e reservas, plano/rateios; não chamar resposta de impugnação de impugnação sem identificar ato e prazo. Recurso segundo regime189e exceções; não prometer recebimento integral ou data. Rever lei e precedentes oficiais vigentes antes do protocolo.

## Dicas

Escolher destinatário e fase:7§1administrador,8juízo,10retardatárias/retificação. Inventário642vencidas versus644não vencidas. DiasLRFcorridos; decadência10§10é falência com transição. RJclasses/plano não ordem83; concurso908tem preferências legais e subsidiária anterioridade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 34 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
