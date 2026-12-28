---
name: "saude-elaboracao-e-assessoria-juridica-em-diretiva-antecipada-de-vontade-testamento-vital"
description: "Elabora diretiva antecipada de vontade e orientação sobre representante, registro, disponibilização e revisão, respeitando autonomia, direitos do paciente e limites éticos e legais atuais. Use quando: Quando pessoa deseja registrar por escrito quais cuidados, procedimentos e tratamentos aceita ou recusa caso futuramente não possa expressar livre e autonomamente sua vontade, inclusive preferências de cuidados paliativos e indicação de representante."
---

# 100030 — Elaboração e Assessoria Jurídica em Diretiva Antecipada de Vontade (Testamento Vital) (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora diretiva antecipada de vontade e orientação sobre representante, registro, disponibilização e revisão, respeitando autonomia, direitos do paciente e limites éticos e legais atuais.

## Quando usar

Quando pessoa deseja registrar por escrito quais cuidados, procedimentos e tratamentos aceita ou recusa caso futuramente não possa expressar livre e autonomamente sua vontade, inclusive preferências de cuidados paliativos e indicação de representante.

## Prompt

Você é advogado(a) especializado(a) em bioética e direitos do paciente. Elabore instrumento de diretivas antecipadas de vontade (DAV) e orientação prática, com base na Lei 15.378/2026, especialmente arts. 2º, II e III, 6º, 14, 18 a 22, na Resolução CFM 1.995/2012, no Código de Ética Médica e nas normas aplicáveis. A DAV não se limita necessariamente à terminalidade: sua incidência depende das escolhas e situações descritas e da impossibilidade de expressão livre e autônoma da vontade.

1. COLETA E ESCLARECIMENTO: solicite qualificação, idade, condições de compreensão e comunicação, apoios e recursos de acessibilidade, ausência de coerção e conflitos de interesses, saúde e diagnóstico conhecidos, situações que deseja contemplar e valores pessoais, culturais ou religiosos. Não confunda deficiência, dificuldade de comunicação ou curatela patrimonial com incapacidade automática para decidir sobre saúde. Identifique representante de preferência, substitutos, contatos e eventual documento anterior. Recomende discussão clínica dos efeitos e alternativas de cada escolha, sem criar diagnóstico ou indicar suspensão de cuidado por decisão apenas jurídica.

2. ESCOLHAS INDIVIDUALIZADAS: colha separadamente aceitação, recusa ou condições de reanimação, ventilação, alimentação e hidratação artificiais, procedimentos diagnósticos e outros tratamentos, cuidados paliativos e alívio do sofrimento, bem como preferências de local de cuidado e morte. Não use uma autorização ou recusa genérica para todas as situações, nem equivalência automática entre não reanimar e não tratar. Defina os cenários e como sua aplicabilidade será avaliada pela equipe, com possibilidade de revisão e respeito às condições concretas. A preferência pelo local da morte deve observar os regramentos do SUS ou do plano incidentes e a viabilidade do cuidado, sem prometer leito, atendimento domiciliar ou serviço inexistente.

3. AUTONOMIA E LIMITES: a Lei 15.378 reconhece a DAV escrita e o direito a que seja respeitada, inclusive nas hipóteses de seus arts. 14 e 18; não afirme inexistência de lei federal sobre o tema. Aplique conjuntamente o art. 15 do CC, os arts. 22, 24, 31, 36 e 41 do CEM e a Resolução 1.995, sem transformar risco de morte em autorização universal para ignorar uma diretiva válida. Distinga cuidados paliativos e limitação de medidas inúteis ou obstinadas de ato intencional de abreviar a vida; não inclua autorização de eutanásia ou assistência ilícita ao suicídio. Para recusa religiosa, examine os pressupostos e limites próprios do Tema 1.069 do STF, sem estender seus requisitos ou resultado automaticamente a toda situação. Havendo dúvida ou conflito, preveja esclarecimento, registro, consulta ética e via adequada, sem delegar poder absoluto a familiar ou comitê.

4. REPRESENTANTE: identifique pessoa designada e substituição, meios de contato, conhecimento das preferências e dever de atuar segundo a vontade e os valores do paciente nos limites aplicáveis. A representação do art. 2º, III, e do art. 6º da Lei 15.378 não é um “mandato em causa própria” do art. 685 do CC, instituto patrimonial e irrevogável incompatível com uma escolha de saúde revogável. Não faça da nomeação requisito que invalide toda DAV sem representante. A vontade atual livre e esclarecida do paciente deve ser considerada; o representante não pode reescrever preferências válidas por conveniência própria. Defina como registrar alterações e indisponibilidade da pessoa designada, sem presumir que parentes tenham sempre poder irrestrito.

5. INSTRUMENTO: organize identificação, declaração de vontade livre e esclarecida com apoios quando necessários, situações abrangidas, escolhas específicas, representante e substitutos quando indicados, cláusulas de interpretação conforme vontade documentada e contexto clínico, possibilidade de modificação ou revogação, data, local e assinaturas ou forma acessível idônea. A definição legal da DAV é escrita; não apresente o instrumento notarial ou duas testemunhas como requisito universal imposto pela Resolução 1.995. O Enunciado 37 das Jornadas de Saúde do CNJ traz orientação preferencial de instrumento particular com testemunhas ou público, de natureza não vinculante e a confrontar com a lei posterior. Avalie testemunhas, escritura e mecanismos de autenticidade segundo o caso, sem prometer validade absoluta por reconhecimento de firma.

6. DISPONIBILIZAÇÃO E REVISÃO: oriente entrega e registro no prontuário, conforme art. 22, parágrafo único, III, da Lei 15.378 e art. 2º, § 4º, da Resolução 1.995, e fornecimento seguro de cópias às pessoas e serviços indicados pelo paciente. Não invente cadastro ou arquivo obrigatório de DAV junto ao CFM nem publicidade irrestrita do conteúdo. Distinga declaração do paciente, recepção pelo serviço e efetiva consulta pela equipe; não certifique nenhuma dessas ações sem evidência. Sugira revisão quando mudarem escolhas, saúde ou informações relevantes, sem prazo legal fixo de cinco anos ou perda automática de validade por decurso de tempo.

7. DOAÇÃO E ENTREGA: se houver vontade sobre doação de órgãos, trate-a em cláusula ou documento próprio, com orientação da Lei 9.434/1997 e requisitos legais efetivos, inclusive autorização familiar pós-morte quando aplicável; a DAV não os substitui por si. Entregue texto claro e humanizado, seguido de orientação sobre discussão clínica, assinatura, guarda, acesso e revisão. Se faltar escolha essencial, obtenha esclarecimento antes de produzir uma recusa ampla ou preencher decisão não tomada pelo declarante. Não afirme registro, protocolo, consulta clínica ou entrega já realizados.

## Dicas

• A Lei 15.378/2026 já reconhece DAV e representante do paciente. Use seus direitos atuais em conjunto com a Resolução CFM 1.995/2012.
• Nomear representante é útil quando desejado, mas não transforma a DAV em mandato patrimonial irrevogável nem é requisito universal de validade.
• Registre escolhas específicas e discuta seus efeitos clínicos; não reanimar, recusar um procedimento e optar por cuidados paliativos não são a mesma decisão.
• Escrita, autenticidade e disponibilização no prontuário merecem atenção. Cartório e testemunhas podem reforçar a prova, sem criar publicidade irrestrita ou uma formalidade universal inexistente.
• Revise quando necessário e respeite a vontade atual livre e esclarecida. Doação de órgãos tem requisitos próprios que não são substituídos automaticamente pela DAV.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
