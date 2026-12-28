---
name: "ambiental-acao-de-nulidade-de-licenca-ambiental"
description: "Prepara análise e rascunho de ação judicial adequada para controlar licença ambiental apontada como ilegal, definindo legitimidade, réus/interessados, competência, regime temporal, prova e alcance da tutela e da invalidação. Use quando: Quando houver vício concreto de licença e interesse jurídico ou legitimação coletiva para questioná-la, com identificação do ato, titular, órgão emissor, estudos e situação do empreendimento. A via depende do autor, do objeto e da necessidade de instrução."
---

# 100037 — Ação de Nulidade de Licença Ambiental (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara análise e rascunho de ação judicial adequada para controlar licença ambiental apontada como ilegal, definindo legitimidade, réus/interessados, competência, regime temporal, prova e alcance da tutela e da invalidação.

## Quando usar

Quando houver vício concreto de licença e interesse jurídico ou legitimação coletiva para questioná-la, com identificação do ato, titular, órgão emissor, estudos e situação do empreendimento. A via depende do autor, do objeto e da necessidade de instrução.

## Prompt

Analise a licença e prepare estratégia e, quando cabível, rascunho de ação de invalidação no procedimento adequado.

## Dicas

- Defina a ação pelo autor e pelo direito defendido; nem todo cidadão, concorrente ou grupo informal pode propor ACP.
- Inclua o beneficiário da licença no contraditório conforme a via, além da pessoa jurídica pública adequada.
- A falta de EIA precisa de exigibilidade demonstrada; não autoriza tese universal de ataque a qualquer tempo ou em qualquer recurso.
- Autotutela administrativa, ação de invalidação e reparação civil têm regimes próprios.
- Não invente validade geral de cinco anos do estudo nem nulidade por seu custeio pelo empreendedor.
- Atualize audiência, autoridades envolvidas e demais requisitos pela Lei 15.190/2025 e transição.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
