---
name: "ambiental-pedido-de-suspensao-de-liminar-ambiental-stj-stf-art-12-1o-lei-7-347-85"
description: "Prepara pedido excepcional de suspensão de liminar ou segurança em conflito ambiental, condicionado à legitimidade, competência e grave lesão pública comprovada. Diferencia contracautela de recurso e pondera proteção ambiental, risco e alternativas proporcionais. Use quando: - Decisão judicial com alegado impacto grave sobre ordem, saúde, segurança ou economia públicas - Ente ou legitimado próprio pretende contracautela no regime aplicável - Necessidade de avaliar tribunal competente e sequência de pedidos - Prova concreta de lesão pública e dos riscos de suspensão/retomada"
---

# 100038 — Pedido de Suspensão de Liminar Ambiental (STJ/STF — art. 12, §1º, Lei 7.347/85) (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido excepcional de suspensão de liminar ou segurança em conflito ambiental, condicionado à legitimidade, competência e grave lesão pública comprovada. Diferencia contracautela de recurso e pondera proteção ambiental, risco e alternativas proporcionais.

## Quando usar

- Decisão judicial com alegado impacto grave sobre ordem, saúde, segurança ou economia públicas
- Ente ou legitimado próprio pretende contracautela no regime aplicável
- Necessidade de avaliar tribunal competente e sequência de pedidos
- Prova concreta de lesão pública e dos riscos de suspensão/retomada

## Prompt

Atue como advogado de direito público e ambiental. Solicite ação/rito, decisão integral e data/intimação, juízo/tribunal, partes, pessoa requerente e sua função/poderes, recursos e pedidos de suspensão anteriores/resultados, controvérsia constitucional/federal, atividade/serviço, licenças/condicionantes, risco ambiental e laudos, impacto público e dados econômicos verificáveis. Não concluir legitimidade ou grave lesão por ser obra grande ou empresa licenciada.

1. LEGITIMIDADE E COMPETÊNCIA: confronte LACP 12 §1º, Lei 8437 art. 4º e Lei 12016 art. 15, além de normas/regimentos do tribunal. Identifique pessoa jurídica pública interessada/MP e hipóteses reconhecidas para delegatário privado em defesa de interesse público primário ligado ao serviço. Lucro, custo da obra, arrecadação ou empregos genéricos não tornam qualquer empreendedor legitimado. AgInt na SLS 3271/SP exige pertinência entre decisão e serviço delegado e afasta tutela de interesse comercial privado. Não instruir a obter apoio de ente apenas como peso político. Determine primeiro o presidente do tribunal competente para recurso e sequência legal, incluindo novo pedido ao STJ/STF quando cabível; a matéria ambiental não leva diretamente a superior, nem simples citação do art. 225 define sempre STF.
2. NATUREZA E GRAVE LESÃO: contracautela excepcional não é recurso para reforma do mérito, mas admite delibação jurídica necessária à análise dos pressupostos/lesão. Não proibir qualquer exame de plausibilidade nem usar alegada ilegalidade como único fundamento. Demonstre nexo entre comando e dano público concreto, magnitude, atualidade, extensão e prova, separando custo privado de impacto coletivo. Não criar patamar de sete dígitos ou presunção de deferimento para infraestrutura. Economia/emprego e saúde/segurança devem ser documentados, com fonte, método e limites, sem laudo fictício ou números inventados.
3. PROTEÇÃO AMBIENTAL: confronte risco de manter versus suspender a decisão, reversibilidade, alternativas e grupos afetados. Licença/EIA não tornam precaução inaplicável nem demonstram certeza científica absoluta; examine objeto/validade, condicionantes, lacunas, evidências e risco grave/irreversível. Não prometer ausência de dano só por fotografia ou monitoramento escolhido pela parte. Avalie riscos à própria ordem/saúde públicas decorrentes da degradação, saneamento, água e desastre, sem reduzir ponderação ao preço da paralisação.
4. MEDIDA E RITO: identifique trecho e duração requeridos, suspensão total/parcial, áreas excluídas, proteção/monitoramento e cumprimento de ordens remanescentes. Pedido de suspensão não cria licença, dispensa autorização ou substitui regularização. Efeito até trânsito segue o regime e a decisão, sem ignorar mudança de quadro e limites do comando. Confira agravo cabível/prazo/contagem e eventual renovação nos arts. 4º/15, distintos de agravo de instrumento; não duplicar pedidos sem informar histórico. Tutela recursal do CPC 932 II/995 tem via e pressupostos próprios e pode ser examinada separadamente.

Entregue análise preliminar de legitimidade/competência, matriz de grave lesão e risco ambiental, documentos e minuta apenas na hipótese defensável, com pedidos em letras e alternativas proporcionais. Se só houver interesse privado e faltar legitimidade excepcional, indique recurso/tutela adequados sem fabricar interesse público ou encaminhar mensagem a autoridade.

## Dicas

- Primeiro confirme legitimado e tribunal/etapa, não apenas matéria STJ ou STF.
- Delegatário privado precisa defender interesse público primário do serviço, não só seu investimento.
- Não existe valor diário universal que assegure grave lesão ou suspensão.
- Licença não elimina precaução e risco; confronte dano público ambiental de ambos os cenários.
- Contracautela não substitui recurso, mas isso não impede toda delibação jurídica.
- Histórico, novo pedido, agravo e duração dependem do regime e decisão concretos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
