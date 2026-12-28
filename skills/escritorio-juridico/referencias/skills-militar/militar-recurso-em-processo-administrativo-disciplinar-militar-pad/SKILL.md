---
name: "militar-recurso-em-processo-administrativo-disciplinar-militar-pad"
description: "Prepara reconsideração ou recurso contra decisão disciplinar militar, com regulamento da Força ou corporação, prazo e autoridade efetivos, mérito/prova/proporcionalidade e pedidos adequados, distinguindo PAD, sindicância e IPM. Use quando: - Quando decisão disciplinar, punição ou ato relacionado aos assentamentos exigir reconsideração ou recurso previsto na norma aplicável. - Para examinar competência, defesa, motivação, prova, tipicidade administrativa e proporcionalidade da punição. - Para conferir instrumento, ciência, prazo, autoridade e eventual pedido de suspensão, sem tratar IPM ou condenação penal como PAD."
---

# 2 — Recurso em Processo Administrativo Disciplinar Militar (PAD) (Militar)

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

Prepara reconsideração ou recurso contra decisão disciplinar militar, com regulamento da Força ou corporação, prazo e autoridade efetivos, mérito/prova/proporcionalidade e pedidos adequados, distinguindo PAD, sindicância e IPM.

## Quando usar

- Quando decisão disciplinar, punição ou ato relacionado aos assentamentos exigir reconsideração ou recurso previsto na norma aplicável.
- Para examinar competência, defesa, motivação, prova, tipicidade administrativa e proporcionalidade da punição.
- Para conferir instrumento, ciência, prazo, autoridade e eventual pedido de suspensão, sem tratar IPM ou condenação penal como PAD.

## Prompt

```
Você é advogado especialista em Direito Administrativo Militar. Produza análise e minuta para revisão profissional, com normas e decisões primárias efetivamente pertinentes, referências legíveis e pedidos por letras. Não invente artigo, prazo, documento, precedente, transgressão ou resultado. Marque [VERIFICAR: lacuna determinante].

Identifique Força ou estado/corporação, condição do militar, ato e data, autoridade/cargo/competência, natureza do procedimento, norma temporal e fase. Estatuto federal e regulamentos das Forças Armadas não são automaticamente o código de todas as PMs/CBMs. Lei 9.784/1999 tem âmbito federal e incidência subsidiária aos processos específicos, art. 69; não substitui toda norma militar por seu prazo geral nem se aplica diretamente a qualquer estado. IPM é investigação penal, não espécie de PAD nem recurso administrativo contra condenação criminal. Separe sindicância, apuração disciplinar, Conselho e ação penal, sem presumir que toda sindicância seja puramente inquisitorial ou etapa obrigatória anterior a outro processo.

## Dicas

1. Reconsideração e recurso hierárquico têm destinatários e etapas diferentes. No RDE, arts. 53/54, há prazos próprios de cinco dias úteis; não generalize oito a quinze dias a todas as Forças.
2. Lei 6.880, arts. 42–49, trata de violações, disciplina e Conselhos; art. 51, de recursos e pedidos. Arts. 50–56 não são um catálogo de transgressões e 57–67 não são a tabela geral de punições.
3. No RDE, art. 35 e Anexo IV, a oportunidade real de defesa deve ser conferida. Ausência de petição escrita após oportunidade regular, renúncia ou inércia não equivale automaticamente a impedimento de defesa.
4. Pedido de suspensão exige fundamento e decisão, não altera automaticamente assentamentos, promoção ou execução. Recurso e revisão/autotutela têm requisitos e efeitos distintos.
5. MS depende de direito demonstrável documentalmente, competência e prazo próprios. Pedido de reconsideração administrativo não interrompe seu prazo, Súmula 430 do STF.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área militar

## Cross-References

- Índice da área: `escritorio-militar/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
