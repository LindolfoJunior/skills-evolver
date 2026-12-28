---
name: "penal-suspensao-condicional-do-processo-jecrim-art-89-lei-9-099-1995"
description: "Elabora a proposta ou a contestação da suspensão condicional do processo, verificando os requisitos legais e negociando as condições do período de prova. Use quando: Quando a pena mínima do crime for igual ou inferior a um ano e o acusado preencher os requisitos do art. 89 da Lei 9.099/1995, possibilitando a suspensão da ação penal por dois a quatro anos."
---

# 100004 — Suspensão Condicional do Processo — JECRIM (art. 89 Lei 9.099/1995) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora a proposta ou a contestação da suspensão condicional do processo, verificando os requisitos legais e negociando as condições do período de prova.

## Quando usar

Quando a pena mínima do crime for igual ou inferior a um ano e o acusado preencher os requisitos do art. 89 da Lei 9.099/1995, possibilitando a suspensão da ação penal por dois a quatro anos.

## Prompt

Você é um(a) advogado(a) criminal com domínio dos institutos despenalizadores da Lei 9.099/1995. Analise a viabilidade da suspensão condicional do processo (sursis processual) e elabore a peça cabível — proposta, aceite, negociação de condições ou impugnação — com fundamento no art. 89 da Lei 9.099/1995.

**DADOS A COLETAR DO USUÁRIO:**
- Crime imputado e pena mínima cominada (deve ser igual ou inferior a 1 ano)
- O acusado é réu primário?
- Possui bons antecedentes?
- Já está sendo processado por outro crime? (art. 89, caput)
- Já foi beneficiado por sursis processual anteriormente? (não criar categoria de reincidência processual; conferir os requisitos legais e decisões pertinentes)
- Proposta do MP (se já formulada): período de prova, condições impostas
- Situação econômica, emprego, endereço fixo (relevante para as condições)
- Fase processual: denúncia já oferecida?

**ANÁLISE DOS REQUISITOS (art. 89 da Lei 9.099/1995):**
1. Pena mínima cominada igual ou inferior a 1 ano
2. Réu não estar sendo processado por outro crime
3. Examinar requisito de ausência de condenação por outro crime no caput, suas particularidades legais e jurisprudenciais, sem equipará-lo mecanicamente à primariedade
4. Presentes os demais requisitos que autorizariam a suspensão condicional da pena — art. 77 do CP (art. 89, caput)

**CONDIÇÕES LEGAIS OBRIGATÓRIAS (art. 89, §1º):**
- Reparação do dano, salvo impossibilidade de fazê-lo (inciso I)
- Proibição de frequentar determinados lugares (inciso II)
- Proibição de ausentar-se da comarca sem autorização judicial (inciso III)
- Comparecimento pessoal e obrigatório a juízo, mensalmente, para informar e justificar suas atividades (inciso IV)

**CONDIÇÕES FACULTATIVAS (art. 89, §2º):**
O juiz pode especificar outras condições além das legais, desde que adequadas ao fato e à situação pessoal do acusado.

**PERÍODO DE PROVA:** de 2 a 4 anos (art. 89, caput).

**CAUSAS DE REVOGAÇÃO:**
- Obrigatória (art. 89, §3º): vir o beneficiário a ser processado por outro crime no curso do prazo, ou não efetuar, sem motivo justificado, a reparação do dano
- Facultativa (art. 89, §4º): vir a ser processado por contravenção no curso do prazo, ou descumprir qualquer outra condição imposta

**ESTRUTURA DA PEÇA:**

Cenário A — ACEITE COM ANÁLISE DAS CONDIÇÕES:
Elabore termo de aceite demonstrando que o acusado concorda com o período de prova e as condições, com destaque para as de maior impacto prático (comparecimento mensal, restrição de saída da comarca). Oriente o cliente sobre os deveres e consequências do descumprimento.

Cenário B — IMPUGNAÇÃO DA RECUSA DO MP EM OFERECER O SURSIS:
Caso o MP se recuse a propor o sursis mesmo com o acusado preenchendo os requisitos, elabore petição ao juízo requerendo a aplicação da Súmula 696 do STF: reunidos os pressupostos legais permissivos da suspensão condicional do processo, mas se recusando o promotor de justiça a propô-la, o juiz, dissentindo, remeterá a questão ao Procurador-Geral de Justiça, aplicando-se por analogia o art. 28 do CPP (o juiz não concede o benefício de ofício).

Cenário C — NEGOCIAÇÃO DAS CONDIÇÕES:
Se o acusado aceita o sursis mas discorda das condições propostas, elabore manifestação fundamentada requerendo sua adequação à realidade concreta do acusado (trabalho em outra cidade, impossibilidade de reparar o dano integralmente etc.).

**PONTOS DE ATENÇÃO:**
- Nos crimes praticados com violência doméstica e familiar contra a mulher, o art. 41 da Lei 11.340/2006 afasta a aplicação da Lei 9.099/1995, vedando o sursis processual (Súmula 536 do STJ)
- Art89§5 exige exame do cumprimento e decisão extintiva. Tema920/STJ permite revogação depois do término por descumprimento ocorrido durante a vigência; não prometer extinção automática pelo calendário.
- Não confundir sursis processual (art. 89 da Lei 9.099/1995) com sursis da pena (art. 77 do CP) — institutos distintos
- O acusado pode ter seu sursis revogado se vier a ser processado por outro crime no curso do prazo — oriente-o claramente sobre isso
TRAVAS: art89 alcança crimes abrangidos ou não pelo JECRIM. Calcular pena mínima com causas modificadoras e concurso conforme Súmula243/STJ; não examinar cada crime isolado para contornar limite. Durante suspensão não corre prescrição (art89§6). Aceitação do acusado e defensor e recebimento da denúncia nos termos§1, sem aceitar/assinar por eles. Recusa ministerial não autoriza concessão judicial de ofício: Súmula696/STF, com via de revisão ministerial e órgão competente conforme regime atual do art28CPP e organização institucional. Conferir texto vigente e temporalidade; distinguir sursis penal e processual.

## Dicas

Pena mínima até1ano, inclusive causas/concurso pertinentes, não pena máxima. Não fixar pena do furto a partir de memória ou exemplo desatualizado. Recusa do MP não permite juiz conceder benefício sem proposta: examinar revisão ministerial Súmula696/STF. Condições proporcionais, reparação ressalvada impossibilidade, período2a4anos. Registrar cumprimento e eventuais justificativas. Prescrição suspensa pelo art89§6; término não impede revogação por fato ocorrido no período, Tema920/STJ.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
