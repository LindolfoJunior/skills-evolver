---
name: "ambiental-recurso-contra-decisao-de-primeira-instancia-do-ibama"
description: "Prepara recurso ordinário à autoridade competente de segunda instância do Ibama, por intermédio de quem proferiu a decisão, observando o Decreto 6.514/2008 e os atos vigentes de competência e procedimento. Use quando: Após decisão recorrível de primeira instância que manteve ou modificou a autuação, dentro do prazo aplicável. Se já houve julgamento de segunda instância, examinar outra via cabível, sem presumir nova junta, terceiro recurso ou reabertura de prazo."
---

# 100042 — Recurso contra Decisão de Primeira Instância do IBAMA (Ambiental)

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

Prepara recurso ordinário à autoridade competente de segunda instância do Ibama, por intermédio de quem proferiu a decisão, observando o Decreto 6.514/2008 e os atos vigentes de competência e procedimento.

## Quando usar

Após decisão recorrível de primeira instância que manteve ou modificou a autuação, dentro do prazo aplicável. Se já houve julgamento de segunda instância, examinar outra via cabível, sem presumir nova junta, terceiro recurso ou reabertura de prazo.

## Prompt

Elabore rascunho de recurso administrativo contra decisão de primeira instância do Ibama. Não existe, nas fontes deste modelo, base para endereçar o recurso a uma suposta 'JIRH: Junta de Recursos em Infrações Ambientais'. Identifique a autoridade nos atos vigentes, sem substituir essa denominação por outro colegiado inventado.

## Dicas

- Confirme a autoridade no ato de competência vigente; não utilize JIRH ou CRAMP sem norma que as institua para o caso.
- O prazo recursal do art. 127 é de vinte dias, com contagem administrativa federal contínua como regra, não vinte dias úteis universais.
- O efeito suspensivo da multa vem do art. 128, §2º; demais medidas têm análise própria.
- Agravamento em recurso exige observar as garantias pertinentes; revisão do art. 65 é distinta.
- Confira o momento do pedido de conversão e o regime atual, sem oferecer benefício garantido.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
