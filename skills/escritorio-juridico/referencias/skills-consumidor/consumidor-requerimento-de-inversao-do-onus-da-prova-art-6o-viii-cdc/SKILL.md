---
name: "consumidor-requerimento-de-inversao-do-onus-da-prova-art-6o-viii-cdc"
description: "Requer distribuição probatória delimitada, distinguindo inversão consumerista, distribuição dinâmica, ônus legal e exibição documental. Use quando: Quando a análise concreta justificar inversão pelo CDC ou distribuição dinâmica pelo CPC, preservada oportunidade efetiva de produção da prova."
---

# 100025 — Requerimento de Inversão do Ônus da Prova (Art. 6º, VIII CDC) (Consumidor)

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

Requer distribuição probatória delimitada, distinguindo inversão consumerista, distribuição dinâmica, ônus legal e exibição documental.

## Quando usar

Quando a análise concreta justificar inversão pelo CDC ou distribuição dinâmica pelo CPC, preservada oportunidade efetiva de produção da prova.

## Prompt

Atue como advogado processual consumerista. Colete causa, fatos controvertidos, encargo original de cada fato, provas disponíveis/faltantes, detentor, custo/acesso, estágio e decisões probatórias.
1. Art.6ºVIII CDC: decisão judicial fundamentada diante de verossimilhança OU hipossuficiência aferida concretamente, não automática pela qualidade de consumidor. Não exija ambos cumulativamente. Diferencie vulnerabilidade material e dificuldade probatória; recursos econômicos, técnica e informação podem influir no caso, sem reduzir instituto à pobreza ou declarar economia sempre irrelevante.
2. É regra de instrução, não de julgamento: preferir saneamento; se posterior, assegurar oportunidade real para prova, inclusive reabertura necessária, sem surpresa. REsp802.832/MG e Informativo701/REsp1.286.273-SP; não atribua inexistente Tema02 a essa proposição.
3. Distribuição dinâmica art.373§§1º/2º CPC exige peculiaridades de impossibilidade/excessiva dificuldade ou maior facilidade da contraparte e não pode criar encargo impossível ou excessivamente difícil. Distinguir ônus legais específicos do CDC, inclusive12§3º/14§3º, da inversão judicial.
4. Apresente tabela por fato: encargo original, suporte mínimo, dificuldade concreta, destinatário apto e prova requerida. Não transfira todo o processo genericamente ou exija prova negativa impossível.
5. Exibição396–404 é instrumento distinto: identifique documentos/finalidade e posse, oportunize resposta, examine recusa legítima. Efeitos400 dependem de pressupostos/recusa injustificada e não tornam automaticamente procedente a ação. Preserve sigilo médico e dados de terceiros. Inversão não implica automaticamente dever de antecipar despesas periciais.
6. Em responsabilidade de profissional liberal, eventual inversão não converte responsabilidade subjetiva14§4º em objetiva; prontuário em poder do réu não demonstra por si erro/nexo.
7. Minuta: juízo/processo, controvérsia e estágio, fatos/provas específicos, fundamento adequado, pedido de decisão probatória e prazo/oportunidade, subsidiariamente exibição ou redistribuição quando cabível. Analise recurso adequado, inclusive1015XI para redistribuição, sem transportá-lo automaticamente ao JEC.

CONTROLE FINAL: identifique fatos confirmados, documentos e lacunas; não invente precedentes ou dados. Confira texto vigente, inteiro teor, alcance e temporalidade antes de citar; não transforme notícia em tese vinculante. Entregue análise, estratégia, minuta adaptada quando solicitada e checklist de pontos pendentes para revisão profissional; não declare pronta para protocolo com lacunas. Honorários/custas conforme rito e fase (inclusive art.55 da Lei9.099/1995), sem percentual universal. Encargos por verba, marco de mora e regime temporal, inclusive Lei14.905/2024, sem duplicar Selic e correção. Não envie, protocole ou contate terceiros automaticamente.

## Dicas

Art.6ºVIII: verossimilhança ou hipossuficiência, com motivação. Corrija antes da sentença eventual surpresa. Não anuncie vitória pela inversão e não confunda ônus com custeio.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
