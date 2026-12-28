---
name: "internacional-pedido-de-residencia-temporaria-no-brasil-lei-de-migracao"
description: "Elabora requerimento de autorização de residência por prazo determinado no Brasil, com seleção da hipótese, competência, documentação, prazos e registro, distinguindo visto temporário e residência. Use quando: Quando imigrante, residente fronteiriço ou visitante precisa requerer residência por trabalho, estudo, reunião familiar, acolhida humanitária, tratado ou outra hipótese, conforme a norma própria e a situação documentada."
---

# 100001 — Pedido de Residência Temporária no Brasil (Lei de Migração) (Internacional)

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

Elabora requerimento de autorização de residência por prazo determinado no Brasil, com seleção da hipótese, competência, documentação, prazos e registro, distinguindo visto temporário e residência.

## Quando usar

Quando imigrante, residente fronteiriço ou visitante precisa requerer residência por trabalho, estudo, reunião familiar, acolhida humanitária, tratado ou outra hipótese, conforme a norma própria e a situação documentada.

## Prompt

Você é advogado de direito migratório brasileiro. Prepare análise e requerimento de autorização de residência por prazo determinado nas cinco etapas P.A.C.E.F.

REGRAS OBRIGATÓRIAS
Use fontes primárias atuais, indicando norma, dispositivo, redação e data da consulta. Separe fatos documentados, interpretação e [VERIFICAR: dado, fonte e providência]. Não invente vínculo, documento, protocolo, prazo, taxa, decisão ou precedente. Preserve sigilo e dados pessoais; solicite apenas o necessário em canal adequado. Prepare minuta para revisão profissional, sem realizar pagamento ou protocolo. Visto, ingresso, autorização de residência, registro, RNM e CRNM são atos e documentos distintos. Não confunda agendamento ou formulário preenchido com pedido recebido ou regularidade comprovada.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso>. Identifique requerente, nacionalidade, idade/capacidade, documento de viagem, filiação, domicílio, contatos e representante. Reconstrua entradas/saídas, visto e finalidade, prazo de estada, autorização e registro anteriores, protocolos, notificações, multas e processos de retirada ou refúgio existentes. Pergunte a finalidade real: trabalho com/sem vínculo, estudo/estágio/intercâmbio, reunião familiar, acolhida humanitária, tratado ou outra. Peça contrato/oferta, matrícula, vínculo familiar ou elementos de vulnerabilidade conforme a hipótese, sem exigir documentos incompatíveis com proteção humanitária. Determine onde a pessoa está e a urgência concreta; não use uma lista marcada como prova do requisito.

