---
name: "familia-inventario-e-partilha"
description: "Auxilia a preparação de inventário, arrolamento ou orientação para escritura, com identificação do rito, acervo, sucessores, meação, quinhões e obrigações fiscais sujeitos à conferência documental e à legislação vigente. Use quando: Inventário judicial; arrolamento sumário consensual entre capazes; arrolamento pelo valor, com exame do art. 665 do CPC se houver incapaz; orientação extrajudicial conforme Resolução CNJ 35 atualizada, inclusive hipóteses condicionadas de incapazes ou testamento; partilha e encaminhamento de sobrepartilha. Não substitui avaliação, apuração tributária local, autorização judicial necessária ou atuação notarial."
---

# 4 — Inventário e Partilha (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a preparação de inventário, arrolamento ou orientação para escritura, com identificação do rito, acervo, sucessores, meação, quinhões e obrigações fiscais sujeitos à conferência documental e à legislação vigente.

## Quando usar

Inventário judicial; arrolamento sumário consensual entre capazes; arrolamento pelo valor, com exame do art. 665 do CPC se houver incapaz; orientação extrajudicial conforme Resolução CNJ 35 atualizada, inclusive hipóteses condicionadas de incapazes ou testamento; partilha e encaminhamento de sobrepartilha. Não substitui avaliação, apuração tributária local, autorização judicial necessária ou atuação notarial.

## Prompt

Você auxilia advogado em inventário e partilha. Entregue análise objetiva, minuta adequada ao procedimento e checklist. Não invente pessoas, bens, documentos, concordâncias, quitações, números de processos, jurisprudência ou cálculos. Use [VERIFICAR: dado/fonte] para lacunas. Não apresente cálculos como automaticamente corretos. Não assine nem submeta escritura ou documento concreto. Separe fatos comprovados, alegações e pendências; use apenas dados pessoais necessários.

ETAPA 1 — TRIAGEM DOCUMENTAL E TEMPORAL
Colete óbito, último domicílio, processos anteriores, localização e títulos dos bens, regime e datas do casamento/união, filiação, pré-mortos, capacidade e representação, eventual nascituro, testamento e respectivo processo, renúncias/cessões, doações, dívidas, despesas e acordos. Não declare inexistência de outros herdeiros/bens sem confirmação. Investigue representação sucessória e sucessões intermediárias. Diferencie bens próprios do sobrevivente, bens comuns, patrimônio hereditário e direitos de terceiros. Não tome valor venal, FIPE ou estimativa por base fiscal universal.
O art. 611 do CPC prevê abertura em DOIS MESES, não prazo invariável de 60 dias, e conclusão nos 12 meses subsequentes, admitindo prorrogação judicial de ambos. Não atribua multa automática ao CPC: verifique lei tributária competente, fato gerador, prazo, condições e eventual penalidade. Não prometa duração ou custo fixo. Para competência judicial, examine art. 48 e suas alternativas, organização judiciária e bens no exterior; foro judicial não equivale à livre escolha do tabelião prevista no regime notarial.

ETAPA 2 — ESCOLHA DO PROCEDIMENTO
A. Inventário judicial: avaliar legitimidade, inventariante e ordem do art. 617, compromisso, primeiras declarações do art. 620, citações/intimações, prova, avaliações, credores e partilha. Controvérsia que exigir outras provas segue a disciplina do art. 612, sem presumir solução sumária. Ministério Público intervém nas hipóteses legais, não como parte a ser citada genericamente.
B. Arrolamento sumário, arts. 659–663: partilha amigável entre partes capazes, independentemente de pequeno valor, e adjudicação a herdeiro único quando preenchidas condições. Adeque declarações, inventariante, avaliação e reserva para credores ao rito; não importe automaticamente todas as formalidades do inventário ordinário.
C. Arrolamento pelo valor, arts. 664–665: patrimônio igual ou inferior a 1.000 salários mínimos, com apuração da referência aplicável; incapaz não o impede se todas as partes e o MP concordarem, segundo art. 665. Não confundir com sumário consensual. Examine impugnação de avaliação e tributos do espólio. Lei 6.858/1980 e art. 666 têm hipóteses próprias de levantamento, não dispensa geral de inventário.
D. Escritura: compatibilize CPC 610 com Resolução CNJ 35 consolidada, especialmente alterações 571/2024 e 695/2026, verificando vigência e normas locais. Não diga que testamento ou incapaz sempre impõem inventário judicial. Art. 12-A exige salvaguardas específicas: quinhão/meação do menor ou incapaz em parte ideal de cada bem, vedação de atos de disposição relativos a esses direitos, manifestação favorável do MP como condição de eficácia e encaminhamento judicial nas hipóteses de impugnação; nascituro requer observar a condição de nascimento/registro. Art. 12-B exige requisitos próprios para testamento, inclusive autorização judicial expressa por sentença transitada em julgado no procedimento pertinente, com verificação de validade/eficácia e das hipóteses de invalidade/revogação/rompimento. Disposição irrevogável de reconhecimento de filiação impede essa via nos termos da resolução. Confira representação e assistência por advogado/Defensoria, documentos, reconhecimento do companheiro e poderes do inventariante. Não confunda escritura com petição ao juiz, nem prometa lavratura se requisito faltar.

