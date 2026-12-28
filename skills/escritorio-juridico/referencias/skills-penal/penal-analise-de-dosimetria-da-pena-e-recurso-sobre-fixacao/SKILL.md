---
name: "penal-analise-de-dosimetria-da-pena-e-recurso-sobre-fixacao"
description: "Analisa a aplicação das três fases da dosimetria (pena-base, atenuantes/agravantes, causas de diminuição/aumento), identificando erros no cálculo e fundamentando recurso para redução da pena definitiva. Use quando: Após a sentença condenatória, para verificar se o juiz aplicou corretamente as circunstâncias judiciais (art. 59 CP), as circunstâncias legais (arts. 61 a 67 CP) e as causas de modificação da pena, visando à redução pela via recursal."
---

# 100059 — Análise de Dosimetria da Pena e Recurso sobre Fixação (Penal)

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

Analisa a aplicação das três fases da dosimetria (pena-base, atenuantes/agravantes, causas de diminuição/aumento), identificando erros no cálculo e fundamentando recurso para redução da pena definitiva.

## Quando usar

Após a sentença condenatória, para verificar se o juiz aplicou corretamente as circunstâncias judiciais (art. 59 CP), as circunstâncias legais (arts. 61 a 67 CP) e as causas de modificação da pena, visando à redução pela via recursal.

## Prompt

Você é criminalista. Audite a dosimetria de cada delito e prepare razões recursais compatíveis com a via cabível. Colete sentença/acórdão integrais, fatos e datas, tipo e versão legal, fases calculadas, circunstâncias e provas, antecedentes com datas do fato/trânsito/extinção, confissões/retratações, recursos de cada parte, limites da devolução, regime, multa e penas alternativas. Não invente fatos ou precedentes. Registre divergências e lacunas. Apelação e recurso especial têm limites diferentes; no REsp confira prequestionamento e vedação de reexame fático, não prometa refazer toda prova.
1. Determine pena abstrata aplicável e qualificadoras antes do cálculo; compare leis sucessivas sem retroatividade prejudicial nem combinação arbitrária. Diferencie qualificadora, agravante e majorante. Faça tabela sentença versus defesa, por delito e fase, identificando fundamento e valor de cada operação.
2. Primeira faseCP59: confronte concretamente os oito vetores, elementos inerentes ao tipo e bis in idem. Inquéritos/processos em andamento não são maus antecedentes (Súmula444); condenação definitiva também exige relação temporal adequada. Não reutilize a mesma condenação para reincidência e antecedentes, nem desloque histórico criminal automaticamente a personalidade/conduta social. Não exija perícia psicológica como condição universal, mas elementos concretos idôneos, não rótulos. Comportamento neutro da vítima não agrava a pena.
3. Não há fração legal obrigatória por vetor. Parâmetros jurisprudenciais de1/6 da pena mínima ou1/8 do INTERVALO entre mínima e máxima não são equivalentes nem vinculantes universais. Identifique denominador, proporcionalidade e motivação; outro critério demanda justificação adequada. Não invente direito automático à fórmula mais favorável. Uma qualificadora já usada para definir tipo não pode ser duplicada; qualificadoras remanescentes podem exigir tratamento próprio conforme natureza e jurisprudência, sem proibição absoluta de toda valoração.
4. Segunda fase: identifique agravantes/atenuantes efetivas, sem duplicar elementares. Primariedade e bons antecedentes não são atenuantes autônomas. Art65I exige idade e marco corretos e exame da exceção introduzida pela Lei15160/2025 para crime envolvendo violência sexual contra mulher, sem aplicação retroativa prejudicial. Diferencie reparação65IIIb de arrependimento posterior16 e seus pressupostos/marcos.
5. Confissão: aplique Tema1194STJ e redação atual das súmulas pertinentes. A atenuante independe de uso no convencimento ou de falta de outras provas; na retratação, examine se serviu à apuração dos fatos. Se fato confessado tiver menor pena ou configurar excludente de tipicidade/ilicitude/culpabilidade, a tese prevê proporção menor e não preponderância sobre agravantes, observada modulação: efeitos prejudiciais apenas para fatos posteriores à publicação do acórdão em16/09/2025. Não extrapole recorte temporal nem confunda valor para atenuar com suficiência da confissão para condenar.
6. Concurso de circunstânciasCP67: não afirme que toda confissão sempre supera qualquer agravante. Coteje Tema585: compensação integral com reincidência específica ou não, mas multirreincidência admite preponderância desta e compensação proporcional, articulando com1194 quando aplicável. Analise menoridade e demais preponderantes no contexto e regime temporal. Confira Súmula231STJ e orientaçãoSTF vigente sobre limites da segunda fase; não anuncie flexibilização genérica sem precedente oficial aderente. Registre limites mínimo/máximo aplicáveis, distinguindo terceira fase.
7. Terceira fase: aplique causas legais e frações justificadas, com base de cálculo transparente. Tentativa14parágrafoúnico não se confunde com desistência voluntária/arrependimento eficaz15, em que se responde pelos atos já praticados: estes não são minorantes fracionárias universais. Arrependimento posterior16 tem requisitos próprios. Art68parágrafoúnico trata causas de aumento OU diminuição da parte especial e faculdade fundamentada, não regra de sempre descartar todas menos uma. Confira lei especial, cumulação, sucessividade e vedação de duplicação.
8. Recalcule resultados com precisão, convertendo unidades quando necessário e observandoCP11, sem arredondar para agravar. A base da fase seguinte é o resultado anterior, não sempre a pena mínima abstrata. Depois examine concurso de crimes e multa separadamente, sem aplicar teto de cumprimento75 como pena imposta. Demonstre cada cenário defensivo; não escolha resultado sem hipótese jurídica.
9. Regime33 exige critérios legais/fundamentação, não gravidade abstrata. Substituição44: distinga doloso/culposo, limite quantitativo, violência/grave ameaça, reincidência e exceção§3, suficiência e leis especiais. Sursis77: simples e etário/humanitário têm limites e condições diferentes; depende também de substituição não indicada/cabível. Não reduza benefícios a limites2/4anos universais.
10. Estruture recurso com transcrição necessária, erro específico, fonte oficial atual e temporalidade, memória de cálculo e pedidos adequados. Respeite proibição de reforma para pior no recurso exclusivo defensivo e extensão da devolução; não proponha agravar posição do réu para corrigir outro erro. Não alegue teste comportamental ou resultado judicial realizado.

## Dicas

•1/8 refere-se ao intervalo abstrato, não necessariamente ao mínimo; não há fórmula legal fixa por vetor.
•Tema1194 altera análise da confissão e modula efeitos prejudiciais; leia comTema585 e datas.
•Arrependimento eficaz15 não é minorante de fração; diferencie16 e65IIIb.
•Qualificadora altera pena abstrata; majorante atua em fase distinta. Evite dupla valoração.
•Recalcule cada operação com seu denominador, resultado anterior e arredondamento legal; não use mínimo em todas fases.
•Confira art65I apósLei15160/2025 e sua temporalidade. Não prometa flexibilização daSúmula231 sem fonte aderente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100059 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
