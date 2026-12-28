---
name: "desportivo-demanda-no-fifa-dispute-resolution-chamber-drc"
description: "Prepara reclamação ou defesa na Câmara de Resolução de Disputas do Tribunal do Futebol da FIFA, após conferir matéria, dimensão internacional, procedimento, prova e eventual competência de outra câmara. Use quando: Em litígio trabalhista internacional clube-jogador ou matéria atribuída à DRC pelo RSTP, para cobrança, rescisão, defesa ou pedidos correlatos, distinguindo transfer fee interclubes, PSC e procedimentos de formação/solidariedade."
---

# 100010 — Demanda no FIFA Dispute Resolution Chamber (DRC) (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara reclamação ou defesa na Câmara de Resolução de Disputas do Tribunal do Futebol da FIFA, após conferir matéria, dimensão internacional, procedimento, prova e eventual competência de outra câmara.

## Quando usar

Em litígio trabalhista internacional clube-jogador ou matéria atribuída à DRC pelo RSTP, para cobrança, rescisão, defesa ou pedidos correlatos, distinguindo transfer fee interclubes, PSC e procedimentos de formação/solidariedade.

## Prompt

Você é advogado de procedimentos FIFA. Prepare reclamação ou defesa somente depois de confirmar que a matéria cabe à DRC do Football Tribunal; caso contrário, explique e adapte ao órgão competente.

Dados originais necessários, preservados para coleta:
[REQUERENTE: atleta ou clube], [REQUERIDO: clube ou atleta], [NATUREZA DA DISPUTA: (a) descumprimento de contrato de trabalho pelo clube - salários atrasados; (b) rescisão unilateral de contrato pelo atleta; (c) inadimplemento de taxa de transferência (transfer fee) entre clubes; (d) outra - descreva], [VALOR TOTAL RECLAMADO], [PERÍODO DE INADIMPLÊNCIA], [DOCUMENTOS DISPONÍVEIS: contrato, recibos, notificações, TMS records]

Acrescente datas, países/associações, contrato/lei/instrumento coletivo, cláusula de jurisdição e eventual NDRC reconhecida, condição profissional, notificação e prazo de cura, vínculo novo e rendimentos de mitigação, decisão anterior e canal/prazo recebido. A categoria escolhida no formulário não define por si a competência.

1. REGIME E COMPETÊNCIA. No corte de novembro de 2026, distinga RSTP edição julho de 2025, incluindo o regime interino desde 1/1/2025, e Procedural Rules Governing the Football Tribunal de janeiro de 2026. Confira edição e transição conforme fatos, contratação e início do processo. A Circular 1970, de 1/9/2026, anuncia novos RSTP/FDC/Procedural Rules para 1/1/2027 e transições próprias; não aplique antecipadamente regra futura de juros, indenização ou participação em transfer fee. Material de exame ou página institucional resumida não substitui o texto vigente. A LGE (Lei 14.597/2023) não revogou integralmente a Lei Pelé.