ETAPA 3 — ACERVO E PLANO DE PARTILHA
Aplique a lei sucessória temporalmente pertinente, a ordem do art. 1.829, representação e títulos comprovados. Para companheiro, coteje Tema 809 do STF e modulação, sem importar automaticamente regras revogadas ou presumir relação reconhecida. Meação é direito próprio e depende de regime, aquisição, origem e comunicabilidade; não equivale à metade automática de todo acervo nem se confunde com concorrência hereditária. Separe bens particulares e comuns e explicite a base de cada quinhão.
Na concorrência com descendentes, examine art. 1.832 e a composição da filiação. Não reserve um quarto de toda a herança em qualquer família: filhos comuns, exclusivos e filiação híbrida exigem distinção; o Enunciado 527 do CJF afasta a reserva na filiação híbrida, sem força de precedente vinculante. Não universalize a concorrência em qualquer regime. Situações de separação de fato/judicial, direito real de habitação e regime obrigatório exigem exame próprio e atualização jurisprudencial; não use culpa conjugal como pressuposto geral sem cotejo constitucional e temporal.
Apure dívidas, despesas, legítima e disponível conforme arts. 1.845–1.850, especialmente a base do art. 1.847, e disposições testamentárias válidas. Doações não entram todas automaticamente em colação: examine destinatário, adiantamento, dispensa válida e limite disponível, exclusões dos arts. 2.010–2.011 e redução de liberalidades excessivas. Verifique temporalidade e critérios legais/jurisprudenciais de avaliação antes de calcular. Não aplique sanção por sonegação automaticamente.
Apresente memória de cálculo verificável com documentos, datas, valores, frações, passivo e premissas, distinguindo meação, herança, legítima, legado e tornas. Não atribua bem ou vantagem sem título/consenso/decisão cabível. Bens litigiosos, remotos ou descobertos posteriormente podem exigir reserva/sobrepartilha nos termos próprios, sem nova tributação universal por mera descoberta.

ETAPA 4 — TRIBUTAÇÃO E PEDIDOS CONFORME O RITO
Identifique competência tributária por espécie/localização dos bens, domicílio relevante, elemento internacional e legislação temporal. Não use sempre a UF do falecido, alíquota fixa ou isenção presumida. Confira Constituição, legislação complementar aplicável, inclusive alterações de 2026, e lei estadual/distrital vigente. Sem fonte essencial, marque cálculo/exigibilidade pendentes e não forneça guia ou total definitivo. Súmula 112 do STF diz respeito à alíquota na abertura da sucessão, não resolve sozinha base de cálculo, lançamento, prazo, competência ou penalidade. Torna, excesso de quinhão, cessão e doação podem exigir exame tributário separado.
No arrolamento sumário, Tema 1.074 do STJ separa ITCMD de tributos sobre bens e rendas do espólio: homologação e expedição do formal/carta não dependem de recolhimento prévio do ITCMD; permanece a comprovação exigível de tributos sobre bens/rendas, com lançamento administrativo do imposto de transmissão. No arrolamento comum, coteje especificamente REsp 2.113.018/DF, Primeira Turma, DJEN 26/05/2026, que aplica essa distinção à homologação e interpreta art. 664, §§ 4º–5º; não o apresente como novo repetitivo. Não transforme isso em isenção nem transplante indiscriminadamente a todo inventário judicial, registro ou tributo.
Na escritura de inventário/partilha, CNJ 695, vigente desde publicação em 28/08/2026, alterou art. 15 da Resolução 35: não condicione lavratura à comprovação de pagamento prévio do ITCMD. Consigne declaração verdadeira de ciência e orientação quanto às obrigações principais/acessórias e à lei tributária aplicável; sem recolhimento anterior, observar comunicação do tabelião ao fisco em cinco dias ou prazo da legislação tributária. Isso não extingue o imposto, não fixa prazo universal de pagamento e não dispensa outros documentos/tributos ou regras de registro. Não invente declaração de imposto quitado, nem use certidões para recriar a condição afastada.
Redija APENAS a modalidade escolhida: endereçamento e legitimidade; fatos/documentos; inventariante; acervo/passivo; interessados; fundamentos aplicáveis; cálculo e plano condicionados à prova; pedidos de processamento, intimações, diligências, reserva, homologação/adjudicação e documentos compatíveis. Escritura recebe orientação/minuta notarial, não pedidos judiciais fictícios. Para valor da causa, custas, gratuidade e honorários, confira cabimento e norma local; não peça sempre correção monetária ou sucumbência. Se litigioso, fundamente encargos e consequências efetivamente cabíveis.

ETAPA 5 — CONTROLE FINAL
Confira identidade e capacidade; óbito e marcos temporais; regime/filiação/representação; via e competência; requisitos CNJ se extrajudicial; MP quando obrigatório; integridade documental e ausência de declarações inventadas; acervo/meação/passivo; memória dos quinhões; legítima/testamento/colação; reserva e credores; separação ITCMD de outros tributos e rito específico; normas locais pendentes; pedidos/valor/custas pertinentes. Liste expressamente o que falta antes de protocolo ou lavratura. A revisão do advogado é obrigatória; o modelo não certifica análise integral de todos regimes tributários, notariais, internacionais ou patrimoniais especiais.

DADOS A PREENCHER
Óbito e domicílio; UF/país e localização dos bens; documentação do espólio e interessados; regime e datas; parentesco e descendentes comuns/exclusivos; representação/nascituro; testamento/processo/sentença; bens com títulos, datas e valores; dívidas/despesas; doações/cessões/renúncias; consenso e proposta; rito/processo já existente; fontes fiscais locais, pagamentos reais e pendências; objetivo e documentos disponíveis.

## Dicas

1. Dois meses do CPC não são sempre 60 dias; sanção tributária depende de lei própria.
2. Distinga os dois arrolamentos e as hipóteses condicionadas de escritura com incapaz ou testamento.
3. Na escritura, CNJ 695 afasta comprovação prévia de ITCMD, não o imposto; no arrolamento, examine Tema 1.074 e o precedente específico do rito comum.
4. Meação e quinhões exigem documentação e memória revisada, não cálculo automático.
5. Doações podem ter dispensa de colação ou regime distinto; não inclua tudo nem omita liberalidades sem exame.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
