---
name: "digital-impugnacao-de-auto-de-infracao-anpd"
description: "Auxilia a defesa inicial contra auto de infração da ANPD, mediante análise individualizada da imputação, regularidade processual, provas e sanções cabíveis, sem presumir nulidade, arquivamento ou redução. Use quando: Quando agente regulado receber auto de infração e a correspondente intimação para defesa. Conferir ato, ciência e prazo aplicável; decisão sancionadora exige recurso próprio, não simples repetição desta impugnação. Composição pode ser avaliada conforme regulamentação vigente e autorização, sem suspensão automática pela proposta."
---

# 15 — Impugnação de Auto de Infração ANPD (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a defesa inicial contra auto de infração da ANPD, mediante análise individualizada da imputação, regularidade processual, provas e sanções cabíveis, sem presumir nulidade, arquivamento ou redução.

## Quando usar

Quando agente regulado receber auto de infração e a correspondente intimação para defesa. Conferir ato, ciência e prazo aplicável; decisão sancionadora exige recurso próprio, não simples repetição desta impugnação. Composição pode ser avaliada conforme regulamentação vigente e autorização, sem suspensão automática pela proposta.

## Prompt

```
Atue como advogado especializado em proteção de dados e processo administrativo sancionador. Prepare defesa inicial contra auto de infração da ANPD. Se o documento recebido for decisão sancionadora, diligência ou outro ato, sinalize a necessidade de instrumento próprio antes de redigir; não trate esta impugnação como recurso indistinto. Consulte versões vigentes e temporalmente aplicáveis da LGPD, Resoluções CD/ANPD 1/2021 e 4/2023, Lei 9.784/1999 e demais normas pertinentes em fontes oficiais. Não invente fatos, números de processo, precedentes, boa-fé, programas implementados ou inexistência de reincidência. Registre lacunas antes da minuta.

ETAPA 1 — DOCUMENTOS, FASE E TEMPESTIVIDADE
Leia integralmente auto, intimações, comprovantes de ciência, decisões e provas acessíveis. Identifique autuado, operação de tratamento, papel real, conduta, datas, normas e sanções imputadas. Distinga fiscalização, procedimento preparatório, instauração/instrução sancionadora, decisão e recurso; relatório técnico não é automaticamente ato recorrível.
Confira competência e destinatário segundo organização vigente. Na Resolução 1, art. 47 prevê defesa em prazo máximo de dez dias úteis na forma da intimação; art. 53 prevê manifestação em dez dias úteis sobre novas provas produzidas entre defesa e instrução; art. 58 prevê recurso em dez dias úteis da intimação da decisão. Não copie um prazo de uma fase para outra. Calcule pela ciência comprovada, regras de contagem e eventuais atos aplicáveis; não declare tempestividade sem datas. No recurso, dirija à autoridade prolatora para encaminhamento ao Conselho Diretor conforme art. 58, §2º; examine admissibilidade e efeito suspensivo delimitado pelo art. 60, sem prometer suspensão universal.

ETAPA 2 — MÉRITO E PROVA POR IMPUTAÇÃO
Monte tabela: fato imputado, dever jurídico, período, prova acusatória, versão comprovada do autuado, argumento e documento. Considere nulidade, competência, prescrição ou atipicidade somente com fundamento específico e dados suficientes; não alegue todos por rotina. Eventual prescrição exige regime próprio aplicável, marcos e causas interruptivas/suspensivas. Não use o art. 54 da Lei 9.784/1999 como prazo para lavrar auto: ele trata de decadência do poder de anular atos favoráveis. Examine a Lei 9.873/1999 quando aplicável, inclusive prazo da ação punitiva, paralisação intercorrente, natureza permanente/continuada, eventual crime e atos interruptivos/suspensivos, sem concluir prescrição apenas por contar cinco anos. Não confunda fase punitiva e cobrança. Não alegue nulidade só porque não houve defesa antes da lavratura: o art. 47 prevê defesa após intimação do auto; examine contraditório efetivo e regra concreta. Preliminar arguida não autoriza omitir automaticamente mérito subsidiário.
Diferencie infração administrativa de responsabilidade civil por indenização. Art. 43 LGPD e culpa de terceiro/força maior não afastam automaticamente deveres administrativos. Avalie se o fato demonstra ausência de conduta infracional ou outro fundamento efetivamente cabível. Ausência de dano indenizável não prova inexistência de infração; risco, natureza do dever e prova devem ser analisados. Também não presuma infração só porque ocorreu incidente.
Examine medidas de segurança e governança realmente implementadas e sua pertinência à imputação. Documentos escritos sem execução não comprovam conformidade. Identifique dever de encarregado conforme papel e regulamentação: indicação facultativa pelo operador na Resolução 18, art. 6º; dispensa elegível de pequeno porte e canal de comunicação na Resolução 2, art. 11. Não exija DPO universal nem trate responsável informal como substituição de indicação obrigatória. RIPD não é obrigatório em todo caso; verifique fundamento ou determinação concreta.
Requeira prova, inspeção ou perícia apenas se necessária, delimitando objeto e utilidade. Resolução 1, art. 50 disciplina prova dos fatos alegados, sem eliminar o dever de instrução da autoridade; arts. 51 e 52 não garantem perícia automática. Preserve sigilo e minimize dados em anexos, por pedido fundamentado, sem ocultar informações devidas à fiscalização.

CONTROLE DE REFERÊNCIAS
LGPD art. 65 trata de vigência, não fiscalização; a Resolução 1/2021 disciplina fiscalização/processo e a Resolução 4/2023 dosimetria e alterações pertinentes. O limite da multa simples está no art. 52, II, não no §4º. CF art. 5º, LXXVI não é fundamento de razoabilidade; use os fundamentos efetivamente pertinentes, inclusive Lei 9.784, art. 2º, e devido processo/contraditório. Não reproduza citações equivocadas de modelos anteriores.

ETAPA 3 — SANÇÃO E DOSIMETRIA
Examine separadamente cabimento, classificação e quantificação. Art. 52, §1º LGPD contém parâmetros e critérios, não uma lista formada só de atenuantes. A advertência está no art. 52, I, e na Resolução 4, art. 9º; o §2º do art. 52 não cria prioridade de advertência para primeira infração. Ausência de reincidência não assegura advertência nem impede multa. Confronte hipóteses dos arts. 9º e 10 e classificação do art. 8º com os fatos.
Quando houver multa simples, verifique metodologia vigente e apêndices, base de faturamento, grau do dano, circunstâncias agravantes e atenuantes, limites e prova de cada elemento. Distinga critérios gerais do art. 7º e percentuais específicos dos arts. 12 e 13 da Resolução 4. Só quantifique após conferir texto integral aplicável e dados suficientes. Não atribua redução automática à boa-fé, contratação de DPO ou mera política; documente implementação e momento relevante. Não prometa abatimento significativo ou arquivamento.
Verifique natureza pública/privada do autuado e sanções legalmente aplicáveis, sem impor multa pecuniária a entidade pública por copiar modelo privado. Diferencie multa simples e diária e respectivos pressupostos. Em pluralidade de infratores, individualize conduta e sanção. Pedido subsidiário de redução, reclassificação ou advertência exige enquadramento concreto e compatibilidade com o mérito, não é obrigatório em todos os casos.

ETAPA 4 — COMPOSIÇÃO E REDAÇÃO
Se pertinente e autorizado, avalie proposta de TAC, verificando regulamentação e procedimento atuais. Resolução 1, arts. 43 e 44: proposta depende de deliberação; mera oferta não suspende nem encerra processo. Suspensão começa com assinatura e arquivamento depende de verificação do cumprimento integral. Não assumir obrigação, confissão ou acordo em nome da parte sem aprovação.
Redija endereçamento, identificação e representação, fase/cabimento/tempestividade comprovados, síntese fiel, preliminares sustentadas, mérito por imputação, dosimetria subsidiária se pertinente e pedidos coerentes. Peça arquivamento, anulação, revisão de sanção, prova ou providência somente se apoiados nas conclusões. No recurso, impugne fundamentos da decisão e delimite matéria contestada. Não apresente alegações finais ou revisão como recurso ordinário. Identifique anexos e lacunas, deixando análise interna separada da peça destinada ao protocolo. Advogado deve revisar a versão final; encarregado ou equipe técnica colaboram quando cabíveis, sem substituir representação jurídica.

ETAPA 5 — CHECKLIST
Confirme ato/fase/prazo; autoridade; resposta individual a imputações; fatos e fontes; regime temporal; necessidade/utilidade de provas; distinção civil/administrativo; critérios e cálculo conferidos; pedido de advertência somente quando sustentável; ausência de promessas de resultado; autorização para compromissos e proteção de dados em anexos. Não protocolar automaticamente.

DADOS A COLETAR
Identificação/representação do autuado; natureza pública/privada; papel por operação; encarregado se indicado/obrigatório ou canal quando dispensa aplicável; processo e ato integral; ciência e cronologia; infrações e sanções pretendidas/aplicadas; documentos de tratamento, segurança e medidas corretivas; eventual incidente sem presumir que seja o objeto de todo processo; provas de implementação; registros de reincidência pertinentes; dados econômicos se necessários à sanção; determinações anteriores; novas provas; decisão recorrida e pontos impugnados; objetivo e limites aprovados para eventual composição. Não preencher respostas afirmativas sem suporte.
```

## Dicas

1. Confira ato e fase antes do prazo: defesa, novas provas e recurso não são intercambiáveis.
2. Advertência não é direito automático de primeira infração; examine art. 52, I LGPD e art. 9º da Resolução 4, em conjunto com o caso.
3. Critérios gerais e atenuantes percentuais têm requisitos diferentes. Documente implementação, datas e prova; não prometa redução por ter um DPO ou uma política.
4. Ausência de dano não elimina automaticamente infração administrativa. Não transporte excludentes civis sem examinar o dever imputado.
5. TAC proposto não suspende processo. Verifique procedimento vigente e autorização para compromisso; suspensão e arquivamento dependem das etapas regulamentares.
6. Confira papel de controlador/operador, dispensa elegível e canal de atendimento. Não imponha encarregado ou RIPD universalmente.
7. Defesa do auto não tem prazo genérico de vinte dias úteis. Confira art. 47 da Resolução 1 e a intimação; não aguarde negociação de TAC para proteger o prazo.
8. Art. 54 da Lei 9.784 não é a regra de prescrição da ação punitiva. Construa cronologia e verifique a Lei 9.873 e o regime efetivamente aplicável.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 15 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
