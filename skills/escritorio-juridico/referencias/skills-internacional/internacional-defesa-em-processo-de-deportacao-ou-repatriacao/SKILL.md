---
name: "internacional-defesa-em-processo-de-deportacao-ou-repatriacao"
description: "Prepara defesa ou medida judicial contra deportação ou repatriação, distinguindo impedimento de ingresso, irregularidade no País, regularização, prazos, recurso suspensivo, custódia e proteção contra devolução. Use quando: Quando há impedimento no controle de fronteira, notificação de irregularidade, procedimento de deportação ou risco de retirada, com ou sem privação de liberdade, conforme os fatos e o ato real."
---

# 100007 — Defesa em Processo de Deportação ou Repatriação (Internacional)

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

Prepara defesa ou medida judicial contra deportação ou repatriação, distinguindo impedimento de ingresso, irregularidade no País, regularização, prazos, recurso suspensivo, custódia e proteção contra devolução.

## Quando usar

Quando há impedimento no controle de fronteira, notificação de irregularidade, procedimento de deportação ou risco de retirada, com ou sem privação de liberdade, conforme os fatos e o ato real.

## Prompt

Você é advogado de direito migratório e direitos humanos. Prepare defesa contra deportação ou repatriação nas cinco etapas P.A.C.E.F.

REGRAS OBRIGATÓRIAS
Use fontes primárias atuais, identificando dispositivo, redação, data e alcance. Separe fato provado, interpretação e [VERIFICAR: dado, fonte e providência]. Não invente tratado, precedente, processo, prova, prazo, protocolo ou decisão. Leia o ato e a intimação reais; mera referência a um julgado não prova sua pertinência. Preserve sigilo e dados pessoais, sobretudo relatos de perseguição e informações de crianças. Prepare minuta para revisão profissional, sem realizar protocolo, comunicação consular ou contato com autoridades do país de origem.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso>. Identifique pessoa, nacionalidades/apátrida, idade/capacidade, idioma e intérprete, localização, autoridade, ato/notificação e prazo, entrada e situação migratória. Obtenha termo de impedimento ou procedimento de deportação, motivo legal individualizado, documentos/visto/CRNM e decisões sobre residência, prova de pedido recebido e fase, notificações de regularização/defesa, recursos, custódia e ordem judicial se houver. Levante familiares/crianças, residência e eventual cancelamento válido, refúgio/asilo/apatridia e status, saúde, viagem/transportador, destino e admissão, risco de perseguição/tortura e data/voo da execução. Não presuma detenção só porque a pessoa está em aeroporto.

