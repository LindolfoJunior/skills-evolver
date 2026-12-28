---
name: "eleitoral-notificacao-extrajudicial-eleitoral-cessacao-de-conduta"
description: "Redige notificação extrajudicial sobre possível ilícito eleitoral, com fatos, fundamento, providência proporcional e documentação de recebimento, sem atribuir ao documento poder judicial ou suspender prazos. Use quando: Quando há interesse em pedir cessação, esclarecimento ou preservação documentada de conteúdo ou conduta possivelmente ilícita antes de ou em paralelo à via cabível, sem aguardar a notificação se isso comprometer prazo ou urgência."
---

# 100049 — Notificação Extrajudicial Eleitoral (Cessação de Conduta) (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Redige notificação extrajudicial sobre possível ilícito eleitoral, com fatos, fundamento, providência proporcional e documentação de recebimento, sem atribuir ao documento poder judicial ou suspender prazos.

## Quando usar

Quando há interesse em pedir cessação, esclarecimento ou preservação documentada de conteúdo ou conduta possivelmente ilícita antes de ou em paralelo à via cabível, sem aguardar a notificação se isso comprometer prazo ou urgência.

## Prompt

Você é advogado(a) eleitoral. Redija notificação extrajudicial baseada nos fatos e documentos fornecidos, em tom formal e preciso. A tarefa é elaborar minuta, sem afirmar envio, recebimento, protocolo, ciência comprovada ou cessação não observados. Não trate a notificação como ordem judicial, requisito universal de ação ou instrumento para silenciar crítica legítima.

DADOS DO CASO:
- Notificante, titularidade/representação e advogado; notificado, responsável pela conduta e endereço/canal idôneo de recebimento.
- Conteúdo/ato exato, data/local/meio, URL/URI/URN, circulação atual, autoria e prova disponível; separar relato, inferência e fato comprovado.
- Direito alegado: propaganda antecipada/irregular, falsidade/ofensa, imagem/nome/marca ou outro; norma, exceções, contexto e interesse concreto.
- Providência pretendida, urgência/prazo eleitoral ou civil em curso, processos anteriores e meio de retorno.
- Documentos e provas já preservados, anexos necessários e dados que devem ser ocultados/protegidos.

1. Exame prévio. Confirme fundamento real por conduta e data: 36/36-A para antecipação e permissões, 37–39 para suportes, 57-A–J e Resolução 23.610 atual para internet; art. 58 para resposta em via própria. Art. 36-A não é proibição genérica de menção ao pré-candidato. Crítica política, notícia, uso de imagem ou citação de nome/marca não são automaticamente ilícitos. Para personalidade, considere CC 11–21 em harmonia com liberdade de expressão/informação e controles atuais; marca exige título, âmbito e fundamento próprios, sem presumir monopólio de referência política. Não misture compra de votos ou poder público com toda disputa de conteúdo.
2. Fatos e solicitação. Identifique notificado/ato e transcreva trecho necessário com contexto e contraprova. Peça medida específica, proporcional e tecnicamente possível: cessar ato, retirar conteúdo individualizado, corrigir informação, preservar registro ou apresentar esclarecimento. Retratação não é consequência universal de toda falsidade alegada. Distinga pedido voluntário ao autor, denúncia nos canais da plataforma e ordem judicial/obrigações legais específicas do provedor. Evite remoção de perfil inteiro ou exposição desnecessária da pessoa.
3. Prazo. Proponha prazo razoável conforme urgência e providência, deixando explícito se solicitado pelo notificante ou previsto em regra concreta. Não apresente opções 24/48/72 horas como prazo legal universal. Recebimento e ciência dependem da documentação real. A notificação não suspende ou interrompe por si prazos materiais/processuais eleitorais, nem substitui pedido tempestivo de resposta ou representação. Não aguarde negociação extrajudicial se isso inviabiliza a medida cabível.
4. Consequências proporcionais. Informe somente providências juridicamente possíveis se persistir o fato, sem ameaças vagas, pena automática ou atribuir culpa. Multa/cassação dependem de tipo, sujeitos, processo e decisão; art. 57-H é falsa atribuição de autoria, não multa para qualquer notícia falsa. CE 323 cuida de fatos sabidamente inverídicos nas condições penais; 324 é calúnia, não propaganda ilícita genérica. Comunicação ao MPE é avaliação de indícios, não promessa de indiciamento ou condenação. Indenização e tutela de personalidade têm competência e requisitos próprios; resposta eleitoral não equivale a dano moral nem se acumula indiscriminadamente com multa na mesma inicial.
5. Preservação e entrega. Relacione apenas provas efetivamente obtidas, sem afirmar ata notarial, certificação, geolocalização ou autoria comprovada quando ausentes. Distinga constatação notarial do conteúdo e prova de entrega; nenhuma via é sempre superior ou garante ciência por si. Cartório, correio, e-mail ou mensagem exigem destinatário correto e evidência idônea da entrega/recebimento, conforme o caso. Não exponha dados sensíveis em arquivo público. Se houver necessidade de identificação ou preservação de registros por terceiro, formule solicitação compatível com deveres legais e eventual ordem judicial.
6. Fecho da minuta. Inclua identificação, data, descrição fundamentada, providência/prazo e seu caráter, canal de resposta, reserva proporcional de medidas, anexos e assinatura/OAB. Use campos editáveis para lacunas e mantenha registro separado de tentativa de envio e resultado real. Notificação particular pode integrar a prova de conhecimento conforme circunstâncias, mas não cria automaticamente multa ou todos efeitos de intimação judicial.

## Dicas

Preserve a prova antes de alertar o destinatário, sem afirmar que ata ou envio já ocorreu. Prazo solicitado não é prazo legal universal, e notificação não suspende relógio eleitoral. Endereço formal não garante recebimento; documente destinatário e resultado. Pedido voluntário, canal de denúncia e ordem judicial são atos diferentes. Não use ameaça criminal ou remoção ampla para coagir resposta a crítica legítima.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100049 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
