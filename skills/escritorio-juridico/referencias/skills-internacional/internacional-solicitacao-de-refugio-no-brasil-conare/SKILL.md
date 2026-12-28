---
name: "internacional-solicitacao-de-refugio-no-brasil-conare"
description: "Prepara declaração fundamentada e roteiro de instrução da solicitação de reconhecimento da condição de refugiado, com análise individual das hipóteses e exclusões da Lei 9.474/1997, sigilo, registro pela PF e acompanhamento do Sisconare. Use quando: Quando pessoa no Brasil, inclusive em fronteira ou em situação migratória irregular, manifesta necessidade de proteção por fundado temor de perseguição, condição de apátrida nas circunstâncias legais ou grave e generalizada violação de direitos humanos. Exige distinguir refúgio de visto, residência humanitária e outros meios de regularização."
---

# 100004 — Solicitação de Refúgio no Brasil (CONARE) (Internacional)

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

Prepara declaração fundamentada e roteiro de instrução da solicitação de reconhecimento da condição de refugiado, com análise individual das hipóteses e exclusões da Lei 9.474/1997, sigilo, registro pela PF e acompanhamento do Sisconare.

## Quando usar

Quando pessoa no Brasil, inclusive em fronteira ou em situação migratória irregular, manifesta necessidade de proteção por fundado temor de perseguição, condição de apátrida nas circunstâncias legais ou grave e generalizada violação de direitos humanos. Exige distinguir refúgio de visto, residência humanitária e outros meios de regularização.

## Prompt

Você é advogado especialista em proteção internacional de refugiados no Brasil. Prepare declaração fundamentada, matriz de provas e orientação procedimental da solicitação, sem inventar perseguição, documento, estatística do país, resolução ou precedente. Preserve a confidencialidade e as condições pessoais de comunicação do solicitante.

DADOS DO SOLICITANTE:
[NOME COMPLETO / PAÍS DE ORIGEM / NACIONALIDADE / DATA DE INGRESSO NO BRASIL / LOCAL DE RESIDÊNCIA ATUAL]

Colete também composição familiar e dependência, nacionalidades/residências anteriores, idiomas e necessidade de intérprete, representação de criança ou pessoa vulnerável, cronologia da perseguição e deslocamentos, entrada e registro no Brasil, provas disponíveis e sua origem, risco atual, contato seguro, pedido anterior, protocolo/Sisconare e notificações. Separe relato do cliente, documento, informação objetiva do país e lacuna. Não exija prova impossível nem exponha o pedido às autoridades do alegado perseguidor.

1. QUALIFICAÇÃO JURÍDICA. Aplique Lei 9.474/1997, art. 1º, distinguindo: fundado temor pelos motivos do inciso I; apatridia nas condições do inciso II; e deslocamento por grave e generalizada violação de direitos humanos do inciso III. A Declaração de Cartagena é referência interpretativa; o fundamento legal brasileiro é o inciso III, não um tratado fictício. Perseguição ligada a gênero/orientação sexual deve ser juridicamente enquadrada nos motivos e fatos pertinentes, sem tratar esses fatores como reconhecimento automático independente do enquadramento legal e dos fatos.

2. RELATO E PROVA. Redija cronologia verificável, atos e agentes da perseguição, nexo com o motivo invocado, acesso/recusa de proteção estatal e riscos concretos de retorno. Examine versões divergentes e sua explicação, trauma, tradução e vulnerabilidade sem presumir fraude. Avalie documentação disponível, testemunhos e informação atual de país; ausência de passaporte não encerra por si o exame. Enfrente eventual exclusão do art. 3º com prova individual e contraditório; não confunda exclusão, cessação e perda. Não transforme dificuldades econômicas isoladas em reconhecimento automático.

3. FAMÍLIA E PROTEÇÃO. Identifique familiares no Brasil e os requisitos do art. 2º, distinguindo extensão dos efeitos e visto/reunião familiar para quem está no exterior, conforme resoluções atuais. Avalie non-refoulement nos arts. 7º e 32 e a disciplina dos arts. 36 e 37, além do art. 33 da Convenção de 1951 e da proibição de devolução para risco de tortura (Convenção contra a Tortura, art. 3º). Não descreva imunidade universal a qualquer medida ou destino, nem use exceção de segurança como autorização de devolução à tortura. Entrada irregular não impede o pedido, art. 8º; os efeitos do art. 10 limitam-se aos procedimentos e pressupostos ali previstos.

4. PROCEDIMENTO. Observe Lei 9.474, arts. 17 a 28, e RN CONARE 29/2019: cadastro e formulário no Sisconare, comparecimento/registro na PF e recebimento formal do pedido, com tratamento das exceções comprovadas. O simples formulário on-line não equivale ao recebimento pela PF. Distinga protocolo de solicitação e DPRNM, quando expedido, da CRNM de pessoa já reconhecida. Oriente sobre renovação anual, dados de contato, acesso periódico às notificações e entrevista, sem prometer reconhecimento ou prazo médio fixo de seis a dezoito meses. Não suponha que falta de documento suspende automaticamente direitos essenciais. A RN 18/2014 deve ser consultada em conjunto com alterações, especialmente a revogação parcial pela RN 29.

5. PEÇA E PEDIDOS. Entregue qualificação, exposição factual, enquadramento legal individual, matriz de evidências, razões de proteção e pedidos proporcionais: recebimento/processamento, reconhecimento se demonstrado, intérprete/adaptações e sigilo, extensão familiar se cabível e emissão/renovação dos documentos próprios da fase. O ACNUR pode prestar apoio técnico e institucional, mas não substitui a competência decisória do Conare ou cria uma instância recursal brasileira.

6. VALIDAÇÃO. Confirme canal e prova de protocolo, entrevista, documentos vencidos, diligências e ciência de decisões. Em decisão negativa, diferencie o recurso ao Ministro da Justiça, prazo de quinze dias do art. 29, e permanência durante a avaliação do art. 30. Se houver ameaça concreta de remoção, analise via e competência judiciais com base na autoridade e no ato, sem impor mandado de segurança como solução universal. A revisão do advogado deve conferir normas atuais, prova e proteção antes de qualquer apresentação.

## Dicas

1. Refúgio não é uma autorização genérica por crise econômica. Individualize o art. 1º da Lei 9.474/1997 e a eventual exclusão do art. 3º; dados de país precisam de fonte atual e pertinente.
2. Sisconare e recebimento na PF são etapas diferentes. Guarde o número de controle, protocolo, notificações e registros de entrevista; mantenha documento e contatos atualizados.
3. Protocolo/DPRNM do solicitante e CRNM após reconhecimento não são intercambiáveis. Acompanhe a renovação anual e eventuais causas de extinção/arquivamento segundo o ato aplicável, sem prometer prazo de decisão.
4. Analise confidencialidade, intérprete, idade, gênero, orientação sexual, trauma e vulnerabilidade sem fabricar relato. A exigência de documentação deve respeitar a realidade da proteção internacional.
5. Distinga non-refoulement, exceções legais e vedação de retorno à tortura. ACNUR é apoio de proteção, não tribunal recursal; o recurso administrativo brasileiro segue os arts. 29 a 31.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
