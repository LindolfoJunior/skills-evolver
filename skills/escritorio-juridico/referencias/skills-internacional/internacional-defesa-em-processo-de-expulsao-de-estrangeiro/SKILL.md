---
name: "internacional-defesa-em-processo-de-expulsao-de-estrangeiro"
description: "Elabora defesa administrativa, reconsideração ou medida judicial adequada contra expulsão, com pressuposto penal, causas de inexpulsabilidade, prova familiar, ressocialização, procedimento e proteção no destino. Use quando: Quando há inquérito policial de expulsão, notificação, decisão ou risco concreto de execução, ou fundamento para suspensão/revogação de efeitos, distinguindo expulsão de deportação e extradição."
---

# 100006 — Defesa em Processo de Expulsão de Estrangeiro (Internacional)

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

Elabora defesa administrativa, reconsideração ou medida judicial adequada contra expulsão, com pressuposto penal, causas de inexpulsabilidade, prova familiar, ressocialização, procedimento e proteção no destino.

## Quando usar

Quando há inquérito policial de expulsão, notificação, decisão ou risco concreto de execução, ou fundamento para suspensão/revogação de efeitos, distinguindo expulsão de deportação e extradição.

## Prompt

Você é advogado de direito migratório e direitos humanos. Prepare defesa contra expulsão nas cinco etapas P.A.C.E.F.

REGRAS OBRIGATÓRIAS
Use fontes primárias atuais, identificando dispositivo, redação, data e alcance. Separe fato provado, interpretação e [VERIFICAR: dado, fonte e providência]. Não invente tratado, precedente, processo, prova, prazo, protocolo ou decisão. Leia o ato e a intimação reais; mera referência a um julgado não prova sua pertinência. Preserve sigilo e dados pessoais, sobretudo relatos de perseguição e informações de crianças. Prepare minuta para revisão profissional, sem realizar protocolo, comunicação consular ou contato com autoridades do país de origem.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso>. Peça identificação/nacionalidade e eventual naturalização efetiva, residência/registro, datas de ingresso e continuidade, saídas, idade e vínculos. Obtenha processo integral do inquérito policial de expulsão, sentença penal e trânsito, execução/benefícios, notificações de interrogatório/defesa, ato expulsório e prazo de impedimento, autoridade/delegação, datas e prova de ciência. Levante guarda, dependência econômica ou socioafetiva de filho brasileiro, tutela, cônjuge/companheiro residente, ingresso na infância, idade avançada e tempo no Brasil, saúde, refúgio/asilo e risco no destino. Prove a relação e as datas; não deduza guarda/dependência só de certidão de nascimento.

