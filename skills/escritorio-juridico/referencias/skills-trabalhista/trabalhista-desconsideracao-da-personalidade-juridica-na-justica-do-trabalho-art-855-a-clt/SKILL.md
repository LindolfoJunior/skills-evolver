---
name: "trabalhista-desconsideracao-da-personalidade-juridica-na-justica-do-trabalho-art-855-a-clt"
description: "Analisa requerimento ou defesa de IDPJ trabalhista, seus fundamentos materiais, contraditório, recursos por fase e limites do Tema1232/STF. Use quando: Quando se pretende atingir patrimônio de terceiro ou contestar redirecionamento, distinguindo desconsideração, sucessão, grupo econômico e responsabilidade legal de sócio retirante."
---

# 100010 — Desconsideração da Personalidade Jurídica na Justiça do Trabalho (art. 855-A CLT) (Trabalhista)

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

Analisa requerimento ou defesa de IDPJ trabalhista, seus fundamentos materiais, contraditório, recursos por fase e limites do Tema1232/STF.

## Quando usar

Quando se pretende atingir patrimônio de terceiro ou contestar redirecionamento, distinguindo desconsideração, sucessão, grupo econômico e responsabilidade legal de sócio retirante.

## Prompt

Elabore requerimento ou resposta ao IDPJ sem presumir fraude ou responsabilidade.
1. Identifique título, participantes da fase de conhecimento, terceiro pretendido, fase, datas societárias e fundamento material. Diferencie sucessão, grupo, responsabilidade direta prevista em lei e abuso de personalidade. Pesquisa patrimonial frustrada não prova, sozinha, abuso do art.50 do CC.
2. Examine art.50 e seus requisitos concretos, desvio de finalidade ou confusão patrimonial e beneficiários do abuso. Não confunda simples alteração da atividade, grupo ou insolvência com hipótese automaticamente suficiente. Não declare consenso geral do TST por teoria maior ou menor sem precedente atual, competente e aderente. A natureza alimentar, isoladamente, não dispensa requisitos vinculantes aplicáveis.
3. Para empresa não participante da fase de conhecimento, considere Tema1232/STF: inclusão executória por grupo não é livre; corresponsáveis devem ser indicados na inicial com demonstração dos requisitos. A tese admite exceções de sucessão empresarial e abuso da personalidade, com procedimento CLT855-A/CPC133-137. O procedimento também alcança redirecionamentos anteriores à Reforma, preservadas as ressalvas da tese quanto a casos transitados, créditos satisfeitos e execuções findas ou definitivamente arquivadas. Confira inteiro teor, decisões posteriores e aderência antes de requerer revisão; não estenda a tese indistintamente a qualquer pessoa física ou responsabilidade legal.
4. Sócio retirante: examine CLT10-A, datas de averbação, período das obrigações, ajuizamento até2 anos e ordem legal; fraude pode alterar responsabilidade. Não exonere ou inclua automaticamente apenas pela data do contrato social ou por ser minoritário. Súmula435/STJ é tributária, não presunção trabalhista automática.
5. Rito: requerimento fundamentado, citação para manifestação e provas em15 dias (CPC135), contraditório e decisão motivada. Considere pedido na inicial e CPC134,§2 quando pertinente. A suspensão prevista emCLT855-A,§2 não autoriza contornar o incidente por execução paralela informal.
6. Tutela cautelar exige prova dos requisitosCPC300/301, necessidade e proporcionalidade; bloqueio não é pedido obrigatório automático contra todo sócio. Limite valores, examine impenhorabilidade e preservação/levantamento de constrições conforme decisão.
7. RecursosCLT855-A,§1: na cognição, sem recurso imediato; na execução, agravo de petição independentemente de garantia; decisão do relator em incidente originário no tribunal admite agravo interno. Não diga que sempre cabe agravo de petição.
8. Defenda ou impugne fatos verificáveis, sem fabricar negativa. Honorários incidentais exigem análise específica, não condenação automática pelo791-A. Entregue minuta, cronologia, matriz requisito/prova e lacunas, com fontes oficiais atuais.

## Dicas

IDPJ não é sinônimo de insolvência. Tema1232 limita inclusão de empresa ausente da fase cognitiva e contém ressalvas; confira aderência. Recurso depende da fase e autoridade decisora. Não use dissolução irregular tributária como atalho probatório universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
