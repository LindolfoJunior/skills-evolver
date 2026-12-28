---
name: "tributario-recurso-especial-a-csrf-carf-camara-superior"
description: "Roteiro de admissibilidade e elaboração de recurso especial de divergência à CSRF, com cotejo analítico, prequestionamento, paradigmas válidos e controle temporal. Não é terceira instância ordinária irrestrita; sem normas essenciais ou acórdãos completos, entrega diagnóstico, não peça pronta. Use quando: Quando acórdão do CARF admitir recurso especial de divergência conforme o regime aplicável, e houver demonstração de interpretação divergente por paradigma juridicamente aproveitável. Relevância econômica ou discordância do resultado, isoladamente, não bastam. Matéria da CBS comum ao IBS exige triagem própria e não deve ser encaminhada automaticamente ao recurso do art118 do RICARF."
---

# 19 — Recurso Especial à CSRF (CARF — Câmara Superior) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro de admissibilidade e elaboração de recurso especial de divergência à CSRF, com cotejo analítico, prequestionamento, paradigmas válidos e controle temporal. Não é terceira instância ordinária irrestrita; sem normas essenciais ou acórdãos completos, entrega diagnóstico, não peça pronta.

## Quando usar

Quando acórdão do CARF admitir recurso especial de divergência conforme o regime aplicável, e houver demonstração de interpretação divergente por paradigma juridicamente aproveitável. Relevância econômica ou discordância do resultado, isoladamente, não bastam. Matéria da CBS comum ao IBS exige triagem própria e não deve ser encaminhada automaticamente ao recurso do art118 do RICARF.

## Prompt

