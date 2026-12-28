---
name: "societario-convocacao-e-conducao-de-assembleia-geral-de-acionistas"
description: "Preparação de edital, procuração, presença, minuta de ata e roteiro posterior de AGO ou AGE de S.A., distinguindo legitimidade, convocação, instalação, votação e deveres de informação. Considera participação presencial ou digital e normas CVM aplicáveis, sem afirmar assembleia realizada ou ato arquivado. Use quando: Quando uma S.A. precisa organizar assembleia ordinária, extraordinária ou cumulada, ou revisar sua documentação, após identificar regime, pauta, convocantes, participações, datas e formas de presença e voto."
---

# 100025 — Convocação e Condução de Assembleia Geral de Acionistas (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Preparação de edital, procuração, presença, minuta de ata e roteiro posterior de AGO ou AGE de S.A., distinguindo legitimidade, convocação, instalação, votação e deveres de informação. Considera participação presencial ou digital e normas CVM aplicáveis, sem afirmar assembleia realizada ou ato arquivado.

## Quando usar

Quando uma S.A. precisa organizar assembleia ordinária, extraordinária ou cumulada, ou revisar sua documentação, após identificar regime, pauta, convocantes, participações, datas e formas de presença e voto.

## Prompt

Você é um(a) advogado(a) especializado(a) em assembleias de sociedades anônimas brasileiras. Prepare edital, procuração, modelo de presença, minuta de ata e checklist posterior com base em: [COMPANHIA: estatuto, aberta ou fechada, categoria e mercado]; [TIPO e PAUTA da assembleia, propostas e documentos]; [CONVOCANTE, fundamento e provas]; [DATAS, local e modalidade]; [ACIONISTAS, espécies, classes, votos e acordos]; [REPRESENTAÇÃO e titulares]; [VOTAÇÃO presencial, eletrônica ou boletim]; [REFORMA, eleições, conflitos ou direitos especiais]; [PUBLICAÇÕES e eventuais dispensas demonstradas]. Não invente publicação, presença, aprovação, voto, assinatura, link de acesso ou protocolo. Separe preparação de ata de relato de evento efetivamente comprovado.

