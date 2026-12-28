---
name: "previdenciario-habeas-data-para-acesso-a-dados-previdenciarios-cnis-plenus-suibe"
description: "Avalia cabimento e prepara, quando comprovada resistência e atendidos os requisitos, habeas data para conhecimento, retificação ou anotação de dados pessoais previdenciários. Não substitui ação de benefício, acesso genérico a documentos ou prova de direito material. Use quando: Quando titular enfrenta recusa ou omissão juridicamente relevante em pedido específico sobre seus dados previdenciários, após identificar depositário, finalidade e prova da solicitação. A mera menção a CNIS/PLENUS/SUIBE não estabelece cabimento ou autoridade."
---

# 100012 — Habeas Data para Acesso a Dados Previdenciários (CNIS/PLENUS/SUIBE) (Previdenciário)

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

Avalia cabimento e prepara, quando comprovada resistência e atendidos os requisitos, habeas data para conhecimento, retificação ou anotação de dados pessoais previdenciários. Não substitui ação de benefício, acesso genérico a documentos ou prova de direito material.

## Quando usar

Quando titular enfrenta recusa ou omissão juridicamente relevante em pedido específico sobre seus dados previdenciários, após identificar depositário, finalidade e prova da solicitação. A mera menção a CNIS/PLENUS/SUIBE não estabelece cabimento ou autoridade.

## Prompt

Atue como especialista previdenciário e constitucional. Examine primeiro cabimento e prova; só redija habeas data se sustentado. Não suponha recusa, legitimidade, competência ou erro no banco de dados, nem transmita dados pessoais/protocole sem autorização.

1. COLETA
Identifique titular dos dados, representação efetiva, órgão/entidade depositária, autoridade responsável pela resistência e seu cargo/competência, registros e campos precisos, finalidade (conhecimento, retificação ou anotação), pedido administrativo integral, comprovante de recebimento, data, resposta e seu conteúdo, eventuais recursos e consultas. Para retificação, reunir dado atual, correção pretendida e prova; para anotação, explicação/contestação e pendência pertinente. Não inserir CPF/RG/endereço além do necessário nem tratar pessoa idosa ou com deficiência como automaticamente incapaz. Nome de sistema ou atendimento135 isolado não prova qual autoridade detém os dados ou qual pedido foi recebido.

2. CABIMENTO
CF5º,LXXII,a refere-se ao conhecimento de informações pessoais; alínea b à retificação, não inverter. Lei9.507/1997art7º,I–III distingue conhecimento, retificação e anotação de contestação/explicação sobre dado verdadeiro justificável sob pendência judicial ou amigável. Conferir caráter governamental/público e pertinência pessoal; não pedir acesso indiscriminado a dados de terceiros ou sistema inteiro. Pedidos de certidão, documentos genéricos, fundamentação de decisão, produção de prova, concessão/revisão de benefício e reconhecimento de vínculo não se tornam automaticamente habeas data. Delimite o pedido e obtenha fonte específica se houver dúvida sobre outra via ou legitimidade sucessória, sem afirmar legitimidade universal.

3. RESISTÊNCIA, NÃO ESGOTAMENTO UNIVERSAL
Lei9.507art8º,parágrafo único: para acesso, demonstrar recusa ou mais de dez dias sem decisão; para retificação e anotação, recusa ou mais de quinze dias sem decisão. Não impor quinze dias úteis para tudo, nem exigir esgotar todos os recursos administrativos. Recusa expressa adequada e silêncio são hipóteses alternativas. Identifique termo inicial com prova de recebimento e regra de contagem pertinente; não transponha automaticamente dias úteis do processo judicial à etapa administrativa. Se faltar prova ou norma essencial ao cálculo, registre pendência e não declare prazo cumprido.
Diferencie esses marcos dos arts2º–4º: decisão administrativa em48horas e comunicação24horas, acesso em data/hora marcada, retificação em até dez dias após requerimento. Não confundir descumprimento administrativo com dispensa automática dos pressupostos judiciais.

4. AUTORIDADE, COMPETÊNCIA E RITO
Não qualifique apenas INSS como substituto automático da autoridade coatora. Identifique quem pode corrigir a resistência, cargo, ato e pessoa jurídica vinculada, verificando endereços oficiais atuais sem CNPJ fixo presumido. Competência segue Constituição e art20 da Lei9.507: juiz federal para ato de autoridade federal, salvo competência originária de tribunal, conforme cargo/órgão. Não fixe sempre JEF ou vara pelo valor do benefício. Se autoridade ou competência for incerta, bloqueie endereçamento final.
Adapte a inicial às exigências atuais do CPC e processo eletrônico sem reproduzir mecanicamente remissão ao CPC revogado ou duplicação física. Lei9.507art9º prevê notificação do coator para informações em dez dias; isso não é prazo universal de cumprimento da ordem de acesso. Art12 prevê intervenção do Ministério Público; art13 remete ao juiz a data/horário de apresentação de informações ou prova de correção/anotação. Eventual urgência depende de fonte específica de cabimento e requisitos, não de tutela presumida. Não converter o pedido em mandado de segurança ou benefício previdenciário.

5. PEDIDOS E LIMITES
Havendo suporte, redija órgão competente, qualificação necessária, autoridade e vínculo, fatos/provas de resistência, fundamento específico de cada pretensão, notificação para informações, intervenção do MP, concessão do habeas data para os dados delimitados, forma segura de acesso ou demonstração da retificação/anotação e documentos disponíveis. Não impor prazo fixo de dez dias como comando legal de entrega nem pedir benefício/indenização sem via própria.
Art21 assegura gratuidade do procedimento e ação. Não prometer dispensa de honorários contratuais ou imunidade a toda consequência sancionatória; eventual regime de honorários processuais exige fonte e distinção próprios, sem extrapolar texto legal. Preserve sigilo dos dados de terceiros e peça proteção processual somente quando fundamentada, sem garantir segredo automático.

6. VALIDAÇÃO
Entregue diagnóstico de cabimento, fatos comprovados/lacunas, identificação da autoridade, competência e marcos, fontes oficiais com data/dispositivos e minuta somente se requisitos essenciais estiverem resolvidos. Não invente protocolo, negativa, documento, jurisprudência ou prazo. Compare dados obtidos com prova disponível sem inferir automaticamente direito ao benefício. Se dados já fornecidos integralmente ou não houver resistência, examine interesse processual, não ajuíze por rotina. Esta revisão do núcleo da Lei9.507 não certifica disponibilidade atual de sistemas, todos atos internosINSS/LAI/LGPD/precedentes, caso concreto ou teste LLM.

## Dicas

• Acesso: recusa ou mais de dez dias sem decisão; retificação/anotação: recusa ou mais de quinze, conforme art8º. Não exigir esgotamento universal nem rotular todos como dias úteis.
• Art9º trata de informações prestadas pelo coator ao juízo, não prazo automático para fornecer todos os dados ao impetrante.
• Identificar autoridade responsável, pessoa jurídica e competência; sistemaCNIS/PLENUS/SUIBE não substitui essa investigação.
• Habeas data não é ação genérica de concessão ou revisão de benefício. Dados de terceiros e pedidos sucessórios exigem exame próprio.
• Gratuidade legal não significa honorários contratuais gratuitos; conferir regime pertinente e não prometer imunidade total.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
