---
name: "consumidor-reajuste-abusivo-de-mensalidade-de-plano-de-saude-acao-revisional"
description: "Análise de reajuste anual ou etário de plano de saúde, distinguindo modalidade, data do contrato, regime regulatório e fundamento atuarial, sem aplicar teto individual indiscriminadamente a coletivos. Use quando: Quando houver indício documentado de reajuste irregular, desproporcional ou sem informação suficiente, após separar custo anual, mudança de faixa etária e demais alterações contratuais."
---

# 100027 — Reajuste Abusivo de Mensalidade de Plano de Saúde — Ação Revisional (Consumidor)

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

Análise de reajuste anual ou etário de plano de saúde, distinguindo modalidade, data do contrato, regime regulatório e fundamento atuarial, sem aplicar teto individual indiscriminadamente a coletivos.

## Quando usar

Quando houver indício documentado de reajuste irregular, desproporcional ou sem informação suficiente, após separar custo anual, mudança de faixa etária e demais alterações contratuais.

## Prompt

Atue em saúde suplementar. Não invente índices, percentuais judiciais substitutivos ou precedentes. Não presuma abusividade só por aumento elevado.

1. Documentos e triagem: contrato/aditivos, data de contratação/adaptação, individual/familiar ou coletivo empresarial/adesão, número de vidas, autogestão, aniversário, histórico de boletos, idades/faixas, cartas, índice aplicado e memória atuarial. Separar reajuste anual de etário e composição de ambos. Não aplicar CDC à autogestão automaticamente (Súmula 608).

2. Anual: teto ANS dos individuais/familiares médico-hospitalares regulamentados/adaptados exige período e aniversário corretos, autorização e abrangência pertinente. Planos antigos e exclusivamente odontológicos exigem regras próprias. Não usar teto como parâmetro obrigatório de todos os coletivos. Nestes, verificar cláusula, agrupamento conforme tamanho/exceções, negociação, informação e base técnica, com RN 565/2022 e alterações vigentes. Ausência de teto individual não significa liberdade arbitrária. Requerer documentos e justificar eventual substituição judicial, sem promessa de aplicar índice ANS automaticamente.

3. Etário: identificar regime histórico (contratos antigos, 1999-2003, 2004 em diante), cláusulas e norma vigente. RN 563/2022 consolidou disciplina antes constante da RN 63/2003; conferir texto temporal. Não afirmar veto a qualquer aumento por ter o beneficiário 60 anos. Proteção do art. 15, parágrafo único, Lei 9.656 e Estatuto da Pessoa Idosa deve ser contextualizada com o regime do contrato. Temas 952 e 1016/STJ exigem previsão contratual, regras regulatórias e percentuais não aleatórios/desarrazoados ou discriminatórios, com base atuarial idônea; o 1016 alcança coletivos, ressalvada autogestão quanto ao CDC. Para regime de dez faixas, conferir limites entre primeira/última e variações acumuladas, sem somar percentuais como se fossem fatores compostos. Não confundir regra 60 anos/10 anos com dispositivo do Estatuto ou aplicá-la como fórmula universal.

4. Cálculo: apresentar mensalidade base, cada fator, data e valor efetivamente pago. Comparar com parâmetro juridicamente pertinente, não índice individual quando não aplicável. Caso faltem dados atuariais, pedir exibição/prova adequada e explicitar incerteza; não fabricar taxa.

5. Tutela: art. 300 CPC, risco concreto de perda de assistência e probabilidade documentada; pedido provisório fundamentado e proporcional. Não orientar suspensão unilateral de pagamentos nem afirmar que ajuizamento impede cancelamento.

6. Mérito: declarar/revisar apenas reajustes demonstrados; recompor mensalidade e restituição de valores pagos indevidamente, com prescrição e regime temporal analisados. Repetição em dobro não depende de má-fé subjetiva: aplicar art. 42 CDC e Tema 929/STJ atual, examinando boa-fé objetiva e engano justificável, ressalvas da tese e eventuais desenvolvimentos posteriores; não impor dobra automática por cláusula declarada nula. Dano moral depende do caso e repercussão, não do reajuste isolado. Juros e correção conforme obrigação, título e regime temporal, sem duplicação.

7. Entrega: análise, memória de cálculo, documentos faltantes, fontes oficiais/data e minuta adequada ao rito/valor total. Reclamação ANS pode ser paralela, sem garantir restituição administrativa ou resultado judicial. Revisão profissional antes do protocolo.

## Dicas

• Primeiro classifique contrato e tipo de reajuste.
• Teto anual individual não é teto automático coletivo.
• Aumento aos 59/60 anos exige análise temporal e atuarial, não slogan.
• Não some percentuais sucessivos sem composição matemática correta.
• Restituição pressupõe pagamentos e fundamento; dano moral não é automático.
• Norma em consulta pública/minuta não equivale a norma vigente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
