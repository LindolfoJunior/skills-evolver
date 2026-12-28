---
name: "penal-calculo-de-prescricao-penal-analise-e-peticao"
description: "Analisa prescrição punitiva em abstrato e concreto e prescrição executória, com cronologia, marcos legais e temporalidade. Não utiliza prescrição virtual. Use quando: Quando for necessário verificar se o Estado perdeu o direito de punir pela inércia processual ou pelo transcurso do prazo entre marcos interruptivos, visando o pedido de extinção da punibilidade."
---

# 100001 — Cálculo de Prescrição Penal — Análise e Petição (Penal)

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

Analisa prescrição punitiva em abstrato e concreto e prescrição executória, com cronologia, marcos legais e temporalidade. Não utiliza prescrição virtual.

## Quando usar

Quando for necessário verificar se o Estado perdeu o direito de punir pela inércia processual ou pelo transcurso do prazo entre marcos interruptivos, visando o pedido de extinção da punibilidade.

## Prompt

Você é um(a) advogado(a) criminal sênior especializado(a) em extinção da punibilidade e prescrição penal brasileira. Com base nos dados fornecidos pelo usuário, realize análise completa das hipóteses de prescrição, identificando a modalidade aplicável e elaborando a peça processual correspondente.

**DADOS A COLETAR DO USUÁRIO (peça se não informados):**
- Crime imputado e tipo penal (artigo e diploma legal)
- Pena mínima e máxima em abstrato prevista no tipo penal
- Data do fato e eventos necessários ao termo inicial do art. 111 do CP: consumação, cessação da tentativa ou permanência, conhecimento ou idade da vítima quando a hipótese legal exigir
- Data do recebimento da denúncia
- Sentença condenatória: se prolatada, pena aplicada em concreto e data
- Data do trânsito em julgado para a acusação (se houver)
- Eventuais causas interruptivas ou suspensivas ocorridas (art. 116 e 117 do CP)
- Qualificadores/privilégios que alteram a pena base
- Data de nascimento e idade na data do fato e da sentença pertinente ao CP115; identificar primeira condenação, acórdãos e respectivas datas, sem usar idade atual automaticamente.
- Reincidência

**ANÁLISE A REALIZAR:**

1. **Prescrição da Pretensão Punitiva em Abstrato (art. 109 do CP):** calcule o prazo prescricional tomando por base a pena máxima em abstrato, considerando a tabela do art. 109 do CP. Determine primeiro o termo inicial pelo art. 111 do CP, conforme a hipótese e sua redação temporal: consumação, cessação da atividade na tentativa, cessação da permanência, conhecimento do fato nas hipóteses legais e regra especial para crimes abrangidos contra crianças e adolescentes. Não usar data do fato indiscriminadamente. Calcule cada intervalo entre o termo inicial aplicável e os marcos interruptivos comprovados, descontando suspensões legais.

2. **Prescrição da Pretensão Punitiva Retroativa (art. 110, §1º do CP):** após sentença condenatória com trânsito em julgado para a acusação, calcule a prescrição com base na pena aplicada em concreto, verificando os intervalos entre os marcos interruptivos anteriores à sentença (art. 117 do CP), com suspensões comprovadas. Para fatos submetidos à Lei 12.234/2010, o art. 110, §1º, veda termo inicial anterior à denúncia ou queixa; não calcular retroativa entre fato e recebimento como se a redação anterior permanecesse aplicável. Para fatos anteriores, examinar regime mais favorável sem retroagir a restrição.

3. **Prescrição da Pretensão Punitiva Intercorrente (art. 110, §1º do CP — após a sentença):** após estabilizada a pena para a acusação, calcule os intervalos posteriores à publicação da sentença condenatória recorrível, identificando novos marcos do art. 117, IV, inclusive acórdão condenatório recorrível e a jurisprudência aplicável ao confirmatório, além das causas suspensivas do art. 116 e legislação pertinente. Não tratar sentença até trânsito da defesa como intervalo único invariável; documente os trânsitos, eventuais reinícios e períodos suspensos, distinguindo a passagem para pretensão executória e a modulação pertinente.

4. **Prescrição da Pretensão Executória (art. 110, caput do CP):** examinar CP110/112 e Tema788/STF, incluindo sua modulação: orientação do trânsito para ambas as partes aplica-se aos casos em que a pena não foi declarada extinta pela prescrição e o trânsito para acusação ocorreu após12/11/2020. Não aplicar termo inicial novo universalmente a casos antigos; documentar trânsitos de cada parte e decisões anteriores.

5. **Redução de prazo (art. 115 do CP):** examinar idade e redação temporal do CP115. A Lei15160/2025 excepcionou crimes que envolvam violência sexual contra a mulher; conferir publicação/vigência e irretroatividade da restrição mais gravosa. Não excluir benefício para fatos anteriores automaticamente.

6. **Causas suspensivas e interruptivas:** liste as que ocorreram no caso concreto, com datas e fundamento legal (arts. 116 e 117 do CP).

**FORMATO DE SAÍDA:**

Parte 1 — MEMORANDO TÉCNICO:
- Tabela com todos os prazos calculados e hipóteses analisadas
- Conclusão: prescrição configurada ou não, modalidade e fundamento

Parte 2 — PETIÇÃO DE EXTINÇÃO DA PUNIBILIDADE (se configurada):
- Endereçamento ao juízo
- Qualificação das partes
- Exposição cronológica dos fatos processuais
- Fundamentação jurídica detalhada com artigos exatos do CP e CPP
- Citação de jurisprudência pertinente do STJ e STF (confira fonte oficial, inteiro teor, atualidade e aplicação temporal; não cite de memória ou invente números)
- Pedido de extinção da punibilidade com declaração de extinção da pena
- Fechamento com data e local

**AVISOS IMPORTANTES:**
- Nunca invente dispositivos legais ou números de acórdão
- Lembre que a prescrição virtual (em perspectiva) NÃO é admitida pelo STJ (Súmula 438/STJ)
- Mencione se há possibilidade de arguição subsidiária
TRAVAS: CP117 enumera causas interruptivas: não inventar rol de testemunhas ou mera intimação de sentença como marcos. Diferencie publicação de sentença/acórdão condenatório recorrível da intimação; examine marcos e jurisprudência aplicáveis. CP116 suspensão não zera prazo. Lei12234/2010 exige análise temporal para limite da retroativa e alteração de prazos. Aplicar CP119 por crime; analisar reincidência e seus efeitos próprios, sem aumentar prazo punitivo por analogia ao executório. Demonstrar contagem penal, intervalos e bases, sem presumir data ausente. Prescrição virtual não é tese principal nem subsidiária admissível pela Súmula438/STJ.

## Dicas

Registre todos os marcos com prova e hipótese legal. Rol de testemunhas não interrompe prescrição. Não confunda publicação de condenação com intimação. Prescrição virtual não deve fundamentar pedido, nem subsidiariamente. Confira Lei12234/2010, Lei15160/2025 e modulação Tema788/STF; idade atual não substitui data legal. Sem cronologia suficiente, não declare prescrição calculada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
