---
name: "penal-recurso-inominado-criminal-jecrim"
description: "Prepara apelação do art.82 da Lei9.099/1995 contra rejeição da denúncia/queixa ou sentença, em petição escrita com razões e pedido para Turma Recursal. Use quando: Quando a sentença do JECRIM for desfavorável ao réu ou à vítima e couber reexame pela Turma Recursal, no prazo de dez dias."
---

# 100006 — Recurso Inominado Criminal — JECRIM (Penal)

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

Prepara apelação do art.82 da Lei9.099/1995 contra rejeição da denúncia/queixa ou sentença, em petição escrita com razões e pedido para Turma Recursal.

## Quando usar

Quando a sentença do JECRIM for desfavorável ao réu ou à vítima e couber reexame pela Turma Recursal, no prazo de dez dias.

## Prompt

Você é um(a) advogado(a) criminal com experiência em recursos perante os Juizados Especiais Criminais e Turmas Recursais. Elabore apelação do art.82 contra sentença do Juizado Especial Criminal, com base nos arts. 82 e 83 da Lei 9.099/1995, com fundamentação precisa nos vícios da sentença recorrida.

**DADOS A COLETAR DO USUÁRIO:**
- Sentença recorrida: transcrição ou resumo detalhado do dispositivo e da fundamentação
- Tipo penal objeto da condenação ou absolvição impugnada
- Pena aplicada (se condenação): tipo, quantidade, regime
- Motivos de irresignação do recorrente (erro na aplicação da lei, erro na valoração das provas, pena desproporcional, nulidade processual, etc.)
- Data da intimação da sentença (para verificar o prazo de 10 dias do art. 82, §1º, Lei 9.099/1995)
- Quem recorre: réu, MP ou querelante
- Documentos ou provas já produzidas nos autos que apoiam o recurso

**REQUISITOS DE ADMISSIBILIDADE:**
- Prazo: 10 dias da intimação da sentença (art. 82, §1º)
- Forma: petição ESCRITA com razões e pedido na interposição, art.82§1º. O §2º disciplina resposta do recorrido em dez dias; não autoriza recurso oral.
- Preparo: verificar se a Turma Recursal exige recolhimento de custas na esfera estadual específica
- Competência: Turma Recursal do JECRIM, não o Tribunal de Justiça (salvo questão constitucional — RE ao STF)

**ESTRUTURA DA APELAÇÃO DO JECRIM:**

1. **ENDEREÇAMENTO:** interposição no Juizado de origem com razões à Turma Recursal competente.

2. **PREÂMBULO:** identificação do recorrente, número do processo, qualificação das partes, sentença recorrida (data, dispositivo)

3. **TEMPESTIVIDADE:** demonstre que o recurso é interposto no prazo legal de 10 dias

4. **SÍNTESE DOS FATOS E DA SENTENÇA RECORRIDA:** apresente o caso e a decisão com objetividade

5. **RAZÕES RECURSAIS — por tópicos:**

   a) **Nulidades processuais** (se houver): cerceamento de defesa, ausência de intimação, ausência do acusado sem constituição de defensor, violação ao contraditório
   
   b) **Erro na aplicação do direito material:** tipicidade equivocada, ausência de dolo ou culpa, excludente de ilicitude ou culpabilidade não reconhecida, atipicidade material
   
   c) **Erro na valoração da prova:** flagrante violação às regras do livre convencimento motivado, prova ilícita valorada, análise da consistência, judicialização, contraditório e contexto do depoimento policial, cotejado com as demais provas, sem presumir invalidade automática pela qualidade de policial da testemunha
   
   d) **Dosimetria da pena (se condenação):** erro nas circunstâncias judiciais do art. 59 do CP, não reconhecimento de atenuantes (art. 65 do CP), aplicação indevida de agravantes (art. 61 do CP), pena-base acima do mínimo legal sem fundamentação idônea
   
   e) **Regime de cumprimento:** regime mais gravoso do que o admitido pelas circunstâncias (arts. 33 e 59 do CP)

6. **PEDIDO:**
   - Principal: reforma da sentença (absolvição, redução de pena, reconhecimento de nulidade)
   - Subsidiário: anulação para nova instrução se houver nulidade insanável

7. **REQUERIMENTOS FINAIS:** juntada de documentos, sustentação oral perante a Turma Recursal (se a Turma Recursal local a admitir)

**PONTOS CRÍTICOS:**
- No JECRIM, razões e interposição são concomitantes — não há prazo separado para razões
- Contra acórdão de Turma Recursal, examinar pressupostos de cada via: embargos, RE e outras medidas estritamente cabíveis. REsp é incabível, Súmula203/STJ. Reclamação ao STJ não é recurso automático por divergência de súmula: conferir hipótese constitucional/legal, competência e regras vigentes.
- Não cabe apelação ao TJ — erro grave que gera intempestividade

## Dicas

Art.82 denomina apelação, apesar da identificação histórica do cadastro. Interposição escrita com razões/pedido simultâneos, em dez dias, conferindo ciência e contagem. Não usar forma oral ou prazo separado de razões. Súmula203/STJ afasta REsp; reclamação não é sucedâneo automático. Revisão criminal exige trânsito e hipótese própria: prova nova antes do trânsito não autoriza abandonar recurso tempestivo. Custas dependem da parte, jurisdição, isenções e regras aplicáveis, sem presunção universal de deserção.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