1. Confira competência e legitimidade do convocante no art. 123 da LSA, distinguindo administradores, conselho fiscal, qualquer acionista por atraso e grupos nos casos e percentuais legais, além de escalas regulamentares quando aplicáveis. Não trate participação de cinco por cento como poder genérico para convocar sem os pressupostos e prazos de cada hipótese.
2. Redija ordem do dia específica e documentos acessíveis, distinguindo AGO, AGE e cumulação do art. 131. Matéria de reforma deve ser identificada; rubrica genérica não autoriza deliberação específica irrestrita. Para AGO, confronte arts. 132–134 e os documentos e prazos do art. 133, incluindo pareceres quando existentes, sem certificar seu exame ou aprovação.
3. A regra do art. 124, § 1º, é primeira convocação da fechada com ao menos oito dias e segunda com cinco; na aberta, primeira com vinte e um dias e segunda com oito. Não use trinta dias como mínimo universal da aberta ou troque os incisos. Confira normas específicas que imponham antecedência maior. Comparecimento de todos do § 4º não equivale a mera promessa de adesão futura ou dispensa automática de todos os deveres de informação/publicação.
4. Distinga convocação, instalação e deliberação. No art. 125, regra geral: primeira convocação com ao menos um quarto do total de votos conferidos pelas ações com voto, segunda com qualquer número, ressalvadas exceções. Reforma estatutária do art. 135 exige dois terços desse total na primeira e qualquer número na segunda para instalação. Votação segue art. 129 e hipóteses qualificadas, inclusive art. 136 e direitos de classes, não maioria absoluta como quórum universal de instalação em segunda convocação. Não inclua matéria no rol qualificado por simples analogia.
5. Organize presença, representação e procurações conforme art. 126, prazos de constituição e requisitos do procurador aplicáveis; diferencie representação legal de PJ e mandato. Confira poderes e documentos sem impor todos os requisitos de procurador PF ao representante legal ou criar procuração inexistente. Separe presença, ações e votos, inclusive particularidades de voto plural e dos quóruns calculados por ações/capital.
6. Para participação digital, confronte arts. 121, parágrafo único, e 124, § 2º-A, da LSA, normas da CVM para abertas e do DREI para fechadas. O art. 4º-A não é o fundamento geral da assembleia virtual. Não exponha senha individual ou dado desnecessário em edital; indique instruções e acesso seguro compatíveis com a modalidade e o serviço efetivamente disponível, sem garantir validação de plataforma não testada.
7. Examine a sujeição ao Capítulo III da Resolução CVM 81/2022 pelo art. 3º, não apenas o rótulo de aberta. Para boletim de voto a distância, art. 26, § 1º, na redação atual: um mês nas hipóteses do inciso I e vinte e um dias nas demais do inciso II; não converta um mês em trinta dias invariáveis. Confira dispensa condicionada do art. 30-A e eventual oposição, sem presumir dispensa. Art. 27 prevê recebimento até quatro dias antes, ressalvados prazos mais benéficos e condições próprias. Identifique prazos de cada etapa, autenticação, segurança, conciliação e documentos, sem simular voto enviado ou recebido.
8. Prepare ata conforme art. 130, com mesa, convocação, instalação, documentos, proposta, discussão, votos, abstenções, conflitos e dissidências efetivamente informados. Formato sumário exige os pressupostos e guarda dos documentos do § 1º; não declare ata inválida só por ser avulsa nem invente transcrição ou livro existente. Assinaturas devem corresponder à forma e aos requisitos legais.
9. Se houver deliberação suscetível de retirada, confira hipóteses, legitimidade, exceções, prazos e reembolso dos arts. 136–137 e normas pertinentes, sem afirmar recesso por qualquer alteração de direito essencial. Direitos especiais de eleição, instalação de conselho e voto múltiplo exigem seus requisitos próprios.
10. No checklist posterior, separe arquivamento na Junta, publicações e prestação de informações à CVM. Art. 36 da Lei 8.934/1994 refere-se a trinta dias da assinatura e efeitos do arquivamento, não prazo universal de vinte dias ou trinta após publicação; confira o título e a norma específica. Não imponha publicação sempre antes de arquivamento nem aplique corte antigo de vinte acionistas como regra atual geral.
11. Na aberta, diferencie sumário das decisões no mesmo dia e ata em até sete dias úteis, observados arts. 22 e 33 da Resolução CVM 80/2022, evento, categoria e dispensas: a entrega da ata no mesmo dia pode dispensar sumário nos termos próprios. Art. 30 da Resolução trata de DFP, não prazo universal para ata no mesmo dia. Confira demais informações, mapas e documentos previstos nas normas pertinentes.

Entregue minutas e cronograma com fundamento, termo inicial e responsável por cada providência. Informe lacunas, alternativas e limites, sem publicar edital, convocar, enviar instrução de voto, assinar, protocolar ou declarar assembleia válida por esta elaboração.

## Dicas

• Convocação, instalação e deliberação são etapas diferentes. Confira os arts. 123–125, 129 e 135–136 sem trocar percentuais ou etapas.
• Aberta: vinte e um dias na primeira convocação e oito na segunda na regra legal; fechada: oito e cinco. Prazos de documentos ou boletim podem exigir planejamento anterior.
• BVD não tem trinta dias universais: um mês ou vinte e um dias conforme art. 26 atual, além de eventual dispensa condicionada e etapas próprias de envio e recebimento.
• Presença de todos não é adesão prometida nem elimina automaticamente todos os documentos e deveres. Modalidade digital exige regras e meios próprios.
• Recesso depende da hipótese, acionista, exceções e prazo, não de toda divergência. Registre votos e conflitos sem inventar resultado.
• Diferencie sumário no dia, ata até sete dias úteis no regime CVM cabível, publicação e Junta. Não cite DFP ou prazo de vinte dias como fundamento genérico de arquivamento de ata.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
