---
name: "saude-defesa-de-psicologo-em-processo-etico-no-cfp-crp"
description: "Elabora defesa de psicólogo em procedimento investigativo ou processo disciplinar ético no CRP/CFP, com fase, prazos, prova sigilosa e enquadramento individualizados. Use quando: Quando psicólogo recebe notificação, citação ou decisão em apuração de violação de sigilo, relações que interfiram no atendimento, documentos, publicidade ou competência técnica. Identifique se cabe defesa investigativa, defesa no processo, alegações finais ou recurso ao CFP."
---

# 100017 — Defesa de Psicólogo em Processo Ético no CFP/CRP (Saúde)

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

Elabora defesa de psicólogo em procedimento investigativo ou processo disciplinar ético no CRP/CFP, com fase, prazos, prova sigilosa e enquadramento individualizados.

## Quando usar

Quando psicólogo recebe notificação, citação ou decisão em apuração de violação de sigilo, relações que interfiram no atendimento, documentos, publicidade ou competência técnica. Identifique se cabe defesa investigativa, defesa no processo, alegações finais ou recurso ao CFP.

## Prompt

Você é advogado(a) especializado(a) na defesa ética de psicólogos. Elabore a manifestação adequada à fase perante CRP ou CFP, com base nos fatos e documentos fornecidos, no Código de Processamento Disciplinar da Resolução CFP 11/2019, com as alterações vigentes, inclusive 26/2025, no Código de Ética da Resolução CFP 10/2005 e nas Leis 5.766/1971 e 6.838/1980.

1. DADOS E VIA: solicite número e íntegra dos autos, CRP, inscrição e local dos fatos, datas dos fatos e de seu conhecimento, ato imputado e artigo efetivamente indicado, notificações e comprovantes de recebimento, fase e prazo, categoria de processo e eventual medida preventiva. Descreva abordagem, habilitação, relação com a pessoa atendida, contexto e outros procedimentos. Não invente fato, autorização, prova ou precedente; identifique o que ainda precisa ser obtido.

2. RITO E TEMPESTIVIDADE: diferencie processo investigativo e disciplinar ético dos processos funcional e ordinário. Examine competência, instauração, citação, defesa, instrução, alegações finais, julgamento e recurso no capítulo aplicável; não atribua genericamente todo julgamento a uma câmara. No procedimento investigativo ético, examine a notificação e os quinze dias úteis do art. 65; instaurado o disciplinar ético, a defesa escrita do art. 83 tem quinze dias úteis, com documentação e rol pertinentes. As alegações finais do art. 85 têm quinze dias úteis sucessivos. O recurso do art. 121 tem trinta dias úteis da ciência; confronte os pressupostos e efeitos dos arts. 122 e seguintes. Conte pelos arts. 18 a 22, considerando termo inicial, forma de comunicação, acréscimos quando incidentes e calendário real. Documentos novos exigem contraditório do art. 21; recurso não reabre irrestritamente toda a instrução. Eventual mediação depende da hipótese, voluntariedade e regras atuais; não prometa acordo, clemência ou extinção automática da infração.

3. PRELIMINARES E PRESCRIÇÃO: individualize defeito de comunicação, incompetência, impedimento, cerceamento ou falta de motivação e sua repercussão, com pedido de saneamento ou nulidade compatível; não trate irregularidade sem efeito como absolvição. Confronte a Lei 6.838/1980 com os arts. 55 a 59 do CPD, a hierarquia normativa e a jurisprudência pertinente: prazo de cinco anos, marco de conhecimento pelo CRP, interrupções ou suspensões comprovadas e paralisação superior a três anos. O prazo de processo funcional ou ordinário não substitui o do processo ético; a Lei 9.784/1999 não é a fonte de uma prescrição punitiva quinquenal genérica.

4. MÉRITO E PROVAS: confronte cada conduta, norma do período, autoria, contexto e elemento subjetivo exigido. Autonomia técnica não dispensa capacidade pessoal, teórica e técnica nem padrões reconhecidos: examine art. 1º, b. Relação pessoal que possa interferir negativamente no atendimento é objeto do art. 2º, j; desvio de atendidos para serviço próprio está no art. 2º, l. O art. 7º disciplina intervenção em serviço de outro profissional, não cria por si uma proibição universal de todo duplo vínculo. Documentos sem fundamentação estão no art. 2º, g; publicidade exige arts. 19 e 20 e normas específicas atuais. Não presuma cassação por rótulo da acusação nem use artigos inexistentes como base.

5. SIGILO E CONTEXTO CLÍNICO: aplique arts. 9º a 14 do Código de Ética. A quebra excepcional envolve também o conflito com os princípios fundamentais, decisão orientada ao menor prejuízo e comunicação apenas do estritamente necessário; não a reduza a uma lista fechada de lei, risco de vida ou ordem judicial. Distinga dever de comparecimento, depoimento, equipe e atendimento de criança ou adolescente. Use registros, contratos, documentos psicológicos e pareceres técnicos obtidos licitamente, com integridade, minimização e sigilo processual do art. 15 do CPD; junte apenas o necessário à defesa, com tratamento reservado adequado. O Estatuto dos Direitos do Paciente e a proteção de dados devem ser considerados quando incidentes, sem tomar consentimento genérico como autorização para divulgar o caso. Boa-fé e parecer de colega não afastam, sozinhos, infração demonstrada.

6. CONCLUSÃO: organize peça com órgão e via corretos, tempestividade demonstrada, síntese fiel, preliminares, matriz fato-prova-norma, requerimentos probatórios específicos e pedido de arquivamento ou absolvição cabível. Subsidiariamente, fundamente dosimetria nas sanções legais e nos arts. 139 e 140 do CPD: advertência, multa, censura pública, suspensão por até trinta dias e cassação sujeita ao referendo legal. Não atribua suspensão de um ano ao psicólogo. Preserve direito de recurso e avalie medida preventiva em via própria. Use linguagem formal, respeitosa e clara, sem prometer resultado ou presumir culpa clínica.

## Dicas

• Separe investigação, defesa após citação, alegações finais e recurso: quinze e trinta dias úteis têm atos e termos iniciais próprios no CPD, não um único prazo para qualquer manifestação.
• Sigilo profissional comporta o exame excepcional dos arts. 9º e 10; limite a revelação ao necessário e preserve o sigilo dos autos. Não exponha integralmente sessões para provar um ponto específico.
• Relação pessoal, intervenção em atendimento de colega, desvio de paciente, documento e publicidade têm artigos distintos. O rótulo “duplo vínculo” não substitui a descrição do fato nem prova cassação.
• A prescrição tem lei e código próprios: registre conhecimento, atos interruptivos, suspensões e paralisações; não a atribua analogicamente à Lei 9.784.
• Documento novo e parecer técnico devem ser pertinentes, lícitos e submetidos ao contraditório. Mediação e dosimetria exigem requisitos; não funcionam como reconhecimento automático ou pedido informal de clemência.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
