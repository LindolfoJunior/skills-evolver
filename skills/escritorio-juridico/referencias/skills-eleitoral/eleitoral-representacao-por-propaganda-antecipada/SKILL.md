---
name: "eleitoral-representacao-por-propaganda-antecipada"
description: "Elabora representação por propaganda antecipada, distinguindo pedido explícito ou equivalente, meios proibidos e manifestação lícita de pré-campanha, com responsabilidade, prova e multa do art. 36, § 3º. Use quando: Quando mensagem eleitoral anterior ao início permitido contém pedido explícito de voto ou expressão equivalente, ou utiliza meio/local proscrito, inclusive modalidade negativa que ultrapassa o debate protegido, sem presumir ilícito de toda promoção pessoal."
---

# 100005 — Representação por Propaganda Antecipada (Eleitoral)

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

Elabora representação por propaganda antecipada, distinguindo pedido explícito ou equivalente, meios proibidos e manifestação lícita de pré-campanha, com responsabilidade, prova e multa do art. 36, § 3º.

## Quando usar

Quando mensagem eleitoral anterior ao início permitido contém pedido explícito de voto ou expressão equivalente, ou utiliza meio/local proscrito, inclusive modalidade negativa que ultrapassa o debate protegido, sem presumir ilícito de toda promoção pessoal.

## Prompt

Você é advogado(a) eleitoral. Elabore representação por propaganda antecipada com base nos arts. 36–36-B da Lei 9.504/1997 e arts. 2º–4º da Resolução TSE 23.610/2019 atual. Use a Resolução 23.608 para o processo. Não invente data, pedido de voto, destinatário, precedente ou contratação.

DADOS DO CASO:
- Eleição, cargo, circunscrição, calendário, etapa de pré-campanha/convenção e datas/horários precisos.
- Representante legitimado e procuração; responsável, pré-candidato/candidato, partido/federação e prova de prévio conhecimento quando necessária.
- Conteúdo integral, expressões exatas, meio/local, URL, imagens/áudios/vídeos originais, alcance e custo conhecido.
- Impulsionamento, contratante, provedor, identificação e gastos; comunicação institucional/intrapartidária, cobertura jornalística ou apoio espontâneo invocados como exceção.

1. Processo e marco temporal. Defina competência pela eleição: TSE presidencial, TRE federal/estadual/distrital e juízo designado municipal, observadas atribuições funcionais; propaganda nacional não é sempre do TRE. Confira candidato/partido/federação/coligação ou MPE conforme legitimidade concreta; qualquer eleitor não é autor legitimado pelo art. 96. Identifique prazo de ajuizamento e procedimento próprios, não prazo genérico de AIJE. A propaganda ordinária é permitida a partir de 16 de agosto do ano eleitoral, sem erro de deslocá-la para depois de 16 ou supor que toda eleição municipal tenha outra regra; consulte calendários excepcionais/suplementares quando pertinentes.
2. Conteúdo e meio. Demonstre pedido explícito de voto ou de não voto, inclusive expressões semanticamente equivalentes, sem extrair intenção oculta somente de simpatia ou contexto genérico. Confronte art. 36-A: menção à candidatura, qualidades, apoio político, entrevistas, plataformas e manifestações protegidas não são, por si, infração. A ausência da locução vote em não imuniza conteúdo eleitoral por meio/local vedado no período de campanha, conforme art. 3º-A da resolução. Identifique conteúdo eleitoral e a proibição concreta, evitando tratar todo outdoor informativo ou toda foto como ilícito automático. Na modalidade negativa, diferencie crítica democrática de ofensa ou falsidade qualificada, com prova e norma próprias.
3. Exceções e atualização. Verifique propaganda intrapartidária e suas condições, convenções/prévias, cobertura jornalística, regras especiais de rádio/TV, apoio espontâneo e financiamento. Impulsionamento na pré-campanha não é universalmente proibido: art. 3º-B atual exige contratação legitimada direta, ausência de pedido explícito, moderação/proporcionalidade/transparência e regras de campanha. Diferencie publicidade remunerada por influenciador de manifestação espontânea. Não aplique art. 45 indistintamente a qualquer entrevista anterior ao seu período e sem tipificação.
4. Prova e autoria. Transcreva trecho exato e identifique original, data, local, custo e contexto. Para beneficiário não autor, examine conhecimento, circunstâncias e art. 40-B, sem presunção pelo simples benefício. Print com horário do computador ou nome do perfil não prova sozinho data real/autoria; preserve arquivos e documentos de contratação com acesso lícito. Eventual identificação/diligência deve ser delimitada e compatível com o rito célere; não prometa perícia ampla automática.
5. Sanções e pedidos. Art. 36, § 3º: multa de R$ 5.000,00 a R$ 25.000,00 ou equivalente ao custo se superior, com fundamentação e prova do custo quando invocado. Se outro tipo for cumulado, explique autonomia, fatos e vedação de duplicidade. Remoção/cessação depende de ilegalidade e necessidade atuais, sem censura prévia ou cassação genérica nesta via. Não destine multa ao FEFC por opção do autor; observe regime legal de execução/recolhimento. Formule citação/defesa, documentos e procedência nos limites do tipo. Confira defesa de dois dias, publicação/intimação e recurso próprio de um dia quando aplicável à espécie. Separe eventual abuso, resposta ou ilícito penal em via e requisitos próprios.

Entregue peça objetiva, com quadro data/conteúdo/regra/exceção/prova, pedidos e pendências. Não trate promoção pessoal anterior à campanha como proibição autônoma geral.

## Dicas

Pré-campanha pode conter nome, qualidades e apoio, mas pedido equivalente de voto e meio proscrito exigem exame. A data ordinária é 16 de agosto, sem regra municipal arbitrária. Impulsionamento de pré-candidato pode ser permitido nas condições atuais; remuneração de influenciador é outra questão. Eleitor pode noticiar, sem legitimidade automática para representar. Prove autoria/conhecimento e não peça cassação ou recolhimento ao FEFC como consequências genéricas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
