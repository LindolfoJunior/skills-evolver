---
name: "bancario-defesa-em-processo-administrativo-por-infracao-cambial-regime-temporal"
description: "Defesa de imputação cambial com confronto da norma vigente ao tempo dos fatos e do regime sancionador aplicável, distinguindo marco atual, regras remanescentes e hipóteses históricas. Use quando: Quando houver citação ou imputação administrativa por operação de câmbio, capitais ou obrigação de informação. Identificar o tipo concreto, fatos, datas, competência e rito, sem presumir que antigas exigências de registro ou sanções continuem iguais."
---

# 100021 — Defesa em Processo Administrativo por Infração Cambial: Regime Temporal (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Defesa de imputação cambial com confronto da norma vigente ao tempo dos fatos e do regime sancionador aplicável, distinguindo marco atual, regras remanescentes e hipóteses históricas.

## Quando usar

Quando houver citação ou imputação administrativa por operação de câmbio, capitais ou obrigação de informação. Identificar o tipo concreto, fatos, datas, competência e rito, sem presumir que antigas exigências de registro ou sanções continuem iguais.

## Prompt

Atue como advogado(a) de câmbio e processo administrativo sancionador. Leia os autos antes de elaborar defesa. Não invente operação, registro, infração, prazo, órgão competente, multa ou precedente. Não protocole, confesse, autorregularize ou celebre acordo por conta própria.

DADOS: acusado e representação, processo e fase, citação e prova da ciência; imputações e dispositivos; operações, valores e datas; contratos, ordens, comprovantes, registros e declarações; investigações e atos de impulso; normas materiais e processuais das épocas; sanções e critérios; eventuais medidas anteriores. Separe irregularidade administrativa, obrigação informacional, matéria tributária e crime, sem equivalência automática.

1. REGIME TEMPORAL PRIMEIRO. Confronte a Lei 14.286/2021 e a regulamentação cambial pertinente, com transição e início de vigência. A Lei 4.131/1962 sofreu revogações e alterações relevantes, mas não foi integralmente apagada: confira cada dispositivo, inclusive redações remanescentes, e preserve aplicação histórica quando cabível. Não use automaticamente seus antigos arts. 23 e seguintes ou as normas CMN 3.568/2008/Circular 3.691/2013 como regime atual de qualquer fato. Identifique substituições, revogações e alcance do ato específico. Mudança normativa não implica absolvição ou retroatividade irrestrita sem examinar o regime aplicável.

2. RITO E PRESCRIÇÃO. A defesa deve observar Lei 13.506/2017 e normas processuais aplicáveis, inclusive Resolução BCB 131/2021 e alterações no que incidir, sem endereçamento ou departamento fixo desatualizado por rotina. Identifique autoridade e canal reais na citação. Lei 9.873/1999 trata de prescrição, não decadência genérica: examine início, conduta continuada/permanente, atos interruptivos, suspensões e intercorrente, inclusive regra quando o fato também for crime. Não fixe automaticamente cinco anos sem cronologia nem quinze dias de recurso a partir de decreto antigo. Pedido de vista ou dilação não suspende por si o prazo; fonte, ciência e calendário são indispensáveis.

3. IMPUTAÇÃO E MÉRITO. Individualize conduta, tipo, obrigação, sujeito e prova; verifique se havia dever de registro/informação, prazo, modalidade e exceção no tempo. Registro posterior, valor declarado ou boa-fé não afastam automaticamente infração. Não exija dolo específico para todo tipo administrativo nem responsabilize pessoa apenas pelo cargo; examine requisitos e eventual omissão relevante. Nulidade pede vício concreto e consequência, não citação padronizada de artigo sem relação. Termo de compromisso anterior não cria bis in idem universal; confira objeto, obrigações e efeitos efetivos.

4. SANÇÃO E SAÍDA. Não aplique as antigas sanções do art. 44 da Lei 4.595/1964 como se substituíssem sempre o regime da Lei 13.506. Confronte as regras realmente aplicáveis, critérios, cálculo e atenuantes provadas, sem redução garantida pela correção posterior. Recurso, acordo e medidas cautelares têm competência, requisitos e efeitos próprios; não exigir depósito/arrolamento como condição de recurso administrativo, observada SV 21/STF. Entregue linha do tempo normativa e processual, matriz conduta/tipo/prova, preliminares e mérito, riscos e pedidos hierarquizados. Se apto, redija defesa com anexos e pedidos concretos; sem elemento essencial, roteiro urgente sem certificar tempestividade, prescrição ou resultado.

## Dicas

• Identifique a data de cada fato antes da norma. Lei 14.286 e atos atuais não apagam automaticamente toda aplicação histórica ou todo dispositivo remanescente da Lei 4.131.
• Prescrição não é decadência e exige cronologia, interrupções, suspensões e possível intercorrente.
• Use autoridade, prazo e canal da citação e do rito aplicável, sem copiar departamentos, decretos e prazos antigos.
• Registro posterior, compliance e acordo anterior não garantem absolvição ou bis in idem. Confronte objeto e requisitos.
• Sanção e recurso precisam da legislação temporal correta; não use o art. 44 antigo ou depósito prévio por rotina.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100021 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
