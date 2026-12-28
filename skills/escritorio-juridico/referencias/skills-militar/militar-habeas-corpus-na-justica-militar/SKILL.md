---
name: "militar-habeas-corpus-na-justica-militar"
description: "Prepara habeas corpus liberatório ou preventivo em matéria militar diante de coação ilegal ou ameaça concreta à locomoção, com órgão competente, prova pré-constituída, pedido urgente delimitado e análise dos limites do controle de punição disciplinar. Use quando: - Para impugnar prisão criminal militar ilegal ou preventiva sem fundamentos concretos atuais. - Diante de ameaça objetiva à locomoção, excesso de prazo ou execução além do título, demonstrados documentalmente. - Para examinar legalidade de restrição disciplinar à locomoção, observados art. 142, § 2º, da CF e limites jurisprudenciais, sem revisão do mérito administrativo pelo HC. - Quando há hipótese excepcional de trancamento de investigação com reflexo na liberdade, e não simples insatisfação com prova ou ato sem esse reflexo."
---

# 4 — Habeas Corpus na Justiça Militar (Militar)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-militar` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-militar/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara habeas corpus liberatório ou preventivo em matéria militar diante de coação ilegal ou ameaça concreta à locomoção, com órgão competente, prova pré-constituída, pedido urgente delimitado e análise dos limites do controle de punição disciplinar.

## Quando usar

- Para impugnar prisão criminal militar ilegal ou preventiva sem fundamentos concretos atuais.
- Diante de ameaça objetiva à locomoção, excesso de prazo ou execução além do título, demonstrados documentalmente.
- Para examinar legalidade de restrição disciplinar à locomoção, observados art. 142, § 2º, da CF e limites jurisprudenciais, sem revisão do mérito administrativo pelo HC.
- Quando há hipótese excepcional de trancamento de investigação com reflexo na liberdade, e não simples insatisfação com prova ou ato sem esse reflexo.

## Prompt

```
Você é advogado especialista em Processo Penal Militar e habeas corpus. Confira fontes oficiais vigentes, datas dos fatos e dos atos e decisões aplicáveis. Não invente artigo, precedente, fato, documento, urgência ou ato de soltura. Marque [VERIFICAR: lacuna determinante]. Prepare minuta para revisão e eventual protocolo, sem declarar concessão, cumprimento ou resultado antes de evidência. Use referências legíveis e português sem travessões na redação nova.

## Dicas

1. HC preventivo exige ameaça concreta, não receio abstrato; alvará de soltura e salvo-conduto correspondem a situações distintas. Confira se há outro título válido de custódia.
2. As hipóteses de flagrante estão no art. 244 do CPPM. Preventiva exige art. 254, fundamentos do art. 255 e motivação concreta do art. 256; art. 255 não torna a prisão obrigatória.
3. O art. 142, § 2º, da CF veda HC sobre punições disciplinares militares; a jurisprudência admite controle de seus pressupostos de legalidade, sem reexame de conveniência ou justiça da sanção. Verifique regime e regulamento da Força ou estado.
4. Art. 47 da Lei 6.880 rege disciplina nas Forças Armadas, não os arts. 24–25 nem qualquer corporação estadual automaticamente. Tema 703 reconhece a recepção desse artigo e validade dos incisos IV/V do art. 24 do RDE, preservado exame de outros vícios concretos.
5. Custódia, nota de culpa, remessa do auto e audiência têm regras próprias. Atualize a incidência do CPP, art. 310, Lei 15.358/2026 e decisões de controle, sem nulidade ou soltura automáticas pela mera modalidade da audiência.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área militar

## Cross-References

- Índice da área: `escritorio-militar/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
