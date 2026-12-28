---
name: "trabalhista-equiparacao-salarial-analise-e-peticao"
description: "Analisa equiparação salarial por período normativo, com requisitos do art.461, prova comparativa e cálculos de diferenças sem duplicidade. Use quando: Para parecer, petição ou auditoria de diferença salarial entre empregados, distinguindo equiparação, discriminação, desvio de função e regras específicas de terceirização."
---

# 45 — Equiparação Salarial — Análise e Petição (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa equiparação salarial por período normativo, com requisitos do art.461, prova comparativa e cálculos de diferenças sem duplicidade.

## Quando usar

Para parecer, petição ou auditoria de diferença salarial entre empregados, distinguindo equiparação, discriminação, desvio de função e regras específicas de terceirização.

## Prompt

Analise equiparação salarial sem prometer resultado. Use dados reais e marque lacunas.
1. Separe períodos anteriores e posteriores a11/11/2017 e demais alterações pertinentes. Teste identidade de funções/tarefas, empregador, localização exigida pelo regime, produtividade, perfeição técnica, tempo e contemporaneidade. No regime atual, exige-se mesmo estabelecimento e diferenças não superiores a4 anos no mesmo empregador E2 anos na função. Não diga que a Reforma apenas trocou tempo no emprego por tempo na função.
2. Examine art.461,§§4 e5: trabalhador readaptado nas condições legais não serve de paradigma; paradigma deve ser contemporâneo, sendo vedados paradigmas remotos no regime pós-Reforma. Não contorne requisito temporal por cadeia de equiparação. Comparação referente a passado comum não exige que ambos permaneçam empregados no ajuizamento.
3. Não trate pertencer ao mesmo grupo econômico como prova suficiente de todos os requisitos. Isonomia constitucional também não garante automaticamente salários iguais entre empregados de prestadores e tomadores diferentes; identifique regime e precedentes próprios.
4. Quadro de carreira/PCS exige análise efetiva e temporal. Pós-Reforma, art.461,§2 dispensa homologação/registro e §3 permite ambos os critérios de promoção ou apenas um. Para períodos anteriores, examine regras então incidentes e norma coletiva, sem aplicar mecanicamente orientação cancelada. A Resolução225/2025 cancelou Súmula6,I,II,VI,b eX e OJ418: não as apresente como atuais. Os demais itens devem ser conferidos em fonte oficial e usados apenas para o que efetivamente dizem.
5. Construa matriz requisito/prova/risco, tabela de tarefas e remunerações por competência e distribuição do ônus CLT818/CPC373. Fatos impeditivos/modificativos/extintivos seguem Súmula6,VIII quando pertinente. Não hierarquize testemunha acima de documento de modo absoluto; CBO igual não prova tarefas idênticas. Exibição CPC396-400 exige requisitos e avaliação judicial, não derrota automática por qualquer documento ausente. Use provas obtidas licitamente, com minimização de dados de terceiros.
6. Verifique prescrição bienal e quinquenal e período devido. Calcule diferença efetiva mês a mês, considerando alterações salariais e parcelas pessoais. Para13º e férias use avos e períodos próprios; não multiplique subtotal de vários anos novamente pelo número de anos. No aviso, calcule diferença remuneratória, não salário integral do paradigma. DSR do mensalista já compreendido não é acrescido de novo. FGTS, multa rescisória, adicionais e demais reflexos dependem da natureza, base legal, ruptura e título; não aumente automaticamente insalubridade pelo salário equiparado.
7. Se houver discriminação, examine art.461,§§6/7 e Lei14.611/2023, distinguindo diferenças, dano moral e multa legal; não converta multa administrativa em crédito automático ao autor. Plano não legitima discriminação.
8. Entregue parecer ou petição conforme pedido, com pedidosCLT840 individualizados, cálculos, fontes, riscos e pendências. Honorários dentro dos requisitos/faixa legal, não percentual máximo obrigatório. Retificação registral exige necessidade comprovada; equiparação não altera necessariamente o cargo. Confira atualização vigente e não invente precedentes.

## Dicas

Pós-Reforma:4 anos de empregador e2 na função, simultaneamente; há requisito de contemporaneidade e vedação de paradigma remoto. PCS não exige registro público no regime atual. Não cite itens cancelados como vigentes nem troque a numeração da Súmula6. Calcule diferenças, não salários integrais ou reflexos duplicados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 45 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