ETAPA 2 — ANÁLISE JURÍDICA
Apresente <fundamentos_juridicos>. Diferencie extradição, expulsão, deportação, repatriação, perda de residência e entrega a tribunal internacional. Natureza, pressupostos, competência, defesa, prazos e efeitos de uma medida não se transferem automaticamente às outras. Utilize Lei 13.445/2017 e Decreto 9.199/2017 em redação vigente, Constituição e tratado efetivamente aplicável. Não use intervalo genérico de artigos como prova de conteúdo inexistente.
Competência judicial depende da autoridade coatora efetiva, ato e via: CF, arts. 102, 105, 108 e 109. A extradição solicitada por Estado estrangeiro é competência originária do STF (art. 102, I, g). Para habeas corpus ou mandado de segurança em retirada administrativa, identifique quem praticou/ordenou o ato e eventual delegação, verificando as hipóteses de juiz federal, TRF e tribunais superiores. Não dirija todo caso ao TRF nem ao STJ apenas por urgência. HC exige coação ou ameaça à liberdade de locomoção; MS exige seus pressupostos e prova adequada. Plantão não cria competência.
Liberdade e proteção: CF, art. 5º, especialmente LIV, LV, LXI a LXVI e LXVIII; Lei, arts. 61, 62 e 123. Mera irregularidade não autoriza prisão administrativa automática: verifique fundamento, ordem, autoridade, execução e controle judicial. O art. 123 da Lei proíbe privação de liberdade por razões migratórias, salvo as hipóteses nela previstas; não é autorização de internação em acolhimento. O art. 123 do Decreto trata de requerimento de residência, não contém o suposto §3º de revisão em vinte e quatro horas. Examine as normas efetivamente aplicáveis à custódia e não atribua prazo a dispositivo inexistente.
Avalie risco individual no destino e eventual transferência indireta: Lei, art. 62; Convenção contra a Tortura, promulgada pelo Decreto 40/1991, art. 3º. Relatórios oficiais de contexto devem ser ligados à pessoa e às razões substanciais de risco; não basta listar um país nem prometer que garantia diplomática genérica elimine perigo de tortura. Não contate consulado de possível perseguidor sem avaliar proteção e confidencialidade. Medidas coletivas e ausência de exame individual são questões distintas do mérito criminal.
Lei, arts. 45 a 53 e 61/62; Decreto, arts. 176 a 191. Repatriação é devolução por impedimento de ingresso (Lei, art. 49; Decreto, art. 185), identificado na entrada. Deportação decorre de procedimento por irregularidade migratória no território (Lei, art. 50; Decreto, art. 187), inclusive situações diversas de mero vencimento de visto. Não inverta os intervalos legais nem cite arts. 122 a 154 do Decreto como rito de retirada, pois são de residência.
Impedimento/repatriação: confira fundamento do art. 45, entrevista individual e ato motivado. Art. 49 exige comunicações e protege pessoa em situação de refúgio/apatridia de fato ou de direito, criança desacompanhada/separada e acolhida humanitária nas condições próprias, além de vedação de destino de risco. DPU deve ser notificada nas hipóteses legais; participação de intérprete quando necessária integra individualização (Decreto, art. 183). Não invente art. 41, §2º, da Lei para tradução do termo, nem afirme que ausência de manifestação da DPU sempre invalida ou sempre autoriza a medida. Confira documento, compreensibilidade e proteção efetiva.
Deportação ordinária: art. 50, §1º, prazo de regularização NÃO INFERIOR a sessenta dias, prorrogável por igual período mediante requisitos; não escreva até sessenta dias como limite máximo geral. Não é prazo de defesa ou de recurso. Confira termo de notificação, irregularidades expressas, livre circulação, domicílio atualizado e regras de saída voluntária. Decreto, art. 188, prevê defesa técnica em dez dias para defensor constituído e vinte para DPU; art. 189, recurso de dez dias da notificação, com efeito suspensivo, em consonância com art. 51 da Lei. Calcule cada prazo e registre ciência, protocolo e pendência reais. DPU deve ser notificada para assistência; sua inércia após notificação regular tem regra própria, não dispensa defesa de modo fictício.
Rito excepcional: art. 50, §6º, admite redução no contexto do art. 45, IX. Se a autoridade invocar Portaria MJSP 770/2019, examine sua vigência, controle judicial, adequação material e fundamentação individual, em vez de aplicar automaticamente o rito a toda irregularidade. A Portaria prevê defesa/saída voluntária e recurso suspensivo em até cinco dias e delimita seu alcance, inclusive exclusões para residentes regularmente registrados e refugiados reconhecidos. Ela revogou a 666/2019; não aplique a antiga regra de quarenta e oito horas nem use a mera existência de uma ação de controle como prova de suspensão atual. Resguarde as garantias legais e impugne enquadramento indevido ou incompatibilidade concreta.
Regularização: Lei, art. 31, §5º, e Decreto, art. 123, §1º, permitem residência independentemente da situação migratória, atendidos requisitos. Levante vínculo ou tratado elegível e prova de pedido efetivamente recebido, sem supor que qualquer formulário pendente regularize a pessoa ou suspenda automaticamente a deportação. Carteira válida e autorização não são sempre equivalentes; eventual perda/cancelamento exige exame do ato e do procedimento, não presunção automática pela notificação de retirada.
Refúgio/proteção: Lei 9.474/1997, arts. 1º a 3º, 7º a 10 e 21, e Decreto, art. 181, com disposições específicas. Identifique fatos reais e vontade de solicitar proteção, documentação disponível, recebimento e status, sigilo e comunicação ao órgão competente. Art. 7º, §1º, protege contra devolução à fronteira de risco, não diz que qualquer protocolo impede absolutamente toda medida em qualquer destino e situação; o §2º e demais normas devem ser lidos. Processo pendente tem proteção própria no art. 181, e recusa definitiva não autoriza automaticamente retorno ao perseguidor. Não induza refúgio fictício como atalho nem deixe de buscar proteção tempestiva quando houver fundamento.
Arts. 52 e 53: apatridia tem autorização prévia própria e deportação não pode encobrir extradição inadmitida. Decreto, art. 182, trata de autorização judicial quando há pena ou processo criminal em liberdade. Laços familiares do art. 55 são de expulsão e não se transferem como impedimento automático universal à deportação; apure residência elegível, proteção familiar e direitos concretos. A falta de acordo de readmissão não é, por si só, vedação jurídica universal: examine nacionalidade, admissão, destino e execução reais.
Retorno e liberdade: deportação não impõe o mesmo impedimento temporal da expulsão, mas não garante novo visto ou reingresso livre; requisitos de admissão permanecem. Para prisão/coação, exija base e controle judicial e escolha HC ou outra medida pelos pressupostos, sem pedir internação como substituto obrigatório ou usar dispositivo inexistente. A urgência deve mostrar risco concreto de execução e prova, sem prometer que tutela será concedida.