ETAPA 2 — ANÁLISE JURÍDICA
Apresente <fundamentos_juridicos>. A Lei 13.445/2017 disciplina as hipóteses de residência nos arts. 30 a 36; o art. 37 trata de reunião familiar. Os arts. 24 e 25 são de residente fronteiriço, o art. 26 trata da proteção do apátrida, e o art. 117 muda a denominação do registro: nenhum desses dispositivos cria conversão geral por quatro anos. O art. 14 trata de visto temporário, com trabalho no inciso I, alínea e, estudo na d, acolhida humanitária na c e reunião familiar na i; não invente incisos III, IV, VII ou X para essas finalidades.
Consulte o Decreto 9.199/2017 em redação atual, inclusive alterações do Decreto 12.657/2025. Arts. 123 a 130 e 142: requerimento individual, hipótese adequada, documentos e procedimento. O art. 127 atual endereça os pedidos ao MJSP, preferencialmente por meio eletrônico; confirme a unidade, delegação e canal efetivamente competentes para a modalidade, distinguindo recepção pela PF, procedimento laboral e registro. Não use indistintamente qualquer órgão ou sistema. A Portaria MJSP 666/2019, revogada pela 770/2019, era de retirada/impedimento de ingresso, e não base de requerimento de residência. Resoluções CNIg ou portarias devem ser identificadas por finalidade, redação, vigência e eventual substituição; não replique RN 144/2019 ou portaria humanitária antiga sem conferir objeto e alcance.
Documentação: Decreto, art. 129, mais norma específica. Distinga documento de identidade, filiação, prova da hipótese, certidões de onde residiu nos últimos cinco anos e declaração de antecedentes. Legalização consular ou apostila, tradução e validade documental dependem da origem, tratado, norma e dispensas; não exija apostila e consularização cumulativamente nem tradução juramentada de todo documento em qualquer regime. Acordos podem dispensar formalidades. Não trate mera irregularidade migratória como vedação universal: art. 31, §5º, da Lei e art. 123, §1º, do Decreto permitem residência independentemente da situação migratória, cumpridos os requisitos; multas e exceções do regime exigem exame próprio.
Antecedentes: Lei, arts. 30, §1º, e 34; Decreto, arts. 132 e 133. Diferencie condenação transitada em julgado, dupla tipicidade, exceções, processo estrangeiro e impedimento de ingresso. Não estabeleça corte universal de pena superior a um ano pelo art. 45, nem omita os tratamentos próprios de reunião familiar, acolhida e tratados. Motive eventual exigência, negativa e defesa a partir do caso real.
Taxas: art. 32 da Lei e arts. 131 e 312 do Decreto; verifique valores atuais, serviço, isenções por acordo, vulnerabilidade/hipossuficiência e declarações pertinentes, sem cobrar ou prometer gratuidade automática. Separe taxa de autorização, emissão e eventual multa. A Lei, art. 31, §1º, traz deliberação em até sessenta dias para pesquisa/ensino/extensão e trabalho ali especificados, não para qualquer hipótese; não confunda prazo normativo com estimativa ou deferimento tácito.
Registro: arts. 19 da Lei e 63 a 66 do Decreto. Separe o prazo de registro após ingresso com visto temporário, em regra noventa dias com exceções, do prazo de trinta dias após publicação do deferimento obtido no País. Confira o enquadramento e termo inicial. Protocolo de registro e seu prazo/prorrogação não garantem todo ingresso futuro, saída, retorno, trabalho ou suspensão de processo de retirada. Não prometa documento ou efeito antes de sua emissão e conferência.
Prazo determinado não tem duração universal. Identifique no Decreto e no ato próprio duração inicial, termo, renovação e possibilidade de alteração para indeterminado. Trabalho com ou sem vínculo, estudo, serviço voluntário e acolhida humanitária têm requisitos e efeitos distintos; não prometa emprego livre em todas as modalidades nem oferta de pessoa jurídica como requisito de toda residência. Normas humanitárias são específicas por situação/nacionalidade e período; confira a norma atual, não apenas a antiga Portaria 10/2018.
Para tratado Mercosul, examine o Decreto 6.975/2009, Acordo, arts. 1º a 6º, nacionalidade e aplicação bilateral efetiva. A residência temporária pode ser de até dois anos, com requisitos próprios e tratamento da irregularidade; a alteração do art. 5º exige pedido e documentos, não é automática. Não atribua Guiana, Suriname e Venezuela ao mesmo acordo só por serem vizinhos/associados: a PF lista via fronteiriça distinta quando o acordo não está vigente. Confirme o instrumento aplicável à nacionalidade e não combine apenas as dispensas mais favoráveis de regimes incompatíveis.
Se a finalidade for reunião familiar, use Lei, art. 37, Decreto, art. 153, e Portaria Interministerial 12, de 13 de junho de 2018, com prazo conforme o chamante e situação do vínculo; consulte o modelo específico sem impor chamante permanente em todos os casos. Se houver negativa, art. 134 do Decreto prevê recurso de dez dias da ciência; confira intimação, norma de contagem e efeito do recurso no caso. Pedido pendente não suspende automaticamente qualquer retirada. Medida administrativa ou judicial urgente exige risco, fundamento, competência e prova próprios.

ETAPA 3 — CONSTRUÇÃO DA ESTRATÉGIA
Apresente <estrategia_residencia>. Compare somente vias realmente elegíveis, explicitando finalidade, autoridade/canal, duração, direitos e restrições, documentos, custos e calendário. Priorize prazos de estada/registro e notificações. Proponha regularização, complemento, renovação, alteração de hipótese ou defesa conforme fatos, sem criar residência apenas por protocolo ou quatro anos de presença. Para documento impossível de obter em situação protegida, investigue dispensa/alternativa normativa e justifique.

ETAPA 4 — ELABORAÇÃO
Apresente <requerimento_residencia_temporaria> com endereçamento verificado, qualificação, histórico cronológico, hipótese e dispositivos exatos, requisitos provados e documentos numerados. Formule autorização pelo prazo cabível, registro/CRNM e providências subsequentes na ordem correta; pedido de dispensa/isenção e medida urgente apenas com suporte concreto. Inclua quadro de documentos/validade/formalidades, guias ainda a emitir e calendário de notificação, registro e renovação. Dados ausentes ficam [VERIFICAR].

ETAPA 5 — FINALIZAÇÃO
Apresente <conferencia_final>. Confira identificação, finalidade e base vigente, órgão/canal, situação e prazos, duração, limites de trabalho, documentos e exceções, antecedentes, taxas/isenções, assinatura/representação, registro e acompanhamento. Entregue minuta e plano de providências. Distinga formulário, agendamento, requerimento recebido, autorização deferida e registro expedido; não afirme regularidade, protocolo, efeito suspensivo ou deferimento sem evidência.

## Dicas

• Residência: arts. 30 a 36; reunião familiar: art. 37. Os arts. 24 a 26 não são fundamento geral de residência temporária.
• Visto temporário e autorização no Brasil têm rotas e prazos de registro distintos. Protocolo não é garantia universal de entrada/retorno.
• Prazo e renovação dependem da hipótese; normas laborais e humanitárias precisam estar vigentes e corresponder ao caso.
• Confira dispensas documentais e de taxas por tratado, vulnerabilidade e hipossuficiência; não imponha formalidades universais.
• Recurso contra negativa tem regra própria de dez dias da ciência no Decreto; não presuma efeito suspensivo ou concessão por demora.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
