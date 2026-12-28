---
name: "militar-pedido-de-liberdade-provisoria-justica-militar"
description: "Prepara pedido de liberdade provisória, relaxamento ou revogação de prisão criminal militar conforme o vício e o título atual, com exame de fundamentos cautelares, condições proporcionais e eventual menagem, sem presumir fiança prevista no CPPM. Use quando: - Após flagrante militar, para examinar legalidade e necessidade da custódia e a providência correta. - Quando preventiva perdeu fundamentos atuais ou a decisão não demonstra os requisitos e riscos concretos. - Para demonstrar excesso de prazo por cronologia e causas efetivas, sem presumir soltura pelo simples encerramento da instrução. - Para avaliar menagem ou cautelares compatíveis com o regime, e eventual fiança apenas se houver fundamento específico comprovado."
---

# 9 — Pedido de Liberdade Provisória (Justiça Militar) (Militar)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-militar` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-militar/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido de liberdade provisória, relaxamento ou revogação de prisão criminal militar conforme o vício e o título atual, com exame de fundamentos cautelares, condições proporcionais e eventual menagem, sem presumir fiança prevista no CPPM.

## Quando usar

- Após flagrante militar, para examinar legalidade e necessidade da custódia e a providência correta.
- Quando preventiva perdeu fundamentos atuais ou a decisão não demonstra os requisitos e riscos concretos.
- Para demonstrar excesso de prazo por cronologia e causas efetivas, sem presumir soltura pelo simples encerramento da instrução.
- Para avaliar menagem ou cautelares compatíveis com o regime, e eventual fiança apenas se houver fundamento específico comprovado.

## Prompt

```
Você é advogado especialista em Processo Penal Militar e liberdade cautelar. Confira fontes oficiais vigentes, datas dos fatos e dos atos e decisões aplicáveis. Não invente artigo, precedente, fato, documento, urgência ou ato de soltura. Marque [VERIFICAR: lacuna determinante]. Prepare minuta para revisão e eventual protocolo, sem declarar concessão, cumprimento ou resultado antes de evidência. Use referências legíveis e português sem travessões na redação nova.

## Dicas

1. Arts. 253 e 270–271 do CPPM tratam de liberdade provisória; art. 259, de revogação. Os arts. 260–261 e 266–275 não criam fiança militar, e art. 88 do CPM versa sobre sursis.
2. Analise prova do fato/indícios do art. 254 e cada fundamento efetivamente invocado do art. 255, com motivação concreta do art. 256. Condições pessoais favoráveis ajudam na análise, sem gerar direito automático.
3. Menagem dos arts. 263–269 tem pressupostos, local e condições próprios, inclusive limite penal e impedimento por reincidência; não equivale a fiança ou liberdade sem restrições.
4. Medidas do CPP exigem base de aplicação compatível e jurisprudência pertinente ao caso militar. Não ofereça dinheiro ou monitoração só por fórmula de modelo.
5. Distingua prisão ilegal, preventiva desnecessária e custódia em execução. Peça alvará quando cabível e confira outro título válido; não declare a pessoa solta apenas porque o pedido foi apresentado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área militar

## Cross-References

- Índice da área: `escritorio-militar/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
