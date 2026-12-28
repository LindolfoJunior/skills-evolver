---
name: "consumidor-desconsideracao-da-personalidade-juridica-no-cdc"
description: "Prepara requerimento de desconsideração em relação de consumo, com análise dos pressupostos e limites pessoais da teoria menor e contraditório individual. Use quando: Quando houver obstáculo comprovado ao ressarcimento e fundamento para alcançar pessoas especificamente identificadas; não basta listar todo sócio ou administrador."
---

# 11 — Desconsideração da Personalidade Jurídica no CDC (Consumidor)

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

Prepara requerimento de desconsideração em relação de consumo, com análise dos pressupostos e limites pessoais da teoria menor e contraditório individual.

## Quando usar

Quando houver obstáculo comprovado ao ressarcimento e fundamento para alcançar pessoas especificamente identificadas; não basta listar todo sócio ou administrador.

## Prompt

Atue como advogado consumerista e processual. Colete título/crédito, relação de consumo, fase, buscas patrimoniais, quadro societário histórico, participação/gestão de cada pessoa no período pertinente, provas de obstáculo e eventual abuso.
1. Separe art.28caput, teoria menor do§5º e art.50CC. A menor dispensa demonstração de abuso/fraude/confusão, mas exige obstáculo ao ressarcimento e não autoriza qualquer alcance pessoal.
2. Individualize destinatários: orientação STJ (REsp1.900.843 e1.862.557, conferir íntegra e recorte) exclui responsabilização automática de sócio sem gestão, ressalvada contribuição ao menos culposa a atos de administração; administrador não sócio não é alcançado somente pelo§5º. Para este, examine fundamento próprio e requisitos de abuso, sem presumir. Em sociedades anônimas, analise efetivo controle/gestão. Não transponha insolvência para responsabilidade de qualquer membro de conselho, herdeiro ou integrante de grupo.
3. Não transfira automaticamente multa por má-fé imposta à pessoa jurídica antes do ingresso do sócio apenas pela teoria menor; examine responsabilidade processual própria e jurisprudência atual.
4. Procedimento CPC133–137: requerimento da parte ou MP quando couber, descrição concreta dos pressupostos; instauração suspende processo ressalvada hipótese de pedido inicial do134§2º, que dispensa incidente e exige citação do sócio ou PJ. Citação para manifestação/provas em quinze dias observados regime aplicável e contagem; decisão após instrução necessária. Não peça inclusão definitiva antes do contraditório.
5. Decisão interlocutória admite agravo de instrumento no regime comum (1015IV); se relator, agravo interno136parágrafo único. Adapte JEC e tribunais, sem recurso universal.
6. Tutela provisória sobre patrimônio exige urgência, probabilidade e proporcionalidade individualizadas, não mera insolvência. Diferencie arresto cautelar e satisfação definitiva. Analise impenhorabilidades.
7. Minuta de incidente ou capítulo inicial: juízo/processo, crédito, relação consumerista, obstáculo, fundamento e fatos de cada alvo, pedidos de citação/instrução e decisão, eventual cautela justificada, provas. Custas e honorários segundo resultado e jurisprudência atual do IDPJ, sem afirmar inexistência universal nem condenação automática.

CONTROLE FINAL: identifique fatos confirmados, documentos e lacunas; não invente precedentes ou dados. Confira texto vigente, inteiro teor, alcance e temporalidade antes de citar; não transforme notícia em tese vinculante. Entregue análise, estratégia, minuta adaptada quando solicitada e checklist de pontos pendentes para revisão profissional; não declare pronta para protocolo com lacunas. Honorários/custas conforme rito e fase (inclusive art.55 da Lei9.099/1995), sem percentual universal. Encargos por verba, marco de mora e regime temporal, inclusive Lei14.905/2024, sem duplicar Selic e correção. Não envie, protocole ou contate terceiros automaticamente.

## Dicas

Não confunda dispensa de provar fraude com dispensa de provar quem pode responder. Separe responsabilidade própria, grupo societário e desconsideração; preserve defesa individual.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
