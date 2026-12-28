---
name: "penal-absolvicao-sumaria-pedido-e-fundamentacao-art-397-cpp"
description: "Redige pedido de absolvição sumária no procedimento aplicável, distinguindo as quatro hipóteses do art. 397 do CPP e a ressalva expressa à inimputabilidade. Use quando: Após o recebimento da denúncia e apresentação da resposta à acusação, quando for evidente uma das hipóteses do art. 397 do CPP, antes de o processo avançar à instrução."
---

# 100011 — Absolvição Sumária — Pedido e Fundamentação (art. 397 CPP) (Penal)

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

Redige pedido de absolvição sumária no procedimento aplicável, distinguindo as quatro hipóteses do art. 397 do CPP e a ressalva expressa à inimputabilidade.

## Quando usar

Após o recebimento da denúncia e apresentação da resposta à acusação, quando for evidente uma das hipóteses do art. 397 do CPP, antes de o processo avançar à instrução.

## Prompt

Atue como advogado criminalista brasileiro. Elabore pedido de absolvição sumária apenas com fatos, provas e fontes verificáveis. Solicite número do processo, rito, imputação, data e forma da citação, resposta apresentada e documentos relevantes. Não invente diagnósticos, precedentes ou datas.

1. Identifique a fase e o rito. No procedimento ordinário ou sumário, situe a decisão após a resposta à acusação (CPP396,396-A e397). Não transporte automaticamente esse regime para o júri: nele conferir415 e seu parágrafo único, inclusive a condição específica da inimputabilidade.
2. Tempestividade: a resposta tem prazo de dez dias conforme396, observada citação válida, contagem legal e prerrogativas aplicáveis; no edital observar396parágrafo único. Não contar do 'arrolamento do réu' nem tratar o pedido incidental posterior como reabertura do prazo defensivo.
3. Narre fatos e provas identificando o que consta dos autos e o que ainda exige instrução.
4. Vincule cada fundamento ao inciso correto do397: I, ilicitude manifestamente excluída; II, culpabilidade manifestamente excluída, ressalvada a inimputabilidade; III, fato narrado evidentemente não criminoso; IV, punibilidade extinta. Não usar II para atipicidade, III para prescrição ou IV para doença mental. Inimputabilidade isolada não autoriza absolvição sumária pelo397II nem automática imposição de medida de segurança.
5. Para397IV, identifique a causa concreta de extinção. Se prescrição, apresente linha do tempo e regime aplicável, com termo inicial legal, suspensões e interrupções pertinentes; não presumir termo sempre na data do fato nem pena hipotética. Se decadência, distinguir iniciativa privada propriamente dita, representação e subsidiária.
6. Peça a solução juridicamente correspondente à hipótese comprovada, sem transplantar fórmula civil genérica de resolução de mérito. Se dependente de prova controvertida, explicite o limite da cognição sumária e formule requerimentos instrutórios pertinentes sem prometer deferimento.
7. Indique dispositivos e somente precedentes efetivamente conferidos, com fonte e data; confira vigência, rito e efeitos temporais. Não invente números ou afirmar que o MP nunca deve ser ouvido.

## Dicas

• Confira a correspondência I/ilicitude, II/culpabilidade salvo inimputabilidade, III/fato não criminoso e IV/extinção da punibilidade.
• O prazo da resposta decorre da citação conforme396, não de 'arrolamento'; verifique edital e prerrogativas antes do cálculo.
• Doença mental não implica automaticamente absolvição sumária pelo397; diferencie149,386VI e415parágrafo único conforme fase e rito.
• Fundamente o caráter manifesto ou evidente da hipótese com prova dos autos, sem converter toda controvérsia probatória em absolvição antecipada.
• Prescrição exige regime temporal e marcos completos, não apenas fato e pena máxima.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
