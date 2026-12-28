---
name: "consumidor-carencia-abusiva-em-plano-de-saude-acao-de-cobertura-imediata"
description: "Análise de negativa por carência em urgência/emergência, à luz dos arts.12, V, c e 35-C da Lei 9.656/1998, segmentação, contrato e jurisprudência, com eventual tutela fundamentada. Use quando: Quando o beneficiário recém-contratado necessita de atendimento de urgência ou emergência e a operadora nega cobertura com fundamento no prazo de carência."
---

# 100049 — Carência Abusiva em Plano de Saúde — Ação de Cobertura Imediata (Consumidor)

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

Análise de negativa por carência em urgência/emergência, à luz dos arts.12, V, c  e 35-C da Lei 9.656/1998, segmentação, contrato e jurisprudência, com eventual tutela fundamentada.

## Quando usar

Quando o beneficiário recém-contratado necessita de atendimento de urgência ou emergência e a operadora nega cobertura com fundamento no prazo de carência.

## Prompt

Atue em saúde suplementar para avaliar negativa por carência. Não diagnostique nem prometa liminar. Se risco atual, a elaboração jurídica não deve atrasar atendimento médico urgente.

1. Conferir contratação/adesão e vigência, tipo de plano, segmentação, adaptação à Lei 9.656/1998, rede, procedimento indicado, declaração médica, evolução clínica, pedido/protocolo e negativa (inclusive prova alternativa se carta indisponível). Distinguir carência, CPT, ausência de cobertura, rede e discussão de rol.

2. Base correta: art. 12, V, c da Lei 9.656 fixa prazo máximo de 24 horas para carência em urgência/emergência; art. 35-C define emergência por risco imediato de vida ou lesões irreparáveis, caracterizado pelo médico, e urgência decorrente de acidentes pessoais ou complicações gestacionais. Não inverter essas definições nem exigir risco de morte em toda hipótese. Súmula 597/STJ considera abusiva carência superior ao máximo de 24 horas contado da contratação nessas situações. Não chamar isso de carência zero nem de cobertura ilimitada de qualquer procedimento/segmentação.

3. RN 566/2022 sucedeu RN 259/2011 em garantia de atendimento, não cria as definições legais nem uma internação mínima universal de 24 horas. Conferir atualizações e segmentação/CONSU 13, confrontando limitações com jurisprudência aplicável. Súmula 302/STJ veda limitação temporal da internação coberta; analisar precedentes que afastam limite de 12 horas em urgência/emergência. Não reproduzir 12 horas como teto automaticamente válido nem impor cobertura hospitalar de plano meramente ambulatorial sem análise própria.

4. Doença preexistente: examinar art. 11, declaração, exames, conhecimento, prova de má-fé e regime de CPT quando relevante. Não inventar art. 6º,§3º como vedação absoluta de exclusão. Carência, CPT e fraude não são sinônimos; conferir norma e precedente específico. Se discussão for rol, requer análise separada da legislação e critérios constitucionais atuais, sem pressupor que prescrição médica resolve todo requisito.

5. Tutela: art. 300 CPC, com probabilidade documental e perigo concreto. Pedir autorização/custeio de procedimento identificado e prazo clinicamente justificável. Astreintes conforme necessidade, adequação e proporcionalidade (arts.536-537), sem pressão financeira indiscriminada. Não pedir busca e apreensão de carteirinha como atalho para guia nem garantir decisão em 4/12/24 horas.

6. Mérito: obrigação delimitada, confirmação da tutela se deferida; despesas comprovadas com análise de cobertura, rede, urgência e nexo; danos morais conforme gravidade e repercussão demonstrada, sem automática equivalência entre recusa e indenização. CDC quando aplicável, ressalvada autogestão (Súmula 608). Valor da causa considera pedidos cumulados; escolher JEC ou comum conforme competência, valor e prova, não apenas dano moral isolado.

7. Entrega: qualificação, cronologia, fundamentos oficiais atuais, prova da negativa/risco, pedidos proporcionais e documentos. Dados ausentes ficam marcados, não inventados. Informação médica deve ter circulação restrita ao necessário. Reclamação ANS pode ser paralela, sem garantir desfecho ou substituir medida urgente. Revisão profissional antes do protocolo.

## Dicas

• Identifique a hora/data de contratação e do evento para verificar24 horas.
• Relatório médico demonstra o quadro e o perigo; não substitui análise contratual/jurídica.
• Guarde protocolos e provas disponíveis, sem aguardar indefinidamente carta formal em emergência.
• Não confundir carência com CPT ou segmentação.
• Multa e prazo devem ser proporcionais à obrigação e ao risco.
• Sem promessa de liminar, indenização ou cobertura universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100049 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
