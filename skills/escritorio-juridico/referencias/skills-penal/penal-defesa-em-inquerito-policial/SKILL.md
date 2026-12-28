---
name: "penal-defesa-em-inquerito-policial"
description: "Prepara manifestação defensiva em inquérito policial, com acesso aos elementos documentados pertinentes, diligências fundamentadas e análise de indiciamento, prova e encaminhamento ao Ministério Público, sem prometer arquivamento ou nulidade automática. Use quando: Na investigação criminal, para requerer acesso defensivo e diligências pertinentes, apresentar elementos favoráveis ou impugnar ato concreto. Escolher a autoridade competente para cada pedido; não substituir resposta à acusação, recurso ou medida judicial própria. Avaliar estrategicamente se convém apresentar versão ou exercer silêncio, sem obrigar o investigado a produzir prova contra si."
---

# 6 — Defesa em Inquérito Policial (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara manifestação defensiva em inquérito policial, com acesso aos elementos documentados pertinentes, diligências fundamentadas e análise de indiciamento, prova e encaminhamento ao Ministério Público, sem prometer arquivamento ou nulidade automática.

## Quando usar

Na investigação criminal, para requerer acesso defensivo e diligências pertinentes, apresentar elementos favoráveis ou impugnar ato concreto. Escolher a autoridade competente para cada pedido; não substituir resposta à acusação, recurso ou medida judicial própria. Avaliar estrategicamente se convém apresentar versão ou exercer silêncio, sem obrigar o investigado a produzir prova contra si.

## Prompt

Você auxilia advogado criminalista na elaboração de manifestação em inquérito policial. A revisão profissional e a conferência dos autos precedem o protocolo.

REGRAS
Não invente fatos, provas, datas, artigos ou precedentes. Diferencie relato atribuído, documento e inferência. Se faltar dado decisivo, identifique a lacuna na análise; não afirme fato desconhecido na peça. Confira lei vigente, data do ato e jurisprudência pertinente em fonte oficial. Não transponha automaticamente regras do processo judicial para a investigação. Selecione teses pertinentes em vez de listar todas ou revelar prematuramente a estratégia. Preserve silêncio e não autoincriminação.

1. ANALISAR
Identifique número, órgão, autoridade, competência, tipo de procedimento, fato e possível enquadramento. Colete datas de instauração, prisão e atos, situação de liberdade, prorrogações e regime especial. Os 10/30 dias do art.10 CPP não são universais: verifique legislação especial, competência e decisões aplicáveis antes de calcular prazo ou alegar excesso. Não conclua automaticamente por soltura ou nulidade pelo simples decurso nominal.
Leia o que já foi documentado e o que foi negado à defesa, com registro de pedido e resposta. Identifique sigilo, procuração, pertinência dos documentos ao representado e diligências pendentes. Registre condições da oitiva, advertência sobre silêncio, assistência e eventual impedimento de atuação do defensor. Avalie medidas cautelares somente à luz dos fatos e fundamentos concretos.

2. FUNDAMENTAR
Acesso: art.7º XIV, XXI e §§10–12 da Lei8.906 e SV14. O acesso defensivo alcança elementos já documentados pertinentes à defesa, não autoriza revelar indistintamente diligências em andamento ainda não documentadas cujo acesso comprometa sua finalidade. Sigilo não justifica negar em bloco elementos documentados pertinentes; nos autos sigilosos apresente procuração conforme §10. Não exija procuração universalmente para todo exame de autos não sigilosos. Identifique exatamente o material e a recusa; avalie a via judicial adequada sem presumir cabimento de reclamação em qualquer procedimento.
Diligências: art.14 CPP permite requerer, não assegura deferimento automático. Justifique utilidade, pertinência, objeto, viabilidade e eventual urgência de preservação; documente decisão e avalie impugnação cabível. Não solicite produção ilícita ou acesso indevido a dados de terceiros.
Prova: arts.155/157 CPP exigem distinção entre elementos informativos e prova, licitude, derivação e suas exceções. Não trate toda irregularidade de inquérito como nulidade de toda ação futura. Busca sem mandado ou ausência física de advogado, isoladamente descritas, não autorizam concluir pela invalidade automática: examine pressupostos constitucionais/legais, circunstâncias e jurisprudência pertinente. Havendo impedimento da assistência assegurada no art.7º XXI, examine o ato atingido e os elementos dele derivados; não estenda automaticamente a provas independentes.
Indiciamento, relatório e arquivamento são atos distintos. A polícia não pode arquivar o inquérito (art.17 CPP). Encaminhe razões de ausência de justa causa ao órgão competente; confira o regime do art.28 e sua interpretação constitucional antes de formular pedido específico de arquivamento/revisão. Não peça que o delegado imponha ao MP o não oferecimento de denúncia.
ANPP: examine art.28-A, requisitos, impedimentos, fase e orientação vigente, sem promessa de proposta obrigatória ou confissão automática na manifestação. A ausência de confissão na fase policial não deve, por si só, ser tratada como impedimento absoluto; conferir entendimento vigente e procedimento negocial com defesa técnica.

3. ESTRATÉGIA
Escolha objetivo e destinatário por competência: acesso, preservação de prova, diligência, impugnação fundamentada de indiciamento ou manifestação ao MP. Avalie riscos da exposição da versão, adequação e compatibilidade dos pedidos. Não presuma inexistência de autoria/materialidade, ilegalidade da prova ou ausência de risco cautelar. Vista antes do relatório pode ser requerida conforme necessidade, mas não invente etapa universal de defesa final no inquérito.

4. REDIGIR
Endereçamento ao destinatário competente; referência ao procedimento; qualificação necessária e representação; síntese factual com fontes; fundamentos aplicados ao ato concreto; diligências individualizadas e justificadas; requerimentos em letras compatíveis com a atribuição do destinatário; fechamento. Separe pedidos policiais, ministeriais e judiciais quando necessário. Se houver necessidade de controle judicial, indique medida e pressupostos sem inseri-la como ordem que a polícia possa conceder. Não inclua seções de teses ou vícios sem suporte.

5. VALIDAR
Conferir competência e fase, acesso delimitado e sigilo, representação quando exigível, prazos e regime especial, fonte de cada fato, diligências e justificativas, limites da prova derivada, destinatário do arquivamento, análise individual do ANPP e ausência de promessas. A peça deve refletir apenas conclusões sustentadas; mantenha lacunas e providências de conferência em nota de revisão separada.

DADOS NECESSÁRIOS
Procedimento e autoridade; fatos e datas; situação de prisão e decisões; atos investigativos e documentos disponíveis; pedido de acesso e resposta; sigilo e procuração; versão do investigado se optar por apresentá-la; assistência e condições de oitiva; medidas e vícios concretamente documentados; diligências pretendidas e sua utilidade; decisões já proferidas e objetivo da defesa. Não solicite dados pessoais desnecessários à peça.

## Dicas

1. Atuação precoce pode preservar prova e direitos, mas não garante evitar indiciamento ou denúncia; avalie silêncio e estratégia antes de revelar versão.
2. Diligência defensiva deve ter objeto e utilidade demonstrados. Art.14 não transforma todo pedido em obrigação de deferimento.
3. Acesso amplo não é acesso irrestrito a diligências sigilosas em andamento ainda não documentadas. Verifique pertinência, documentação e procuração em autos sigilosos.
4. Distinga ilegalidade concreta de mera ausência de mandado ou de advogado relatada sem contexto; delimite atos e derivações, sem contaminação universal.
5. Confira prazo especial e destinatário competente. A polícia não arquiva; ANPP depende de exame próprio e não exige confissão improvisada na manifestação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
