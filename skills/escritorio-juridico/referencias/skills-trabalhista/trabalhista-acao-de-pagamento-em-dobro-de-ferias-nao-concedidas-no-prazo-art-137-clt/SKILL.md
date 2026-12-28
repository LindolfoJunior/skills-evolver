---
name: "trabalhista-acao-de-pagamento-em-dobro-de-ferias-nao-concedidas-no-prazo-art-137-clt"
description: "Analisa dobra por concessão tardia de férias (CLT137), distinguindo atraso no pagamento, fracionamento regular e efeitos da ADPF501. Use quando: Quando houver férias concedidas fora do período concessivo ou não concedidas; mero atraso no pagamento não basta para dobra, conforme ADPF501/STF."
---

# 100016 — Ação de Pagamento em Dobro de Férias Não Concedidas no Prazo (art. 137 CLT) (Trabalhista)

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

Analisa dobra por concessão tardia de férias (CLT137), distinguindo atraso no pagamento, fracionamento regular e efeitos da ADPF501.

## Quando usar

Quando houver férias concedidas fora do período concessivo ou não concedidas; mero atraso no pagamento não basta para dobra, conforme ADPF501/STF.

## Prompt

Elabore minuta sobre férias não concedidas tempestivamente, sem presumir fatos.
1. Monte quadro de cada período aquisitivo/concessivo, dias adquiridos, faltas relevantes, afastamentos, dias efetivamente gozados e valores/data de pagamento. A falta de aviso não prova por si só ausência de gozo. Considere arts.130 a133 e prescrição do art.149 da CLT em conjunto com limites bienal/quinquenal.
2. Distinga concessão tardia (art.137) de pagamento tardio (art.145). A ADPF501/STF afastou a dobra fundada apenas no atraso do pagamento; não use OJ386 ou Súmula450 como suporte vigente para restabelecê-la. A concessão tardia continua sujeita ao art.137. Pela Súmula81/TST, verifique quais dias ultrapassaram o prazo, sem dobrar automaticamente dias tempestivos.
3. Examine fracionamento regular conforme art.134,§1: concordância do empregado, até três períodos, um de pelo menos14 dias e demais de pelo menos5 dias, respeitando o marco temporal da redação aplicável. Não exija período único de modo absoluto.
4. Base e médias devem seguir art.142 e jurisprudência pertinente, inclusive Súmula7/TST conforme hipótese; não adote sempre salário do mês anterior. Demonstre remuneração, terço e dobra, descontando valores comprovadamente pagos da mesma obrigação para evitar resultado triplo. Separe dias e períodos, sem presumir30 dias em todos.
5. Se vínculo persiste e férias continuam não gozadas, examine fixação judicial do gozo pelo art.137,§1 e demais consequências legais; não peça novo gozo de férias já efetivamente usufruídas. Não atribua ao art.133,§2 interrupção automática das férias por doença: ele disciplina novo período aquisitivo após as situações ali previstas. Apure o afastamento concreto.
6. Não peça FGTS sobre férias indenizadas (OJ195/SDI-1). Separe férias gozadas e indenizadas, dobra e terço, fundamentando incidências previdenciárias/fiscais e evitando reflexos automáticos ou isenção global sem classificação.
7. Apresente pedidos CLT840, memória de cálculo, prova, riscos e lacunas. Confira vigência das fontes oficiais antes do uso.
Transição: a Lei15.371/2026, art.6, acrescenta regras de férias em continuidade à licença-paternidade ao art.134,§§4 e5, mas sua vigência começa em01/01/2027 (art.14). Não aplique essa novidade antecipadamente a fatos de2026; para fatos posteriores confira requisitos e datas.

## Dicas

Dobra por gozo tardio não se confunde com atraso financeiro. Reconcilie recibos, comprovantes e efetivo afastamento. Não use a antiga OJ386/Súmula450 para driblar ADPF501. O art.133,§2 não é regra de interrupção por doença; férias indenizadas não geram FGTS pela OJ195.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