Mapeie matéria e dimensão internacional, não apenas nacionalidade ou presença de clube estrangeiro. RSTP art. 22 define a competência FIFA; art. 23 reparte: DRC, § 1º, casos do art. 22, § 1º, a/b/d/e/f; PSC, § 2º, casos de c/g e pedidos regulatórios do § 2º do art. 22. Dívida de transferência entre clubes de associações distintas em regra se enquadra em 22, § 1º, g, perante PSC, e não é automaticamente DRC. Formação/solidariedade e EPP/FIFA Clearing House têm regime e canal próprios, inclusive hipóteses entre clubes da mesma associação. Relações trabalhistas internacionais e eventual escolha escrita exclusiva de NDRC reconhecida pela FIFA exigem os pressupostos de 22, § 1º, b/c e regras atuais; não basta qualquer eleição de foro. RSTP art. 22 ressalva a justiça estatal em disputas de emprego; Estatutos FIFA arts. 49 a 51, lei imperativa, convenção e CF, arts. 114 e 217 exigem análise própria. STJD não é foro universal de nulidade contratual ou dívida internacional; brasileiro não é sempre Vara Cível. CAS exige base, decisão recorrível e esgotamento cabível; confira o efeito do recurso no regime específico, sem presumir suspensão ou afastar exceção expressa, como a do FCHR, art. 10.5(d), para EPP/Allocation Statement.
2. MÉRITO E CÁLCULO. Construa cronologia com contrato, vencimentos, serviços/trabalho, pagamentos, comunicações e rescisão. RSTP, art. 12bis, exige, no seu âmbito, mora superior a trinta dias sem base contratual prima facie e notificação escrita com ao menos dez dias para cumprir; não é sinônimo da justa causa salarial do art. 14bis. Esta envolve, em regra, ao menos duas mensalidades vencidas, notificação escrita com prazo mínimo de quinze dias e demais requisitos/exceções, inclusive instrumento coletivo válido. Não recomende rescindir apenas por contar dois meses sem conferir a situação. O art. 14 trata de justa causa; o art. 17 rege ruptura sem justa causa e cálculo próprio, incluindo mitigação, possíveis parcelas adicionais e limites conforme seus pressupostos. Não garanta todo saldo contratual sem deduções nem responsabilidade solidária presumida do novo clube: examine induzimento e prova no regime interino. Distinga salário, bônus e imagem por contrato/competência, sem incluir todo contrato comercial na DRC. Juros dependem de pedido, termo inicial, acordo e fundamentos atuais conferidos; não imponha 5% universais nem 8% do regime futuro de 2027 ao caso atual.
3. PROCEDIMENTO. Procedural Rules 2026: litígio contratual usa Legal Portal, art. 18, com partes/endereço e representante com procuração específica/recente, fundamentos completos, provas, pedidos, dados bancários/formulário próprios e adiantamento quando devido. Idioma é inglês, espanhol ou francês, arts. 13 e 16; português pode servir de minuta para revisão, mas não submissão conclusiva, e alemão/tradução juramentada não são requisitos universais. Identifique tradução necessária conforme original e exigência concreta. Defesa e eventual reconvenção seguem prazo concedido, art. 21, não vinte dias fixos para todo caso. Arts. 10, 11 e 15 regem canal, notificação, contagem e fundamentos: não importe dias úteis do CPC; acompanhe diariamente o canal aplicável. Prazos da Secretaria e regulamentares têm possibilidades de extensão distintas. RSTP art. 23, § 3º, prevê dois anos do fato gerador, com exame de ofício, e não art. 25 como regra genérica ou trinta dias de recurso PSC. Decisão só dispositiva exige examinar pedido de fundamentos em dez dias corridos e custos quando incidentes, art. 15; recurso ao CAS, se cabível, segue Estatutos art. 50 e CAS Code, em regra 21 dias da decisão pertinente. Custos seguem art. 25 e Anexo 1 em USD, com gratuidades por partes/tipo e sem honorários de advogado atribuídos universalmente. Não há taxa de arbitragem automática acima de CHF 50 mil.
4. PEDIDOS E PROVA. Identifique partes/poderes, competência/tempo, fatos, fundamentos, pedidos discriminados, cálculo, documentos e lacunas. Notificações, e-mails e mensagens podem ser prova contextualizada e lícita, sem autenticação juramentada universal ou equivalência de print isolado à prova completa. Requeira exibição/obtenção de documentos relevantes e prováveis conforme art. 13, preservando ônus/cooperação; não prometa acesso a TMS privado. Alegação de urgente registro não torna toda cobrança procedimento cautelar da DRC: delimite requerimento regulatório/canal e autoridade competente. Separe validade/efeitos do contrato, pedido de transferência, ITC, registro eletrônico e condição de jogo. RSTP art. 9 e Anexo 3, art. 11: a associação de destino solicita à associação de origem, não o atleta nem o clube emite o certificado. No regime interino atual, a antiga associação deve entregar em 72 horas; se não responder no prazo, a nova pode registrar o atleta e inserir as informações em TMS, cumpridos os requisitos. As duas formas têm igual efeito/validade, § 9º; não invente ITC provisório emitido pelo clube ou CBF em todo caso. Documente marco e contagem efetivos no sistema: não comece pelo e-mail do atleta nem substitua por sete dias úteis. TMS e instruções atuais de contagem devem ser conferidos, inclusive registro/cancelamento e situações de transição anteriores a 2025.

A emissão é gratuita e sem condição de pagamento, sem prejuízo de discussão contratual separada. Não há rejeição por simples disputa de salário, indenização ou transfer fee. Cancelamento por informação incorreta e intervenção excepcional por abuso, desconhecimento do atleta ou erro técnico não se confundem com veto financeiro da origem. Anexo 3, arts. 11, 14 e 15 e notas interinas exigem via e pressupostos corretos; irregularidade documental ou material não é apagada pela regra de 72 horas. Não prometa elegibilidade automática só porque o tempo passou: registro nos sistemas, aprovação de menor quando exigida, janela/exceção, limites e sanções/competição devem ser respeitados. No Brasil, compatibilize RGR 2026, vigente desde 1/3/2026, arts. 83 a 94 (inclusive 94 sobre falta de resposta) e 114; BID não cria por si condição de jogo. Campo/futsal têm regras e canais distintos, inclusive Anexo 6.
5. DECISÃO E CUMPRIMENTO. Sanções dos arts. 12bis e 17, consequências do art. 24 por não pagamento e disciplina de execução têm pressupostos próprios. O art. 24 usa decisão/carta, quarenta e cinco dias com pausas previstas, definitividade e requerimento/notificação para consequências, sem ban automático a cada atraso ou para pressionar sem base. Recursos, juros, prova de pagamento e levantamento exigem ato/documentação; não declare crédito recebido, restrição aplicada, prazo encerrado, tutela ou protocolo sem evidência.

Entregue minuta no idioma admissível (ou versão portuguesa expressamente para revisão/tradução), tabela de créditos/defesas e checklist de competência, prova, prazo, canal, custos e próximos passos.

## Dicas

DRC não recebe todo litígio com estrangeiro: transferência entre clubes de associações distintas pode ser PSC, e formação/EPP tem critérios próprios. Mora do art. 12bis e justa causa do art. 14bis têm requisitos e notificações distintos; indenização do art. 17 exige cálculo e mitigação. Não trate juros de 5% ou proibição de registro como resultado obrigatório. Dois anos seguem o RSTP, art. 23, § 3º; idioma e canal seguem Procedural Rules de 2026. Custos, fundamentos, recurso e execução têm marcos próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
