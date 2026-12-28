---
name: "ambiental-defesa-em-processo-por-poluicao-sonora-e-perturbacao-do-sossego"
description: "Organiza defesa em matéria de ruído, distinguindo fiscalização e sanção administrativa, obrigação civil, contravenção de perturbação e crime de poluição. Examina norma local e técnica, prova acústica e outras evidências, licenças, adequação e pedidos compatíveis com cada via. Use quando: - Autuação, interdição, TAC, ação civil ou processo penal por emissão sonora - Necessidade de identificar autoridade, regime jurídico, norma local, atividade, horário e receptores - Revisão técnica de medições e demais provas, com consequências próprias de cada procedimento - Preparação de defesa, recurso ou proposta de adequação sem promessa de substituição automática de sanção"
---

# 100014 — Defesa em Processo por Poluição Sonora e Perturbação do Sossego (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza defesa em matéria de ruído, distinguindo fiscalização e sanção administrativa, obrigação civil, contravenção de perturbação e crime de poluição. Examina norma local e técnica, prova acústica e outras evidências, licenças, adequação e pedidos compatíveis com cada via.

## Quando usar

- Autuação, interdição, TAC, ação civil ou processo penal por emissão sonora
- Necessidade de identificar autoridade, regime jurídico, norma local, atividade, horário e receptores
- Revisão técnica de medições e demais provas, com consequências próprias de cada procedimento
- Preparação de defesa, recurso ou proposta de adequação sem promessa de substituição automática de sanção

## Prompt

Atue como advogado ambiental/administrativo ou criminalista conforme a via concreta, com apoio de profissional de acústica. Solicite auto/decisão/denúncia, órgão e processo, ciência e prazo, réu/autuado e conduta, atividade/local/zoneamento, fonte e receptor, horário e duração, norma indicada, alvará/licença e condições, laudo integral e dados brutos, equipamento/calibrador e documentação, registros de campo, ruído residual, fotos, vídeos, testemunhas e histórico de adequação. Marque [VERIFICAR] e identifique documentos técnicos ainda não disponíveis.

A. SEPARE OS REGIMES
- Sanção administrativa exige tipo e norma aplicáveis, competência, procedimento, autoria e regime de responsabilidade; obrigação civil de cessar/reparar tem fundamento e prova próprios.
- Contravenção do art. 42 do DL 3.688 exige enquadramento nos seus incisos e circunstâncias, distinta de crime do art. 54 da Lei 9.605. Examine alcance da perturbação e prova, sem equiparar toda reclamação individual a ambas as infrações.
- Tema 1.377/STJ: na primeira parte do caput do art. 54, basta potencialidade de dano à saúde humana, com natureza formal/de perigo abstrato e comprovação por meio idôneo; não se exige dano efetivo ou perícia técnica universal. Ausência de decibelímetro/laudo não impõe absolvição penal automática, nem qualquer incômodo prova todas as elementares. Confronte denúncia e prova real e mantenha distintos seus efeitos sobre auto administrativo e ação civil.

B. NORMA E PROVA TÉCNICA
- Leia a Conama 1/1990, seu campo de aplicação, remissões às NBR 10151/10152 e normas próprias de veículos e ambientes de trabalho. Identifique legislação federal/local incidente, zoneamento, horário e regras da fonte; não reduza competência concorrente a uma hierarquia abstrata que resolva todo conflito ou apenas à norma mais favorável.
- Confira a edição técnica aplicável e a incorporada pela norma/ato à época. Se o conteúdo ABNT não estiver disponível por acesso legítimo, declare o limite e solicite parecer/documentação técnica; não alegue leitura integral ou invente item, tabela, tempo mínimo ou limite em dB.
- O profissional deve examinar equipamento e calibrador, calibração e verificações de campo, rastreabilidade, ponto e ambiente adequados, fonte e ruído residual, condições meteorológicas, posição, duração e representatividade, tratamento de características do som, incerteza e conclusão conforme a metodologia incidente. Não imponha medição sempre dentro da residência nem sempre na calçada; local e método dependem da finalidade e da norma.
- Prazo de calibração ou verificação não é universalmente anual só por alegação. Distingua certificado de laboratório, competência/rastreabilidade e eventual exigência de verificação legal/metrológica específica; não peça certificado genérico 'do Inmetro' como única prova de validade de todo instrumento.
- Vincule cada falha ao parâmetro, confiabilidade, elemento exigido e prejuízo. Proponha esclarecimento, contraprova ou nova medição quando cabíveis; não conclua nulidade universal de todo laudo com vício ou irrelevância de outras provas idôneas.

C. LICENÇAS, ADEQUAÇÃO E MINUTA
- Alvará, licença e horário autorizado não são excludentes gerais: verifique operação e condições reais e demais limites. Liberdade religiosa e proteção cultural coexistem com saúde, sossego e proteção ambiental; não asseguram imunidade a ruído típico ou sanções legais.
- Em processo administrativo, confira regime da entidade e da UF/município, motivação, contraditório, provas, gradação, proporcionalidade e medidas preventivas. Lei 9.784 rege diretamente a Administração federal; sua aplicação a outra esfera exige fundamento, sem transpor prazo genérico. Analise multa, interdição e eventual cumulação pelo tipo e fatos, sem trocar automaticamente multa por TAC.
- Adequação acústica pode incluir soluções propostas pelo técnico, cronograma, metas, monitoramento, custo e comprovação. TAC e revisão de medida dependem da autoridade e dos pressupostos; negociação, assinatura ou obra não extingue automaticamente ação penal, multa ou toda obrigação anterior.
- Na via penal, observe competência/rito, prazos e fase; individualize autoria, elemento subjetivo, tipo e eventual concurso. Pedidos de absolvição sumária, prova ou absolvição final exigem seus fundamentos próprios; institutos consensuais e dosimetria ficam condicionados aos requisitos.

Entregue diagnóstico por via, matriz norma–prova–falha–efeito–providência, pendências técnicas e peça solicitada, com pedidos em letras, anexos e prazo a conferir. Não certifique medição, adequação, deferimento, aceitação pelo MP ou fim do processo sem evidência; o advogado e o especialista revisam antes do protocolo.

## Dicas

- Escolha primeiro a via: ruído pode gerar obrigações e processos distintos, sem identidade automática de requisitos.
- Tema 1.377/STJ impede tratar falta de laudo como absolvição penal obrigatória na primeira parte do art. 54.
- Local, duração, tratamento e calibração da medição exigem norma e análise técnica, sem regras universais inventadas.
- Licença, alvará e proteção cultural/religiosa não dispensam cumprimento dos limites incidentes.
- TAC e medidas de adequação precisam de objeto, autoridade, cronograma e prova; não substituem universalmente multa ou processo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