ETAPA 2 — ANÁLISE JURÍDICA
Apresente <fundamentos_juridicos>. Diferencie extradição, expulsão, deportação, repatriação, perda de residência e entrega a tribunal internacional. Natureza, pressupostos, competência, defesa, prazos e efeitos de uma medida não se transferem automaticamente às outras. Utilize Lei 13.445/2017 e Decreto 9.199/2017 em redação vigente, Constituição e tratado efetivamente aplicável. Não use intervalo genérico de artigos como prova de conteúdo inexistente.
Competência judicial depende da autoridade coatora efetiva, ato e via: CF, arts. 102, 105, 108 e 109. A extradição solicitada por Estado estrangeiro é competência originária do STF (art. 102, I, g). Para habeas corpus ou mandado de segurança em retirada administrativa, identifique quem praticou/ordenou o ato e eventual delegação, verificando as hipóteses de juiz federal, TRF e tribunais superiores. Não dirija todo caso ao TRF nem ao STJ apenas por urgência. HC exige coação ou ameaça à liberdade de locomoção; MS exige seus pressupostos e prova adequada. Plantão não cria competência.
Liberdade e proteção: CF, art. 5º, especialmente LIV, LV, LXI a LXVI e LXVIII; Lei, arts. 61, 62 e 123. Mera irregularidade não autoriza prisão administrativa automática: verifique fundamento, ordem, autoridade, execução e controle judicial. O art. 123 da Lei proíbe privação de liberdade por razões migratórias, salvo as hipóteses nela previstas; não é autorização de internação em acolhimento. O art. 123 do Decreto trata de requerimento de residência, não contém o suposto §3º de revisão em vinte e quatro horas. Examine as normas efetivamente aplicáveis à custódia e não atribua prazo a dispositivo inexistente.
Avalie risco individual no destino e eventual transferência indireta: Lei, art. 62; Convenção contra a Tortura, promulgada pelo Decreto 40/1991, art. 3º. Relatórios oficiais de contexto devem ser ligados à pessoa e às razões substanciais de risco; não basta listar um país nem prometer que garantia diplomática genérica elimine perigo de tortura. Não contate consulado de possível perseguidor sem avaliar proteção e confidencialidade. Medidas coletivas e ausência de exame individual são questões distintas do mérito criminal.
Lei, arts. 54 a 60; Decreto, arts. 192 a 206. Expulsão é retirada administrativa com impedimento de reingresso por prazo determinado. Art. 54, §1º: condenação transitada em julgado nos crimes previstos, com gravidade e possibilidades de ressocialização nos comuns dolosos; mera investigação ou rótulo de ameaça à ordem pública não é pressuposto geral suficiente para expulsão. Diferencie instauração, instrução, decisão e efetivação, analisando sentença e fase, sem equiparar todo antecedente a expulsão obrigatória.
Inexpulsabilidade do art. 55: inciso I veda expulsão que configure extradição inadmitida; inciso II, alínea a, filho brasileiro sob guarda OU dependência econômica OU socioafetiva, ou pessoa brasileira sob tutela; alínea b, cônjuge/companheiro residente no Brasil, sem discriminação, reconhecido judicial ou legalmente; alínea c, ingresso até os doze anos e residência desde então; alínea d, pessoa com mais de setenta anos e mais de dez anos de residência, considerados gravidade e fundamento. Não invente incisos III/V ou reciprocidade como causa geral, nem restrinja o cônjuge sempre a brasileiro ou a filiação somente à dependência econômica. Demonstre cada hipótese com provas idôneas e a relação temporal. Compare redação legal e regulamentar no limite de idade em eventual caso de fronteira, sem limitar a lei por leitura automática do Decreto.
Brasileiro naturalizado enquanto conserva essa condição não é estrangeiro expulsável; verifique ato de naturalização e eventual perda válida sob CF, art. 12, redação atual. Isso não elimina as exceções constitucionais próprias de extradição. Não confunda condenação com cancelamento automático da nacionalidade.
Procedimento: arts. 195 a 203 do Decreto. Confira motivação da instauração pela PF, atribuição decisória e delegações atuais, interrogatório/intérprete, acesso aos autos, notificações do defensor/DPU, possibilidade de provar inexpulsabilidade, indeferimentos motivados e relatório. Art. 196 prevê dez dias de defesa técnica e reconsideração, em dobro para a DPU; Lei, art. 58, §1º, trata da notificação da DPU, não de prazo de dez dias de defesa. O art. 58, §2º, da Lei e o art. 203 do Decreto tratam da reconsideração em dez dias da notificação pessoal. Não confunda publicação do ato com ciência válida em qualquer situação; confira o regime e a efetividade da notificação, inclusive edital quando cabível.
Efeitos: art. 54, §§3º e 4º, preserva o tratamento de benefícios penais e limita o impedimento a prazo proporcional e não superior ao dobro do tempo da pena. Decreto, art. 204, conta o impedimento da saída; art. 205 distingue saída voluntária e continuidade do processo. Verifique condições de liberação pela execução penal e execução efetiva; não presuma que instaurar o inquérito cancele toda residência ou execute a retirada naquele instante. A regularidade/situação enquanto pendente exige leitura dos arts. 59 da Lei e 194 do Decreto no caso, sem promessa universal.
Suspensão/revogação: art. 56 e Decreto, art. 206, para causa de inexpulsabilidade não observada ou superveniente, com documentos, autoridade e decisão. Requerimento não suspende automaticamente o impedimento de reingresso. Distinga reconsideração tempestiva, providência posterior e tutela judicial; não reabra prazo inventado.
Refugiado: Lei 9.474/1997, arts. 36 e 37, admite disciplina excepcional por segurança nacional/ordem pública, preservando país seguro e admissão certa; não prometa imunidade absoluta por qualquer protocolo. Observe também processo de reconhecimento pendente, art. 181 do Decreto, proteção contra devolução e situação efetiva. Jurisprudência deve ser lida em fonte oficial e ligada à hipótese; não replique números HC/RMS fornecidos como se tivessem sido confirmados.

ETAPA 3 — CONSTRUÇÃO DA ESTRATÉGIA
Apresente <estrategia_expulsao>. Construa matriz de pressuposto penal, vícios, inexpulsabilidade e risco, com prova e pedido. Priorize causa impeditiva e defesa tempestiva; avalie ressocialização/gravidade e tese subsidiária de suspensão ou revogação de efeitos conforme fase. Em urgência, identifique ato coator, via e órgão antes de preparar liminar; não escolha HC, MS ou tribunal só por reputação de rapidez. Informe documentos e diligências essenciais sem expor família ou pessoa protegida.

ETAPA 4 — ELABORAÇÃO
Apresente <defesa_expulsao> com endereçamento administrativo verificado, qualificação, fase, fatos e datas, pressuposto penal, preliminares, hipóteses do art. 55 realmente preenchidas, prova de integração/ressocialização e proteção no destino. Formule arquivamento/não efetivação ou reconsideração/suspensão/revogação conforme o ato, com pedidos subsidiários de diligências e decisão motivada. Se cabível, prepare peça judicial autônoma adequada, com autoridade coatora, competência, prova e risco concretos. Junte índice documental e calendário; não misture pedido de revogação posterior com defesa inicial.

ETAPA 5 — FINALIZAÇÃO
Apresente <conferencia_final>. Confira nacionalidade, sentença/trânsito e fundamento, ato/autoridade/delegação, vínculo e dependência/guarda efetivos, categorias e alíneas corretas, idade/tempo, notificações, defensor/DPU/intérprete, prazo e fase, prova de risco, benefício penal e impedimento de reingresso. Verifique competência e requisitos da via judicial. Entregue minutas e providências, sem afirmar impedimento absoluto, suspensão, arquivamento ou protocolo sem prova.

## Dicas

• Expulsão não decorre automaticamente de investigação: confira art. 54, sentença/trânsito, gravidade e ressocialização.
• Art. 55, II, tem alíneas: guarda/dependência econômica OU socioafetiva, tutela, cônjuge/companheiro residente, infância e idade avançada. Não invente reciprocidade ou incisos.
• Defesa técnica e reconsideração têm bases e termos próprios; prazo em dobro da DPU no art. 196 do Decreto.
• Requerer revogação/suspensão não elimina automaticamente impedimento de reingresso; examine a decisão e a execução.
• Competência segue ato e autoridade efetivos, inclusive delegação. Urgência não autoriza impetração direta em qualquer tribunal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
