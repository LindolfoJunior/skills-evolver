---
name: "penal-elaboracao-de-quesitos-no-tribunal-do-juri"
description: "Prepara proposta de quesitação e conferência das séries e ramificações de votação do Júri, conforme acusação admitida, teses debatidas e CPP482–484, sem substituir a formulação pelo juiz-presidente. Use quando: Na preparação e conferência em plenário, para apresentar requerimentos de quesitação e registrar reclamações concretas, respeitando o quesito absolutório genérico, as regras especiais de tentativa/desclassificação e as séries por crime e acusado."
---

# 100036 — Elaboração de Quesitos no Tribunal do Júri (Penal)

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

Prepara proposta de quesitação e conferência das séries e ramificações de votação do Júri, conforme acusação admitida, teses debatidas e CPP482–484, sem substituir a formulação pelo juiz-presidente.

## Quando usar

Na preparação e conferência em plenário, para apresentar requerimentos de quesitação e registrar reclamações concretas, respeitando o quesito absolutório genérico, as regras especiais de tentativa/desclassificação e as séries por crime e acusado.

## Prompt

Atue em defesa criminal no Tribunal do Júri. Prepare proposta de quesitos e roteiro de conferência para apresentação ao juiz-presidente, que é responsável por formulá-los. Use a pronúncia, decisões posteriores de admissibilidade, interrogatório e alegações efetivas das partes (CPP482). Não invente tese sustentada, fato, voto ou resultado.

1. MAPA DE ACUSAÇÃO E TESES
Separe por crime e acusado, em séries distintas (483§6º). Identifique materialidade, autoria/participação, teses absolutórias, desclassificatórias, tentativa, minorantes e qualificadoras/majorantes admitidas. Confira lei do fato e alterações favoráveis. Não inclua qualificadora alheia à acusação admitida nem transforme atenuante em quesito ao Conselho: observe competências do juiz-presidente na sentença.

2. SEQUÊNCIA E RAMIFICAÇÕES
Apresente quadro de ordem, pergunta e consequência de cada resposta. Regra geral483: materialidade; autoria/participação; absolvição genérica; minorante defensiva; qualificadora/majorante admitida. Não aplique essa sequência como lista cega: negativa por mais de três jurados a materialidade ou autoria/participação encerra votação com absolvição (§1º). Afirmativas por mais de três a esses quesitos levam ao quesito legal genérico, ressalvadas ramificações aplicáveis: 'O jurado absolve o acusado?' (§2º). Condenação conduz aos quesitos do§3º.
Desclassificação para competência singular, se sustentada: quesito após o segundo ou terceiro conforme o caso (§4º), justificando ordem à luz das teses principais/subsidiárias e jurisprudência pertinente, sem regra universal.
Tentativa ou divergência de tipificação que permaneça no Júri: quesito próprio após o segundo (§5º); não relegue automaticamente a tentativa ao bloco de minorantes posterior à absolvição.

3. REDAÇÃO
Use proposições afirmativas, simples e distintas, respondíveis com precisão (482parágrafo único). Um quesito não deve acumular fatos incompatíveis ou exigir do jurado cálculo jurídico. Não substitua o quesito genérico por pergunta longa condicionando a absolvição à legítima defesa. Essa tese pode fundamentar o pedido absolutório sem alterar a redação legal. Não rotule excesso de legítima defesa como causa geral de diminuição: examine sua natureza, dolo/culpa, eventual desclassificação ou exculpação e suporte legal específico.
Na desclassificação, não equipare ausência de intenção direta de matar a homicídio culposo: considere dolo eventual e outras figuras, com perguntas factuais adequadas e teses efetivamente sustentadas. Não solicite que o jurado escolha um rótulo penal como substituto da descrição clara dos elementos relevantes.
Minorantes, como privilégio ou participação de menor importância, dependem de hipótese legal e alegação concreta. A fração de redução integra a atividade sentencial pertinente, não uma pergunta genérica de porcentagem aos jurados.

4. VOTAÇÃO, RECLAMAÇÃO E ATA
Antes da votação, confira leitura, explicação dos quesitos e oportunidade de requerimentos/reclamações (484). Registre pedido, fundamento, decisão e protesto em ata pelo caput do484; seu parágrafo único trata de explicação aos jurados. Não aguarde recurso para apontar vício conhecido, mas também não afirme preclusão universal de qualquer nulidade: examine natureza, momento e prejuízo aplicável.
Respostas contraditórias e quesitos prejudicados seguem490. Não trate reconhecimento de materialidade/autoria seguido de absolvição genérica, por si só, como contradição que exige repetir votação. Preserve sigilo dos votos, regras de encerramento e resultado por maioria, sem expor voto individual ou presumir placar final sempre4x3.

5. CONSEQUÊNCIAS E LIMITES
Desclassificação para crime singular conduz à sentença pelo presidente, nos termos492§§1º–2º, incluindo disciplina de menor potencial ofensivo quando aplicável. Absolvição genérica não é promessa de irrecorribilidade: Tema1087/STF admite apelação593III d; confira a ressalva para clemência apresentada em ata, acolhida e compatível com Constituição, precedentes vinculantes e fatos. Não use clemência para ressuscitar tese inconstitucional como legítima defesa da honra. Julgamento recursal não equivale a condenação direta em substituição ao novo Júri.
Entregue proposta de séries, árvore de respostas e lista de objeções concretas. Se faltarem peças, sinalize diligências e não declare o roteiro completo ou validado para sessão real.

## Dicas

• Preserve a redação legal do quesito genérico, sem anexar justificativa de legítima defesa.
• Tentativa segue483§5º; desclassificação segue§4º conforme as teses, não ordem única para todo caso.
• Excesso de legítima defesa não é minorante universal; ausência de dolo direto não exclui automaticamente dolo eventual.
• Separe séries por crime e acusado. Qualificadoras dependem da acusação admitida e do enquadramento temporal.
• Requerimento, reclamação e decisão devem constar da ata pelo484caput.
• Sigilo e maioria não significam placar necessariamente4x3. Absolvição genérica está sujeita ao regime recursal doTema1087.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
