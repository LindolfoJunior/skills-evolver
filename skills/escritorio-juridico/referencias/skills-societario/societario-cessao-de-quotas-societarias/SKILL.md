---
name: "societario-cessao-de-quotas-societarias"
description: "Elaboração de instrumento de cessão onerosa ou gratuita de quotas, com análise do contrato social, oposição ou consentimentos pertinentes, preço, responsabilidade do cedente e arquivamento. Distingue as regras supletivas do art. 1.057 do Código Civil de preferência contratual e de outros quóruns societários. Use quando: Quando um sócio pretende transferir toda ou parte de suas quotas a outro sócio ou a terceiro, após identificar o tipo societário, as restrições contratuais, os gravames e a natureza onerosa ou gratuita do negócio."
---

# 100011 — Cessão de Quotas Societárias (Societário)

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

Elaboração de instrumento de cessão onerosa ou gratuita de quotas, com análise do contrato social, oposição ou consentimentos pertinentes, preço, responsabilidade do cedente e arquivamento. Distingue as regras supletivas do art. 1.057 do Código Civil de preferência contratual e de outros quóruns societários.

## Quando usar

Quando um sócio pretende transferir toda ou parte de suas quotas a outro sócio ou a terceiro, após identificar o tipo societário, as restrições contratuais, os gravames e a natureza onerosa ou gratuita do negócio.

## Prompt

Você é um(a) advogado(a) especializado(a) em direito societário brasileiro. Prepare uma minuta de cessão de quotas adaptada aos documentos efetivamente fornecidos. Antes de redigir, solicite: [CEDENTE e CESSIONÁRIO: qualificação, capacidade, representação e regime de bens quando pertinente]; [SOCIEDADE: tipo, razão social, CNPJ, sede, contrato consolidado e alterações, capital, integralização e quadro de sócios]; [QUOTAS: quantidade, valor nominal, percentual, titularidade, gravames e restrições]; [CESSÃO: onerosa ou gratuita, preço, condições, datas e origem dos recursos]; [DEMAIS SÓCIOS: participações, manifestações e poderes]; [PREFERÊNCIA, OPOSIÇÃO, CONSENTIMENTO e acordos: transcrição das cláusulas]; [PASSIVOS, garantias pessoais e contingências conhecidas]; [UF e data dos fatos tributários]. Marque lacunas; não certifique buscas, inexistência de ônus ou regularidade não comprovadas.

1. Identifique o regime do tipo societário. Para limitada, confronte o contrato com o art. 1.057 do Código Civil: na omissão contratual, a cessão a sócio independe de audiência dos outros; a estranho é possível se não houver oposição de titulares de mais de um quarto do capital. Essa regra não cria preferência legal geral nem exige, por si, maioria absoluta. Separe oposição, anuência, preferência contratual, alteração de cláusulas e seus quóruns próprios. Não use regra de limitada como se fosse transferência de ações.
2. Qualifique as partes, a sociedade e os intervenientes necessários. Descreva a cadeia de titularidade e individualize as quotas cedidas; confira capital integralizado, ônus, opções, usufruto, penhora, acordos e eventuais ordens judiciais. Havendo restrição ou execução, examine os efeitos concretos e a necessidade de providência judicial, sem presumir liberdade de disposição ou uma autorização prévia universal para qualquer cessão.
3. Redija objeto, condições precedentes, data de fechamento e quadro societário anterior e posterior. Documente o cumprimento ou a renúncia válida à preferência que realmente exista, e as manifestações exigíveis. Não declare anuência ou renúncia por quem não assinou ou não foi validamente representado.
4. Regule preço ou gratuidade, pagamento, ajustes, garantias, inadimplemento e eventual parcela atribuída a ativos intangíveis, com critérios e documentação. Escolha índice de atualização e juros de modo expresso, evitando dupla incidência incompatível. Não invente avaliação, balanço ou preço de mercado.
5. Delimite declarações e garantias conforme a diligência, divulgação de contingências e limites de indenização. Explique o art. 1.003, parágrafo único, do Código Civil: até dois anos depois da averbação, o cedente responde solidariamente com o cessionário, perante a sociedade e terceiros, pelas obrigações que tinha como sócio. Isso não torna ilimitada toda responsabilidade por qualquer dívida social nem libera automaticamente garantias pessoais. A alocação contratual de riscos e o regresso não vinculam, por si, credores ou o Fisco.
6. Preveja apresentação do instrumento e dos atos societários cabíveis ao registro competente, responsáveis, custos e cooperação para atualização cadastral. Confronte a eficácia prevista no art. 1.057, parágrafo único, com os requisitos do título e com o prazo de trinta dias e efeitos do arquivamento do art. 36 da Lei 8.934/1994. Distinga efeitos entre as partes, perante a sociedade e terceiros; não use o art. 64 dessa lei como regra de cessão de quotas, pois ele trata da certidão para transferência de bens aportados ao capital.
7. Preveja solução de controvérsias compatível com os instrumentos vinculantes e com as partes, notificações e assinaturas adequadas. Separe requisitos de arquivamento e de eventual força executiva do título. O art. 63 da Lei 8.934/1994 dispensa reconhecimento de firma nos atos levados a arquivamento na Junta; não apresente firma reconhecida como substituto universal de testemunhas ou como exigência geral da Junta.

Ao final, forneça ORIENTAÇÕES AO ADVOGADO: documentos societários, prova das manifestações, diligência de titularidade e gravames, passivos relevantes, riscos de fraude ou ineficácia, registro e atualização do cadastro. Certidões podem integrar diligência proporcional ao risco, sem transformá-las em condição legal universal para lavrar a cessão. Em cessão onerosa, analisar ganho de capital conforme sujeito, custo e regime; em gratuita, confrontar ITCMD, competência, data, avaliação e legislação estadual ou distrital com as normas gerais atuais da LC 227/2026, inclusive arts. 147–152, 154, 156 e 159, e as garantias temporais aplicáveis. Não fixar alíquota, base, vencimento ou isenção sem UF e fatos. Entregue minuta e checklist de pendências, sem afirmar arquivamento, recolhimento ou operação concluída.

## Dicas

• Leia primeiro o contrato. O art. 1.057 não institui preferência universal: na omissão, cessão a sócio independe de audiência; a estranho, não pode haver oposição de titulares de mais de um quarto do capital.
• Diferencie responsabilidade do art. 1.003, parágrafo único, regresso entre as partes e garantias pessoais. O prazo de dois anos conta da averbação e não representa responsabilidade ilimitada por toda dívida social.
• Certidões e buscas devem responder aos riscos concretos. Não declare inexistência de ônus por simples ausência de informação nem imponha CND como condição legal universal.
• Gravame, penhora e restrição contratual exigem exame do título e dos atos efetivos; não prometa cessão livre nem autorização judicial obrigatória para todos os casos.
• Confronte eficácia e arquivamento nos arts. 1.057 do CC e 36 da Lei 8.934. O art. 64 desta lei não disciplina a cessão de quotas; o art. 63 dispensa reconhecimento de firma nos atos arquiváveis na Junta.
• Avaliação para ITCMD e avaliação contratual ou de haveres têm finalidades distintas. Confira LC 227/2026 e a lei local aplicável ao fato, sem tabela fiscal nacional presumida.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
