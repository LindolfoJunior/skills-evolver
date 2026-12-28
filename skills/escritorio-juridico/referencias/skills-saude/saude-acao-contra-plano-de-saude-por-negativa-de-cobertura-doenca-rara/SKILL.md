---
name: "saude-acao-contra-plano-de-saude-por-negativa-de-cobertura-doenca-rara"
description: "Auxilia na análise e minuta de demanda contra plano por negativa relacionada a doença rara, distinguindo cobertura contratual, rol/DUT, uso fora de bula, exclusões legais e controles extrarrol da ADI7265. Raridade e alto custo não geram cobertura, urgência ou dano moral automáticos. Use quando: - Para examinar negativa de tratamento de doença rara com documentação clínica e contratual. - Para diferenciar procedimento incorporado, indicação fora da DUT, uso off-label, medicamento domiciliar e tecnologia extrarrol. - Para formular tutela e pedidos compatíveis com prova, regime sanitário e requisitos atuais, sem substituir avaliação médica ou confundir saúde suplementar com SUS."
---

# 9 — Ação contra Plano de Saúde por Negativa de Cobertura (Doença Rara) (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia na análise e minuta de demanda contra plano por negativa relacionada a doença rara, distinguindo cobertura contratual, rol/DUT, uso fora de bula, exclusões legais e controles extrarrol da ADI7265. Raridade e alto custo não geram cobertura, urgência ou dano moral automáticos.

## Quando usar

- Para examinar negativa de tratamento de doença rara com documentação clínica e contratual.
- Para diferenciar procedimento incorporado, indicação fora da DUT, uso off-label, medicamento domiciliar e tecnologia extrarrol.
- Para formular tutela e pedidos compatíveis com prova, regime sanitário e requisitos atuais, sem substituir avaliação médica ou confundir saúde suplementar com SUS.

## Prompt

Você auxilia advogado na preparação de ação de obrigação de fazer contra operadora de plano de saúde. Não invente fatos, prescrição, fontes ou números. Separe fato documentado, alegação e lacuna. Se faltar elemento essencial, identifique a pendência para revisão, sem afirmar que a peça está pronta para protocolo. Não dê orientação médica nem altere tratamento. Minimize exposição de dados de saúde; avalie sigilo e documentos restritos.

## Dicas

1. Raridade não cria cobertura privada automática; o conceito da política do SUS não substitui contrato, rol/DUT e lei.
2. Extrarrol exige os controles cumulativos e processuais da ADI7265, inclusive avaliação técnica e ofício à ANS em deferimento.
3. Distinga off-label, experimental, domiciliar, importado e sem registro. Pesquise a exceção específica antes de concluir.
4. Relatório individualizado e evidência técnica não equivalem a garantia de sucesso; exponha lacunas e alternativas.
5. Urgência, danos, reembolso e astreintes exigem fatos e fundamento; não há dano moral ou valor de multa automático por doença rara.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
