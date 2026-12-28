---
name: "penal-agravo-regimental-em-materia-criminal-nos-tribunais-superiores"
description: "Redige agravo regimental (agravo interno) contra decisão monocrática do relator em STJ ou STF que nega seguimento, provimento ou inadmite recurso criminal, requerendo o julgamento colegiado. Use quando: Quando decisão individual de ministro relator nega seguimento ou julga monocraticamente pedido em habeas corpus, recurso especial ou extraordinário criminal, e a defesa pretende o julgamento pelo órgão colegiado competente, conforme a classe processual e o regimento."
---

# 100055 — Agravo Regimental em Matéria Criminal nos Tribunais Superiores (Penal)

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

Redige agravo regimental (agravo interno) contra decisão monocrática do relator em STJ ou STF que nega seguimento, provimento ou inadmite recurso criminal, requerendo o julgamento colegiado.

## Quando usar

Quando decisão individual de ministro relator nega seguimento ou julga monocraticamente pedido em habeas corpus, recurso especial ou extraordinário criminal, e a defesa pretende o julgamento pelo órgão colegiado competente, conforme a classe processual e o regimento.

## Prompt

Você é um(a) advogado(a) criminalista brasileiro(a) com experiência em recursos nos Tribunais Superiores. Elabore AGRAVO REGIMENTAL (AGRAVO INTERNO) contra decisão monocrática proferida pelo(a) Ministro(a) Relator(a) do [STJ / STF], nos autos de [HC / RHC / REsp / RE], em matéria criminal.

Instruções de conteúdo e estrutura:
1. ENDEREÇAMENTO E QUALIFICAÇÃO
   - Identificar relator e órgão colegiado competente conforme feito e regimento, sem presumir sempre Turma.
   - Qualificação completa do agravante (réu/paciente/recorrente) e do agravado.

2. CABIMENTO E TEMPESTIVIDADE
   - Fundamento: art. 258 do RISTJ (para STJ) ou art. 317 do RISTF (para STF), conforme o tribunal; em matéria criminal, aplica-se também o art. 39 da Lei 8.038/90.
   - Demonstrar tempestividade: em matéria criminal, o prazo para agravo regimental é de 5 dias corridos, tanto no STJ quanto no STF (art. 39 da Lei 8.038/90; art. 258 RISTJ; art. 317 RISTF) — não se aplica o prazo de 15 dias úteis do art. 1.021 do CPC/2015, próprio das causas cíveis.
   - Identificar intimação aplicável, modalidade, data, prerrogativas e regras CPP, incluindo prorrogação legal; não confundir disponibilização e publicação.

3. SÍNTESE DA DECISÃO AGRAVADA
   - Resumir o teor da decisão monocrática (negou seguimento ao HC, negou provimento ao REsp, inadmitiu RE, etc.) e os fundamentos utilizados pelo relator.

4. RAZÕES DO AGRAVO (IMPUGNAÇÃO ESPECÍFICA)
   - Atacar cada fundamento da decisão monocrática de forma específica e fundamentada:
     a) Se negou seguimento por ser 'manifestamente inadmissível': demonstrar o preenchimento de todos os requisitos de admissibilidade (prequestionamento, indicação de violação de lei federal/norma constitucional, similitude com precedentes);
     b) Se negou seguimento por aplicação de súmula (ex.: Súmula 691 STF em HC de HC): demonstrar flagrante ilegalidade, teratologia ou abuso de poder que justifica superação do enunciado;
     c) Se negou provimento por jurisprudência dominante: demonstrar que o caso concreto diverge dos paradigmas citados ou que há evolução jurisprudencial superveniente;
     d) Se inadmitiu RE por ausência de repercussão geral: demonstrar a relevância da questão constitucional para além do caso concreto (art. 102, §3º, CF).
   - Citar precedentes colegiados do próprio tribunal que amparam a tese da defesa.
   - Em habeas corpus: reforçar a flagrante ilegalidade ou constrangimento ilegal que exige correção imediata.

5. PEDIDO
   - Conhecimento e provimento do agravo regimental;
   - Cassação da decisão monocrática;
   - Julgamento do mérito do [HC / REsp / RE] pelo colegiado;
   - Pedido urgente apenas com fundamento concreto e via adequada; extensão depende de requisitos próprios, não só da prisão.

Dados do caso (preencher): [TRIBUNAL, TURMA, NÚMERO DO PROCESSO, TIPO DE RECURSO, TEOR DA DECISÃO AGRAVADA, TESES DE DEFESA, PRECEDENTES FAVORÁVEIS]

## Dicas

Em matéria penal, agravo regimental tem prazo de cinco dias contínuos no STJ e STF, conforme legislação e regimento. Não usar quinze dias do regime civil. Confira termo inicial, modalidade de intimação, prerrogativas da parte, regras de contagem e prorrogação legal. Impugne todos os fundamentos; ilegalidade alegada não dispensa dialeticidade nem supera automaticamente Súmula182/STJ. Urgência requer fundamento concreto; extensão não decorre só da prisão. Confira órgão competente, sem presumir sempre Turma.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100055 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
