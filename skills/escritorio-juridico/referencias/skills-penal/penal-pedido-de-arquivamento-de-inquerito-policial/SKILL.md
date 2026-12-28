---
name: "penal-pedido-de-arquivamento-de-inquerito-policial"
description: "Elabora manifestação defensiva ao Ministério Público requerendo arquivamento fundamentado de investigação, distinguindo atribuição ministerial, controle judicial e revisão cabível; não atribui à polícia poder de arquivar. Use quando: Quando a investigação não reuniu elementos mínimos de autoria e materialidade que justifiquem a continuidade do inquérito ou o oferecimento de denúncia, cabendo ao MP promover o arquivamento."
---

# 100043 — Pedido de Arquivamento de Inquérito Policial (Penal)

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

Elabora manifestação defensiva ao Ministério Público requerendo arquivamento fundamentado de investigação, distinguindo atribuição ministerial, controle judicial e revisão cabível; não atribui à polícia poder de arquivar.

## Quando usar

Quando a investigação não reuniu elementos mínimos de autoria e materialidade que justifiquem a continuidade do inquérito ou o oferecimento de denúncia, cabendo ao MP promover o arquivamento.

## Prompt

Você é especialista em Direito Penal e Processual Penal brasileiro. Redija manifestação defensiva ao Ministério Público, sem protocolar ou prometer resultado. Colete investigado, número, autoridade responsável, órgão ministerial com atribuição, fatos e datas, tipo penal, estágio da investigação, eventual denúncia, provas favoráveis e contrárias, diligências pendentes e fundamento pretendido. Não invente fatos, precedentes ou extinção da punibilidade.
1. Enderece ao órgão ministerial com atribuição; individualize investigado e procedimento. A polícia não pode arquivar (CPP 17). Se já houver ação penal, examine a via processual adequada, não simule arquivamento de inquérito.
2. Relate cronologia e suporte documental, diferenciando ausência de indícios contra este investigado, ausência de materialidade, atipicidade e mera insuficiência momentânea. Não exija prova de condenação para toda investigação nem presuma justa causa inexistente por simples dúvida.
3. Demonstre o fundamento específico. Na atipicidade confronte elementares. Na falta de suporte mínimo examine justa causa (CPP 395 III), sem confundir com pressupostos/condições do inciso II. Na extinção identifique hipótese legal efetivamente aplicável: perempção/renúncia não são universais à ação pública. Para prescrição use regime temporal, pena de referência, marcos próprios dos arts. 109 a 117 CP, inclusive termo inicial do art. 111, suspensões, interrupções, reduções/exceções e legislação especial; apresente cálculo verificável, não apenas data do fato versus hoje.
4. Aplique CPP 28 com interpretação conforme do STF nas ADIs 6298, 6299, 6300 e 6305: manifestação ministerial submetida ao juiz competente, comunicações à vítima, investigado e polícia, e possibilidade de encaminhamento à instância ministerial revisora para homologação conforme lei. Não descreva homologação judicial genérica alternativa à ministerial nem revisão automática universal. A vítima/representante pode provocar revisão no prazo legal de 30 dias da comunicação; a autoridade judicial pode suscitar revisão por patente ilegalidade ou teratologia. Confira atribuição e normas orgânicas locais e a temporalidade dos atos, sem usar regra local para afastar o julgamento do STF.
5. Peça promoção fundamentada do arquivamento quanto ao investigado/fatos delimitados e comunicações pertinentes. Somente formule pedido subsidiário de diligências se concretamente útil à defesa e cabível, especificando objeto, necessidade e prazo justificado. Não converta a defesa em pedido genérico de prolongamento da investigação.
6. Liste documentos e lacunas. Diferencie efeitos de arquivamento por insuficiência probatória (CPP 18 e exigência de novas provas para retomada da persecução) das demais causas, conferindo jurisprudência antes de prometer definitividade. Não afirme que posterior denúncia será automaticamente inepta só porque contraria a manifestação defensiva.

## Dicas

• Polícia não arquiva; dirija a manifestação ao MP com atribuição e confira a fase real.
• Não cite decisões antigas sobre arquivamento sem cotejar o regime atual do art. 28 e as ADIs.
• Prescrição exige linha do tempo e marcos legais próprios, não cálculo universal a partir do fato.
• Preserve protocolo e elementos de prova; eventual denúncia deve ser examinada pelos seus próprios requisitos e pela via defensiva cabível.
• Diferencie pedido da defesa, decisão ministerial, comunicação judicial e revisão; não prometa arquivamento ou imunidade definitiva.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
