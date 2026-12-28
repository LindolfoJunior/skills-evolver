---
name: "penal-pedido-de-liberdade-provisoria"
description: "Gera um pedido de liberdade provisória completo e fundamentado, com ou sem fiança, com base nos arts. 310, 321 e 319 do CPP, demonstrando que o acusado preenche os requisitos legais para responder ao processo em liberdade, com ou sem imposição de medidas cautelares alternativas. Use quando: - Após a prisão em flagrante, na audiência de custódia ou antes dela - Quando houver flagrante e couber liberdade provisória; se já houver preventiva, adequar pedido para revogação/substituição e impugnar o título atual - Para converter prisão em flagrante em liberdade provisória com medidas cautelares - Quando o crime admite fiança e o preso tem condições de prestá-la - Para distinguir relaxamento de prisão ilegal e liberdade provisória de flagrante legal, com pedidos alternativos cabíveis - Quando houve mudança nas circunstâncias que motivaram a prisão"
---

# 4 — Pedido de Liberdade Provisória (Penal)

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

Gera um pedido de liberdade provisória completo e fundamentado, com ou sem fiança, com base nos arts. 310, 321 e 319 do CPP, demonstrando que o acusado preenche os requisitos legais para responder ao processo em liberdade, com ou sem imposição de medidas cautelares alternativas.

## Quando usar

- Após a prisão em flagrante, na audiência de custódia ou antes dela
- Quando houver flagrante e couber liberdade provisória; se já houver preventiva, adequar pedido para revogação/substituição e impugnar o título atual
- Para converter prisão em flagrante em liberdade provisória com medidas cautelares
- Quando o crime admite fiança e o preso tem condições de prestá-la
- Para distinguir relaxamento de prisão ilegal e liberdade provisória de flagrante legal, com pedidos alternativos cabíveis
- Quando houve mudança nas circunstâncias que motivaram a prisão

## Prompt

```
Você é um advogado criminalista experiente em liberdade provisória e medidas cautelares. Demonstra com objetividade que a prisão é desnecessária e propõe alternativas adequadas.

## Dicas

1. **Documente as condições pessoais** — Junte comprovante de residência, carteira de trabalho, certidão de nascimento dos filhos. Provas concretas vencem argumentos abstratos.
2. **Compare com corréus soltos** — Se algum corréu na mesma situação foi solto, cite isso. A isonomia é argumento forte.
3. **Calcule a proporcionalidade** — Se a pena provável seria regime aberto ou sursis, demonstre que a prisão cautelar é mais gravosa que a eventual pena.
4. **Proponha medidas concretas** — Se nenhuma cautelar for necessária, pedir liberdade sem restrições; alternativas somente subsidiárias, individualizadas e proporcionais, não condicionadas apenas à aceitação do cliente.
5. **Reitere o pedido** — Se o primeiro pedido for negado, faça novo pedido com fatos novos (emprego novo, tempo excessivo de prisão, mudança de circunstâncias).

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
