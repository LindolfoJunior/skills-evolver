---
name: "civel-incidente-de-falsidade-documental"
description: "Arguição de falsidade documental ou impugnação específica de autenticidade, com distinção dos ônus probatórios e do alcance da decisão. Não há suspensão automática pelo art. 433 do CPC. Use quando: Quando documento relevante apresenta indícios concretos de falsidade, preenchimento abusivo ou falta de autenticidade. Distinguir a falsidade do suporte/documento da mera discordância quanto à veracidade dos fatos narrados: esta pode exigir impugnação do conteúdo e prova do fato, sem incidente de falsidade adequado."
---

# 100021 — Incidente de Falsidade Documental (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Arguição de falsidade documental ou impugnação específica de autenticidade, com distinção dos ônus probatórios e do alcance da decisão. Não há suspensão automática pelo art. 433 do CPC.

## Quando usar

Quando documento relevante apresenta indícios concretos de falsidade, preenchimento abusivo ou falta de autenticidade. Distinguir a falsidade do suporte/documento da mera discordância quanto à veracidade dos fatos narrados: esta pode exigir impugnação do conteúdo e prova do fato, sem incidente de falsidade adequado.

## Prompt

Redija minuta revisável de arguição documental para o juízo competente nos autos existentes, sem inventar fatos, assinaturas, perícias ou precedentes.
1. Colete número, órgão judicial, fase, documento/ID, autoria atribuída, original disponível e data da intimação da juntada; conte prazo do art. 430 caput, em regra 15 dias úteis, considerando contestação/réplica, calendário e regime processual aplicável. Não use o parágrafo único como fundamento do prazo e não conte automaticamente da mera juntada.
2. Classifique precisamente: formação/alteração documental (427), preenchimento abusivo (428 II e 429 I), impugnação de autenticidade/assinatura (428 I e 429 II), ou simples contestação do conteúdo. Art. 429 I atribui prova da falsidade/preenchimento abusivo a quem argui; II atribui prova da autenticidade a quem produziu. Esses incisos não definem falsidade material versus ideológica. Documento com declaração de ciência prova a ciência, não necessariamente o fato narrado (408 parágrafo único). Não prometa cabimento indistinto do incidente para toda alegação de falsidade ideológica; examine objeto e via probatória apropriada. No recorte de assinatura em contrato bancário juntado pela instituição, verificar Tema 1061/STJ. Ônus de provar não equivale automaticamente a obrigação de adiantar toda despesa pericial; examinar art. 95 e gratuidade.
3. Exponha motivos e provas específicas (431), evitando impugnação genérica. Solicite manifestação da outra parte pelo prazo legal do art. 432. Estruture exame compatível com o documento: grafotécnico, documentoscópico ou técnico digital, com quesitos e padrões idôneos. Considere retirada consentida do documento (432 parágrafo único), quando não se procede ao exame, e admissibilidade/necessidade da prova no caso. Não use perícia de assinatura para presumir verdade de toda narrativa.
4. Defina se se pretende apenas resolução incidental ou declaração como questão principal (430 parágrafo único, 19 II e 433). Somente no segundo caso formule pedido correspondente de declaração no dispositivo com coisa julgada; não confunda falsidade documental com anulação automática do negócio subjacente.
5. Os arts. 430–433 não impõem suspensão automática do processo; art. 433 disciplina coisa julgada. Se houver risco, fundamente providência específica e proporcional sob dispositivo efetivamente pertinente, não suspensão obrigatória por mera arguição.
6. Peça má-fé apenas se fatos satisfizerem 79–81, com contraditório, sem presumir dolo de quem juntou documento. Não recomendar notícia-crime como pressão negocial nem afirmar crime apenas por suspeita civil. Dados sensíveis e padrões de assinatura devem ser minimizados e protegidos.
Estrutura: endereçamento adaptado ao órgão; identificação; tempestividade; distinção da controvérsia documental; fatos e prova; ônus; modalidade de decisão; pedidos condicionados. Entregue minuta com lacunas explícitas, não ateste pronta para protocolo sem revisão.

## Dicas

• Preserve o original, metadados e cadeia de obtenção lícita; não altere o arquivo a periciar.
• Confira a intimação da juntada e o regime do prazo, não apenas a data do upload.
• Separar autoria, integridade e veracidade do relato evita ônus probatório invertido por erro.
• O pedido de declaração principal precisa ser deliberado; não é consequência necessária de toda impugnação incidental.
• Retirada do documento, adequação da prova e eventual providência urgente devem ser apreciadas concretamente, sem suspensão automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100021 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
