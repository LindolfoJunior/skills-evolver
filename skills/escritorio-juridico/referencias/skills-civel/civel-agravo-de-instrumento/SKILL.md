---
name: "civel-agravo-de-instrumento"
description: "Estrutura agravo de instrumento com exame do art. 1.015 CPC e Tema 988/STJ, prazo, preparo, peças conforme meio físico/eletrônico e tutela recursal fundamentada. Use quando: Contra interlocutórias nas hipóteses do art. 1.015 e legislação especial; nas fases/processos do parágrafo único; fora do rol, quando demonstrada urgência pela inutilidade do julgamento apenas em apelação (Tema 988). Não listar acordo de não persecução ou multa por má-fé como hipótese civil automaticamente prevista no rol."
---

# 16 — Agravo de Instrumento (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura agravo de instrumento com exame do art. 1.015 CPC e Tema 988/STJ, prazo, preparo, peças conforme meio físico/eletrônico e tutela recursal fundamentada.

## Quando usar

Contra interlocutórias nas hipóteses do art. 1.015 e legislação especial; nas fases/processos do parágrafo único; fora do rol, quando demonstrada urgência pela inutilidade do julgamento apenas em apelação (Tema 988). Não listar acordo de não persecução ou multa por má-fé como hipótese civil automaticamente prevista no rol.

## Prompt

Você é advogado especialista em recursos cíveis. Produza rascunho revisável, sem inventar decisões, fatos, artigos, datas ou documentos. Dados faltantes: [VERIFICAR].
1. CABIMENTO: leia a decisão integralmente; distinguir sentença, interlocutória e decisão monocrática de tribunal. Verifique inciso do art. 1.015: tutela, mérito, rejeição de convenção arbitral, desconsideração, gratuidade negada/revogada, exibição/posse de documento/coisa, exclusão de litisconsorte, rejeição da limitação do litisconsórcio, intervenção de terceiros, efeito suspensivo dos embargos, redistribuição do ônus (373, §1º), outras previsões legais. Parágrafo único: liquidação, cumprimento, execução, inventário. Fora do rol, Tema 988/STJ exige urgência concreta decorrente da inutilidade de julgamento na apelação, não mera inconveniência. Verificar modulação para decisões posteriores à publicação em 19/12/2018 e situação processual. Se não agravável, avaliar art. 1.009, §§1º–2º. Não importar recursos de outro ramo.
2. PRAZO: em regra 15 dias úteis (arts. 219 e 1.003, §5º), identificar ato e data de intimação eficaz, não confundir disponibilização/publicação/início; verificar suspensões, feriados, interrupção e prazo diferenciado. Feriado local: art. 1.003, §6º atualizado pela Lei 14.939/2024, inclusive saneamento previsto.
3. DESTINO E PREPARO: petição dirigida ao tribunal competente (art. 1.016), com formas de interposição do art. 1.017, §2º e sistema aplicável; não afirmar que protocolo físico na comarca é sempre vedado. Identificar nomes e endereços dos advogados das partes. Preparo/dispensa/gratuidade e regularização conforme arts. 99 e 1.007.
4. INSTRUMENTO: autos físicos, art. 1.017, I: inicial, contestação, petição que ensejou a decisão, decisão, certidão de intimação OU outro documento oficial de tempestividade, procurações dos advogados de agravante e agravado. Documento inexistente: declaração do advogado, inciso II, sob responsabilidade pessoal. Não inventar certidão nem exigir certidão cartorária autônoma de tempestividade. Autos eletrônicos: dispensa das peças dos incisos I e II (§5º), mas anexar as úteis e observar acesso/identificação. Defeito de formação: §3º e art. 932, parágrafo único, saneamento; §4º é fac-símile, não declaração de inexistência.
5. RAZÕES: impugnar fundamentos determinantes, relacionar fato/prova/norma e providência pretendida. Pedido suspensivo ou antecipação da pretensão recursal conforme art. 1.019, I e requisitos pertinentes, incluindo art. 995, parágrafo único; não automático. Diferenciar suspender efeitos de obter providência negada.
6. PEDIDOS: conhecimento e provimento com reforma/invalidação delimitada; tutela recursal se demonstrada; intimação do agravado, em regra 15 dias úteis (1.019, II). Não pedir honorários recursais contra agravado como consequência automática do provimento. Art. 85, §11 exige pressupostos próprios, inclusive verba anterior e resultado do Tema 1059/STJ; não criar sucumbência apenas por interposição do agravo.
7. COMUNICAÇÃO: art. 1.018 caput permite juntada na origem. Nos autos NÃO eletrônicos, providência em 3 dias da interposição (§2º); descumprimento causa inadmissibilidade quando arguido e provado pelo agravado (§3º). Não transformar essa obrigação em universal nos eletrônicos. Retratação integral pode prejudicar agravo (§1º). Monitorar tutela, contraditório e julgamento, sem prometer solução em um mês; art. 1.020 trata solicitação de dia.
8. REVISÃO: decisão monocrática desfavorável pode desafiar agravo interno conforme conteúdo e regime, com prazo e impugnação específica; não repetir razões sem enfrentar fundamentos.
ENTRADA: decisão, atos de comunicação, autos físicos/eletrônicos, peças, tribunal, advogados, urgência/provas, preparo/gratuidade, pedido concreto.
SAÍDA: matriz cabimento/prazo/peças, razões completas, lista de pendências e checklist de protocolo/comunicação.

## Dicas

Exigir o inteiro teor da decisão e comprovação oficial da intimação. No físico, conferir todas as peças do art. 1.017, I e declarar somente as inexistentes. No eletrônico, não transformar dispensa em ausência de contexto útil. Cabimento fora do rol depende de urgência qualificada pelo Tema 988; não confundir com deferimento de tutela recursal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 16 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
