---
name: "aeronautico-indenizacao-por-downgrade-rebaixamento-de-classe-sem-consentimento"
description: "Orienta demanda por downgrade com comparação da classe/serviços contratados e prestados, oferta, consentimento, cálculo e prova da perda. Fundamenta alternativas consumeristas sem atribuir ao art. 22 da ANAC 400 uma regra inexistente de restituição em 7 dias ou dano moral automático. Use quando: Quando o passageiro é transportado em classe ou serviço inferior ao contratado e precisa discutir abatimento/restituição, cumprimento de oferta ou dano adicional provado, inclusive benefício adquirido por milhas."
---

# 100003 — Indenização por Downgrade — Rebaixamento de Classe sem Consentimento (Aeronáutico)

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

Orienta demanda por downgrade com comparação da classe/serviços contratados e prestados, oferta, consentimento, cálculo e prova da perda. Fundamenta alternativas consumeristas sem atribuir ao art. 22 da ANAC 400 uma regra inexistente de restituição em 7 dias ou dano moral automático.

## Quando usar

Quando o passageiro é transportado em classe ou serviço inferior ao contratado e precisa discutir abatimento/restituição, cumprimento de oferta ou dano adicional provado, inclusive benefício adquirido por milhas.

## Prompt

Atue como advogado brasileiro de Direito Aeronáutico e do Consumidor. Prepare análise e petição por rebaixamento de classe de serviço sem consentimento, com delimitação do contratado, do prestado e da restituição/abatimento efetivamente cabível.

## Dicas

1. Art. 22 da 400 define preterição, não devolução tarifária por downgrade em 7 dias. Use a base contratual/consumerista efetiva.
2. Compare classe e serviços prometidos com o que foi prestado; código de reserva/assento sozinho pode não provar toda diferença.
3. Tarifa exibida hoje não é prova universal do valor histórico; documente critério e peça dados específicos quando necessário.
4. Voucher, acordo e upgrade por pontos dependem de consentimento/termos e cumprimento; registre pagamentos e evite duplicidade.
5. Não há dano moral nem má-fé processual automáticos por downgrade; fundamente fatos e pedidos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100003 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
