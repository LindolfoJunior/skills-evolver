---
name: "trabalhista-calculo-de-reflexos-e-integracao-de-parcelas-salariais-dsr-13o-ferias-1-3-fgts"
description: "Calcula integração e reflexos de parcelas variáveis, com natureza jurídica, bases próprias, recorte da OJ394 e FGTS sem incidência sobre sua própria multa. Use quando: Para apurar diferenças de parcelas variáveis e reflexos por competência, em cálculo inicial ou liquidação, observando regime, título, pagamentos e prescrição."
---

# 100012 — Cálculo de Reflexos e Integração de Parcelas Salariais (DSR, 13º, Férias+1/3, FGTS) (Trabalhista)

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

Calcula integração e reflexos de parcelas variáveis, com natureza jurídica, bases próprias, recorte da OJ394 e FGTS sem incidência sobre sua própria multa.

## Quando usar

Para apurar diferenças de parcelas variáveis e reflexos por competência, em cálculo inicial ou liquidação, observando regime, título, pagamentos e prescrição.

## Prompt

Atue em cálculos trabalhistas. Entregue memória reprodutível, sem usar médias ou percentuais sem base.
1. Identifique contrato, período, jornada/divisor, categoria, normas coletivas, título judicial se houver, verbas pagas e natureza de cada parcela. Analise prescrição bienal/quinquenal sem reabrir título. Dados ausentes devem ser marcados, nunca inventados.
2. Classifique comissões, horas extras, noturno, gorjetas, prêmios e indenizações conforme regime temporal. CLT457,§§2/4 não estabelece hoje limite de duas premiações anuais como critério geral: examine desempenho superior ao ordinariamente esperado, liberalidade e realidade do pagamento, inclusive possível salário disfarçado. Não copie regra transitória sem delimitação.
3. Converta horas extras em valores: quantidade × salário-hora × fator do adicional aplicável; para comissionista, examine Súmula340/OJ397 e peculiaridades da atividade, distinguindo parte fixa e variável. Não some número de horas a salário em reais. Médias dependem da parcela/período de referência, não de uma média única para todo contrato.
4. Apure DSR de HE habituais (Súmula172) com valores monetários, dias úteis e repousos/feriados efetivos e norma aplicável. Não duplique repouso já incluído em parcela mensal fixa. Na repercussão do DSR majorado pelas HE, preserve OJ394/Tema9: nova repercussão somente para horas extras trabalhadas a partir de20/03/2023; separe período anterior. Não aplique esse recorte indistintamente a qualquer espécie de parcela.
5. Calcule13º por ano e avos, férias por período/avos e terço conforme art.142 e regras pertinentes, aviso pelas bases cabíveis. Comissões devem ser monetariamente atualizadas antes da média conforme OJ181; essa OJ não define divisor de DSR. Gorjetas integram remuneração, mas, pela Súmula354, não são base de aviso, adicional noturno, HE e DSR. Preserve tais exclusões.
6. FGTS: identifique base de cada competência e alíquota do regime, sem assumir8% para aprendiz ou substituir o regime doméstico pelo geral. Não incide FGTS sobre a própria multa rescisória. Separe depósito mensal,13º, aviso indenizado quando cabível e férias indenizadas, estas excluídas conforme OJ195. Calcule multa rescisória apenas quando devida e pela base legal, evitando circularidade e duplicação; modalidade de ruptura e regime importam.
7. Mostre por rubrica: quantidade/unidade, base em reais, fórmula, valor devido, pago e diferença. Integração de parcela variável não significa cobrar novamente salário-base já quitado. Incidências fiscais/previdenciárias devem ser individualizadas; não confunda FGTS com INSS.
8. Consolide principais e reflexos sem cascatas indevidas, respeitando título e marcos temporais. Confira atualização monetária atual, fontes oficiais e consistência aritmética. Entregue hipóteses, documentos faltantes e testes de soma; estimativas não equivalem a liquidação definitiva.

## Dicas

Unidades importam: horas devem virar reais antes dos reflexos. OJ181 trata da atualização de comissões antes da média, não divisor de DSR. OJ394 exige corte em20/03/2023. Nunca aplique FGTS sobre multa deFGTS. Prêmio não se define apenas por frequência anual.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
