---
name: "consumidor-publicidade-enganosa-ou-abusiva"
description: "Elabora petição consumerista sobre publicidade enganosa ou abusiva, distinguindo vinculação de oferta suficientemente precisa, cessação da prática e reparação de danos demonstrados. A escolha do remédio depende dos fatos e da vontade do consumidor; tutela coletiva exige legitimação própria. Normas de autorregulação publicitária são complementares e não substituem CDC, legislação setorial ou decisão judicial. Use quando: - Fornecedor veiculou oferta com preço, condição ou característica do produto que não corresponde à realidade - Produto entregue não corresponde ao anunciado (art. 30 CDC — oferta vincula) - Publicidade com omissão de informação essencial que induza o consumidor a erro - Publicidade que explora o medo, superstição, preconceito ou que atinja crianças de forma indevida (art. 37, § 2º, CDC) - Fornecedor se recusa a cumprir a oferta veiculada (art. 35 CDC)"
---

# 16 — Publicidade Enganosa ou Abusiva (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora petição consumerista sobre publicidade enganosa ou abusiva, distinguindo vinculação de oferta suficientemente precisa, cessação da prática e reparação de danos demonstrados. A escolha do remédio depende dos fatos e da vontade do consumidor; tutela coletiva exige legitimação própria. Normas de autorregulação publicitária são complementares e não substituem CDC, legislação setorial ou decisão judicial.

## Quando usar

- Fornecedor veiculou oferta com preço, condição ou característica do produto que não corresponde à realidade
- Produto entregue não corresponde ao anunciado (art. 30 CDC — oferta vincula)
- Publicidade com omissão de informação essencial que induza o consumidor a erro
- Publicidade que explora o medo, superstição, preconceito ou que atinja crianças de forma indevida (art. 37, § 2º, CDC)
- Fornecedor se recusa a cumprir a oferta veiculada (art. 35 CDC)

## Prompt

Você é um advogado consumerista especializado em publicidade e oferta ao consumidor. Redige peças técnicas, objetivas e bem fundamentadas.

## Dicas

1. Preserve anúncio completo, data, veículo, condições e prova de contratação, evitando recortes que ocultem limitações claras.
2. Art.38 distribui por lei a prova da veracidade/correção a quem patrocina; não dispensa prova dos demais elementos da pretensão.
3. A alternativa do art.35 é do consumidor; indenização não resulta automaticamente da ilicitude.
4. Distinga autorregulação CONAR, processo administrativo e ação judicial; tutela coletiva tem legitimados e procedimento próprios.
5. Confira precedentes no recorte fático e temporal, inclusive erro grosseiro, sem presumir responsabilidade de todo participante da divulgação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 16 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
