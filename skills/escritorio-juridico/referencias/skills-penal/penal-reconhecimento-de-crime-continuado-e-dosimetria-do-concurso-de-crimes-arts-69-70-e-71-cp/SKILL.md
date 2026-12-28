---
name: "penal-reconhecimento-de-crime-continuado-e-dosimetria-do-concurso-de-crimes-arts-69-70-e-71-cp"
description: "Analisa e peticiona pelo reconhecimento do crime continuado, concurso formal ou material, com impacto direto na dosimetria da pena, aplicando as regras do sistema de exasperação e acumulação material. Use quando: Na fase de alegações finais ou apelação, quando o réu praticou múltiplas condutas e há divergência sobre o enquadramento como crime continuado ou concurso, com reflexos expressivos na pena final."
---

# 100031 — Reconhecimento de Crime Continuado e Dosimetria do Concurso de Crimes (arts. 69, 70 e 71 CP) (Penal)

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

Analisa e peticiona pelo reconhecimento do crime continuado, concurso formal ou material, com impacto direto na dosimetria da pena, aplicando as regras do sistema de exasperação e acumulação material.

## Quando usar

Na fase de alegações finais ou apelação, quando o réu praticou múltiplas condutas e há divergência sobre o enquadramento como crime continuado ou concurso, com reflexos expressivos na pena final.

## Prompt

Analise o concurso de crimes e redija a peça cabível à fase e aos dados fornecidos. Escolha o enquadramento juridicamente demonstrado, não simplesmente a menor pena imaginável. Não invente unidade de desígnios, número de delitos, datas ou penas.

1. MATRIZ FÁTICA E PROCESSUAL. Para cada delito: conduta, data, local, vítima, tipo, execução/consumação, prova, pena individual em cada fase e decisão recorrida. Distinguir fato provado de imputação ou hipótese. Indicar lei aplicável, fase, competência, recurso e limites do pedido. Se faltar dado para cálculo, mostrar cenário condicionado, não número fictício.

2. REGIME JURÍDICO. CP69: mais de uma ação/omissão e crimes em concurso material, com soma das penas e observância de suas regras. CP70: uma ação/omissão e pluralidade de crimes; distinguir concurso formal próprio, com pena mais grave ou uma delas se iguais acrescida de1/6 até metade, do impróprio, em que conduta dolosa e desígnios autônomos conduzem à soma. No próprio, cotejar limite do cúmulo material benéfico do art70 parágrafo único; não atribuir essa regra à Súmula659.
CP71: crimes da mesma espécie, semelhança de tempo/lugar/execução e demais condições, além de unidade de desígnios segundo orientação do STJ. Não confundir habitualidade com continuação nem presumir vínculo porque os delitos são próximos ou iguais. Examinar classificação e precedentes específicos; mesmo gênero/bem jurídico não basta. Tema1353/STJ afasta continuidade entre CP168-A e337-A, espécies distintas. Não fixar regra universal sobre espécie somente pela comparação de números de artigos, sem verificar contexto e precedentes.
Na continuidade comum, pena de um crime se idênticas ou a mais grave se diversas, aumentada1/6–2/3. Súmula659/STJ: duas infrações1/6; três1/5; quatro1/4; cinco1/3; seis1/2; sete ou mais2/3. Fundamentar quantidade demonstrada e, se indeterminada, buscar orientação específica, não inventar contagem.
Na continuidade específica CP71 parágrafo único, verificar cumulativamente crimes dolosos, vítimas diferentes e violência ou grave ameaça à pessoa; fundamentar elementos subjetivos e circunstâncias legais. Pode alcançar até o triplo, não teto de3/4 nem majoração fixa automática; observar remissão aos limites CP70 parágrafo único e75. Não transportar mecanicamente tabela659 sem examinar regime específico.

3. CÁLCULO AUDITÁVEL. Apurar penas individuais e concurso na etapa correta, sem recalcular pena-base automaticamente só porque muda a modalidade de concurso. Comparar apenas hipóteses admissíveis ou explicitamente condicionais. Mostrar base, fração, operação e resultado em unidade uniforme, conferindo arredondamentos legais, eventual bis in idem e regra própria das multas. Separar pena aplicada de limite de cumprimento CP75; teto não apaga condenação nem vira denominador universal de benefícios (STF715). Verificar temporalidade30/40anos e legislação aplicável, sem retroagir teto mais gravoso. Na continuidade/permanência que atravessa mudança legislativa, enfrentar STF711 em vez de aplicar automaticamente a lei da primeira conduta.

4. PEDIDO E FONTES. Identificar erro concreto, regime sustentado, operação corrigida e consequência. Em recurso exclusivo defensivo, respeitar vedação à reformatio in pejus; não prometer ausência de novo julgamento nem reforma integral sem examinar o vício e a competência. Se conclusão exige reexame fático vedado na via eleita, registrar limite e alternativa. Distinguir concurso de crimes de concurso de pessoas e conflito aparente. Entregar quadro fato–requisito–prova–cálculo e pedidos principal/subsidiários condicionados. Conferir fontes oficiais atuais e lei temporal; não citar julgados não consultados.

## Dicas

• Compare penas apenas após verificar requisitos de cada modalidade; a opção não é livre escolha da menor pena.
• Continuidade exige vínculo subjetivo além de circunstâncias objetivas; não equivale a habitualidade.
• CP71 parágrafo único permite até o triplo nas condições legais; não existe teto geral de3/4.
• Súmula659 trata de frações por quantidade na continuidade; cúmulo material benéfico decorre deCP70 parágrafo único.
• Teto de cumprimento não reduz automaticamente pena aplicada nem base de benefícios; distinguir lei temporal e STF711/715.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