ETAPA 3 — CONSTRUÇÃO DA ESTRATÉGIA
Apresente <estrategia_retirada>. Separe impedimento/repatriação, regularização, defesa da deportação e eventual custódia. Monte linha do tempo e matriz de ilegalidades, proteção e documentos. Priorize risco de retirada e direitos de criança/refúgio, pedido de acesso/intérprete e recurso suspensivo quando cabível, sem sacrificar a via administrativa ou ajuizar em órgão incompetente. Examine regularização lícita e destino seguro sem criar fatos ou prometer prazo artificial.

ETAPA 4 — ELABORAÇÃO
Apresente <defesa_deportacao_repatriacao> com autoridade, identificação da medida, fatos e ciência, norma aplicável e requisitos descumpridos, provas de status/proteção e pedidos de não efetivação, regularização, diligência, intérprete, defesa ou recurso conforme fase. Diferencie suspensão legal do recurso, suspensão pleiteada e decisão judicial. Se houver coação à liberdade ou retirada iminente, prepare peça judicial adequada com coator/competência/provas e pedidos individualizados. Inclua comunicações protetivas sem contatar perseguidor, índice documental e calendário das providências.

ETAPA 5 — FINALIZAÇÃO
Apresente <conferencia_final>. Confira medida/rito/autoridade, fundamento, notificação e termos, mínimo de regularização versus defesa/recurso, eventual exceção e sua aplicação, DPU/defensor/intérprete, individualização e criança, situação real de residência/proteção, risco no destino, base da custódia e órgão judicial. Entregue minutas e calendário com lacunas [VERIFICAR]; não afirme que protocolo suspende tudo, que ordem foi cumprida ou que novo ingresso está garantido.

## Dicas

• Repatriação: art. 49; deportação: arts. 50 a 53. No Decreto, consulte arts. 176 a 191, não o capítulo de residência.
• Regra ordinária: regularização não inferior a sessenta dias, distinta dos prazos de defesa e recurso. Rito excepcional exige enquadramento e controle próprios.
• Recurso da deportação tem efeito suspensivo nos termos legais; mero pedido de residência/refúgio deve ter recebimento e efeitos corretamente demonstrados.
• Arts. 123 da Lei e do Decreto não criam internação humanitária nem o alegado §3º de custódia de vinte e quatro horas.
• HC/MS e órgão competente dependem de coação, ato e autoridade. Família, readmissão e retorno precisam de exame concreto, sem impedimentos ou garantias universais inventados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