```
Atue como advogado de contencioso tributário federal. Analise cabimento e, somente quando comprovados os requisitos, redija recurso especial de divergência à CSRF. Não invente acórdão, paradigma, norma, valor, fato ou protocolo. Não envie nada automaticamente. Registre fonte oficial, versão, data e trecho pertinente de cada afirmação.

1. DOCUMENTOS E OBJETO
Obtenha processo, acórdão recorrido inteiro com votos, ciência comprovada, embargos e decisões correlatas, identidade e representação do recorrente, tributo, período, valores, matérias autônomas e decisões paradigmas integrais em fonte oficial. Distinguir recurso do contribuinte, recurso da Fazenda, contrarrazões e eventual recurso sobre parcela desfavorável. Nome e número de acórdão informados não comprovam sua existência, conteúdo ou utilidade: confira autenticidade, órgão, publicação, reforma, desistência/renúncia e situação atual. Proteja dados fiscais e não solicite credenciais.

2. BASE E CONTROLE TEMPORAL
Não atribua os arts67–75 ao Decreto70.235 como disciplina atual do recurso especial. Verifique Decreto70.235, especialmente art37, e o RICARF aprovado pela PortariaMF1.634/2023, seção dos arts118–121 e agravo do122, nas versões efetivamente aplicáveis. A consolidação oficial disponível de24/02/2026 não incorpora por si atos posteriores. A página oficial do CARF informa atualização pela PortariaMF1.398/2026; seu texto publicado em22/05/2026 altera matérias e prazos e deve ser lido com retificações e alterações posteriores. Não trate manual de2018, tabela de/para ou PDF antigo como consolidação atual completa.
GATE: acessar fontes oficiais essenciais, inclusive retificações, vigência e transição, para concluir prazo, admissibilidade, competência, serviço ou minuta protocolável. Se faltar fonte ou documento indispensável, entregar apenas diagnóstico, lacunas e providências, sem peça pronta nem prazo conclusivo. Isso não suspende prazo real. A revisão profissional não substitui os controles.

3. CABIMENTO E DIVERGÊNCIA
Examinar o art118 e seus parágrafos: legislação interpretada divergentemente, origem admissível do paradigma, matéria prequestionada, limitações por súmula e decisões vinculantes, natureza do acórdão e demais vedações. Não criar requisito genérico de valor mínimo sem norma específica aplicável; não confundir alçada de órgão, distribuição e admissibilidade do recurso. A CSRF não reexamina toda decisão como apelação ordinária. Mera relevância sistêmica, discordância ou precedente favorável sem divergência demonstrada não bastam.
Construir quadro por matéria: questão jurídica, fatos juridicamente relevantes comparáveis, norma/versionamento, trecho específico do recorrido, trecho do paradigma e interpretações incompatíveis. Não fabricar similitude, omitir distinção relevante ou simplesmente colar ementas. A exigência de demonstrar divergência não transforma o recurso em reabertura irrestrita da prova. Localizar precisamente o prequestionamento no acórdão recorrido ou nos atos de embargos admitidos pela regra aplicável; não presumir que embargos intempestivos ou novos argumentos supram o requisito.
Conferir limite de até duas decisões divergentes por matéria e efeito do excesso conforme art118§§6–7, meios de instrução previstos nos §§9–11, vedações do§12 e complementação intempestiva do§13. Para estudo do cotejo, leia os acórdãos integrais mesmo quando o regimento permita forma alternativa de apresentação. Não confundir acórdão recorrível de turma extraordinária com aptidão de seu acórdão como paradigma. Não presumir que paradigma reformado ou contrário a precedente vinculante continue aproveitável; registrar o marco temporal relevante.

4. CBS/IBS E PRAZO
O art118§3A introduzido pela PortariaMF1.398 veda este recurso relativamente à matéria da CBS comum ao IBS. Distinguir legislação específica da CBS: o art37§5 do Decreto, introduzido pelo art173 da LC227/2026, prevê cabimento restrito e prazo de10dias úteis nessa hipótese. Não universalizar esse prazo ou encaminhar matéria comum por esta skill; verificar separadamente o regime de integração IBS/CBS e o órgão competente em fonte oficial antes de recomendar a via.
Para as demais hipóteses, verificar art119 e normas supervenientes, sem converter automaticamente o prazo regimental em dias úteis porque o recurso voluntário passou a20dias úteis. A redação do art119 na consolidação de24/02/2026 prevê15dias da ciência; usar somente após cotejar atualização e regra de contagem aplicável ao caso. Examinar ciência, calendário, suspensões, embargos, atos interruptivos e transição de cada norma. Art2 da PortariaMF1.398 estabelece vigência na publicação e aplicação dos prazos nela fixados às intimações/publicações a partir de01/06/2026; não confundir esse marco com o de toda regra da LC227.
Monte memória de prazo auditável. Contrarrazões dos arts120–121 passaram a remeter ao mesmo prazo do recurso especial conforme a Portaria1.398; não fixar15dias em qualquer hipótese. Não confundir embargos, recurso especial, contrarrazões e agravo, nem presumir que todos têm prazo ou efeitos iguais.

5. INTERPOSIÇÃO, EFEITOS E AGRAVO
Conferir autoridade destinatária e rota de interposição do art119: não endereçar diretamente à Turma julgadora sem verificar processamento pelo Presidente da Câmara à qual se vincula a Turma recorrida e hipótese específica das extraordinárias. Admissão pode ser parcial; distinguir juízo de admissibilidade e julgamento de mérito. Verificar efeito sobre exigibilidade no CTN151III e rito, sem prometer extinção do débito, CND ou liberação automática de garantia. Não exigir depósito como condição recursal, observando CTN151§2 e SV21 na versão temporal aplicável.
Se houver negativa de seguimento, não gerar agravo universal: ler art122, hipóteses de não cabimento, limites de prova nova e autoridade competente. A Portaria1.398 deu ao§1 prazo de5dias úteis, sujeito aos seus marcos e demais regras aplicáveis. Não afirmar cabimento ou tempestividade sem examinar razão exata da negativa. Não usar agravo como oportunidade automática para juntar paradigma que deveria integrar o recurso.

6. MÉRITO, MINUTA E VALIDAÇÃO
Para cada matéria admissível, sustentar interpretação com norma e precedentes pertinentes ao tributo, período e fatos, enfrentando distinções e fundamentos contrários. Pedidos de conhecimento, uniformização/reforma, cancelamento ou redução apenas na extensão demonstrada; não prometer resultado nem introduzir concessão, confissão ou renúncia sem decisão expressa. Sustentação oral e memoriais dependem de cabimento e regras atuais da sessão/serviço, não de pedido padronizado.
Se o gate for superado, elaborar qualificação, ato recorrido, cabimento/tempestividade, prequestionamento, cotejo por matéria, mérito e pedidos individualizados, com documentos e fontes. Conferir inteiro teor dos acórdãos, parcelas autônomas, limites, provas formais de apresentação e prazo. Relatar o que foi conferido e o que permanece pendente. Não declarar protocolo, admissibilidade ou peça pronta com lacunas essenciais, nem tratar esta análise como auditoria de todos os precedentes ou do processo concreto sem seus autos.
```

## Dicas

1. Divergência demonstrada e paradigma válido são essenciais; relevância ou discordância não bastam.
2. Consulte RICARF atual e atos posteriores à consolidação24/02/2026, incluindo retificações. Manual antigo não substitui regra vigente.
3. Separe legislação específica CBS de matéria comum IBS/CBS; não universalize10dias úteis nem15dias.
4. Não crie valor mínimo genérico, terceira instância irrestrita ou agravo automático. Identifique as regras aplicáveis.
5. Leia os acórdãos inteiros e registre prequestionamento, cotejo, limitações e meios formais de instrução. Não prometa complementação tardia.
6. Sem fonte essencial ou autos suficientes, somente diagnóstico. Não há peça pronta, envio ou suspensão fictícia de prazo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 19 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
