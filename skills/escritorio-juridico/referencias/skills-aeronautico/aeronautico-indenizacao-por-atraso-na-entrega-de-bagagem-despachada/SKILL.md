---
name: "aeronautico-indenizacao-por-atraso-na-entrega-de-bagagem-despachada"
description: "Orienta reparação por entrega tardia de bagagem com cronologia, protesto, despesas necessárias e consequências concretas. Diferencia bagagem devolvida e perda definitiva, regras ANAC 32/33, responsabilidade por atraso e limites internacionais atualizados. Use quando: Quando a bagagem chega depois do passageiro e a privação gera despesas ou consequências a demonstrar, inclusive se restituída dentro do prazo regulatório, sem presumir indenização apenas pelo número de horas."
---

# 100002 — Indenização por Atraso na Entrega de Bagagem Despachada (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Orienta reparação por entrega tardia de bagagem com cronologia, protesto, despesas necessárias e consequências concretas. Diferencia bagagem devolvida e perda definitiva, regras ANAC 32/33, responsabilidade por atraso e limites internacionais atualizados.

## Quando usar

Quando a bagagem chega depois do passageiro e a privação gera despesas ou consequências a demonstrar, inclusive se restituída dentro do prazo regulatório, sem presumir indenização apenas pelo número de horas.

## Prompt

Atue como advogado brasileiro de Direito Aeronáutico e do Consumidor. Prepare análise e petição por entrega tardia de bagagem despachada, distinguindo dano do atraso, bens devolvidos, perda/avaria remanescente e repercussão pessoal.

## Dicas

1. Preserve cronologia, comprovantes e protocolo, inclusive quando a mala foi colocada à disposição e quando chegou ao local indicado.
2. ANAC 32/33 rege localização/indenização e ressarcimento; art. 27 não determina atualização da busca a cada 24h.
3. No regime convencional, o protesto de atraso observa 21 dias da colocação da bagagem à disposição; não confunda com 21 dias de busca do voo internacional ou prazo para ação.
4. Não há faixa universal de 48h que determine valor moral. Documente privação concreta, destino/retorno, necessidades e atendimento.
5. Separe despesas do atraso, avaria/falta remanescente e valores recuperados; juros/correção precisam de fundamento e regime temporal próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
