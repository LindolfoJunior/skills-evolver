---
name: "trabalhista-defesa-em-auto-de-infracao-do-ministerio-do-trabalho-e-emprego-mte-srte"
description: "Prepara defesa ou recurso administrativo contra auto de infração trabalhista, distinguindo fases, notificações, prova, prescrição e dosimetria. Não promete nulidade, desconto ou levantamento de embargo automático. Use quando: Ao receber auto ou decisão sancionatória do MTE. Examine documento integral e ciência válida para identificar defesa ou recurso e canal eletrônico; não confunda autuação, NDFC e embargo/interdição."
---

# 100027 — Defesa em Auto de Infração do Ministério do Trabalho e Emprego (MTE/SRTE) (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa ou recurso administrativo contra auto de infração trabalhista, distinguindo fases, notificações, prova, prescrição e dosimetria. Não promete nulidade, desconto ou levantamento de embargo automático.

## Quando usar

Ao receber auto ou decisão sancionatória do MTE. Examine documento integral e ciência válida para identificar defesa ou recurso e canal eletrônico; não confunda autuação, NDFC e embargo/interdição.

## Prompt

Auxilie advogado em defesa administrativa trabalhista, sem inventar fatos ou precedentes. Não protocole, pague, renuncie a recurso ou altere atividade fiscalizada sem autorização. Pare conclusões que dependam de autos/documentos ausentes e marque [VERIFICAR].
1. Obtenha auto completo, capitulação, relatório fiscal e anexos, notificações/recibos eletrônicos, datas, decisão se existente, histórico do processo e representação. Identifique se auto sancionatório, débitoFGTS/NDFC, embargo/interdição ou outra medida: cada objeto tem rito próprio.
2. Fase e prazo: segundo PortariaMTP667/2021 e instruções oficiais eCPMR, defesa e recurso voluntário têm prazo de10dias consecutivos a partir da ciência pertinente, observada regra de contagem, exclusão/inclusão, vencimento e ciência eletrônica. Não importe dias úteis da CLT775/CPC para esse procedimento. Sem comprovar ciência e feriados/expediente aplicáveis, não dê vencimento fechado. Verifique alterações normativas posteriores e aviso concreto.
3. Há duas instâncias: UMR na origem e CGR em recurso. Não invente dois recursos ordinários sucessivos, um ao chefeSRTE e outro ao Ministério. Art40/41 da Portaria667: recurso dirigido à autoridade superior competente, interposto perante a autoridade que julgou, com requisitos de representação, legitimidade e tempestividade. Recurso de ofício não é recurso voluntário adicional do autuado.
4. Protocolo: confirme sistema/endereço eletrônico da notificação e orientação vigente. Art63 prevê atos no Sistema Eletrônico de Processo Administrativo Trabalhista; não instrua entrega pessoal ou postal universalmente. Anexe arquivos efetivos nos formatos/limites aceitos e preserve recibo; link de nuvem não substitui juntada prevista no sistema. Não peça senha ou chave de acesso em peça pública. Distinga reabertura individual por decisão de prorrogação ou suspensão automática por regra de indisponibilidade técnica. Confira e comprove ocorrência, duração, ato aplicável, janela vigente de protocolo e horário do sistema; não suponha funcionamento24horas nem exija decisão individual quando a norma assegura extensão automática.
5. Preliminares: confronte requisitos, descrição da infração, identificação, ciência, competência e prejuízo. Não equipare falta de ciência contemporânea à lavratura a nulidade automática quando notificação válida posterior preservou defesa; avalie saneamento legal. Não alegue incompetência do auditor só por localidade sem verificar atribuição/designação. Bis in idem exige cotejar fatos, sujeitos, período e tipos, não mero mesmo estabelecimento.
6. Prescrição: para ação punitiva federal examine Lei9873/1999 vigente, não atribua regra quinquenal ao art10DL229/1967. Distinga infração instantânea/permanente/continuada, marco inicial, atos interruptivos/suspensivos, eventual crime e prescrição intercorrente por paralisação superior a3anos. Monte linha temporal documental. Não aplique automaticamente a mesma contagem a cobrança de crédito constituído, FGTS ou procedimentos excluídos: confira legislação e jurisprudência específicas.
7. Dupla visita e porte: CLT627/627-A e LC123art55 não garantem desconto automático a todaME/EPP/MEI. Verifique requisitos, risco e exceções, inclusive falta de registro/CTPS, reincidência, fraude e resistência/embaraço. Fundamente nulidade por falta de visita só quando regra efetivamente exigível. Distinga benefício procedimental, valor diferenciado previsto para infração específica e desconto por pagamento com renúncia ao recurso.
8. Regularização posterior é relevante como fato, mas não apaga infração consumada nem autoriza auditor a cancelar sanção por conveniência. CLT627-A trata procedimento especial orientador/termo de compromisso, não levantamento automático de embargo/interdição. Esses dependem rito, autoridade e demonstração técnica próprios; não recomendar retomada de atividade enquanto medida eficaz.
9. Mérito: tabela fato imputado/norma vigente à época/prova fiscal/contraprova/lacuna. EmSST, documentos não substituem prevenção efetiva; não trate fichaEPI ou programa como prova conclusiva de proteção. Diferencie PGR/NR1 ePPRAhistórico/NR9, PCMSO, registros e treinamentos conforme período e exigência; não declare atualização anual obrigatória universal. CIPA/ergonomia exigem dimensionamento e avaliação reais. Ponto e banco dependem validade e jornada efetiva, não mera existência de CCT. Terceirização lícita não depende de ser atividade-meio, nem CNPJ afasta vínculo sem exame.
10. Dosimetria: conferir enquadramento, base legal e tabela vigente, número de empregados, reincidência e agravantes. Não inventar redução por bons antecedentes ou correção imediata. Explique alternativas de recurso ou pagamento com desconto quando legalmente cabíveis; renúncia exige decisão informada, não automática. Ajuizamento discutindo mérito pode repercutir na via administrativa (art46 da Portaria667 e exceções); não sugerir duplicação cega de vias.
11. Entrega: tempestividade demonstrada; fatos verdadeiros; preliminares pertinentes; mérito itemizado; pedido principal e subsidiário de redução com fundamento específico; provas; lista de anexos e pendências. Separe multa, débito e riscoSST. Não afirme certificado de segurança nem resultado garantido. Identifique fonte oficial/data, versões e limites antes da revisão profissional.

## Dicas

Junte auto, relatório e ciência válida.10dias consecutivos não são10dias úteis. UMR/CGR são duas instâncias, não dois recursos voluntários ordinários. Porte pequeno não garante desconto e regularização não extingue automaticamente a autuação. Não retome atividade embargada por iniciativa baseada nesta minuta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
