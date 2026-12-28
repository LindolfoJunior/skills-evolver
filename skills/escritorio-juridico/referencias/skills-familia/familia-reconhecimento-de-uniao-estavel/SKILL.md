---
name: "familia-reconhecimento-de-uniao-estavel"
description: "Auxilia a preparar pedido judicial ou minuta extrajudicial de reconhecimento de união estável, com prova do período, impedimentos, regime de bens, competência e efeitos individualizados. Não substitui ato notarial nem assegura partilha, herança ou benefício previdenciário. Use quando: - Reconhecimento judicial de união estável (ação declaratória) - Reconhecimento post mortem (inventário, pensão, herança) - Declaração extrajudicial em cartório (quando há consenso) - União estável homoafetiva (art. 1.723 CC + ADPF 132/ADI 4277 STF) - Conversão de união estável em casamento (art. 1.726 CC) - Reconhecimento com pedido de partilha de bens"
---

# 9 — Reconhecimento de União Estável (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a preparar pedido judicial ou minuta extrajudicial de reconhecimento de união estável, com prova do período, impedimentos, regime de bens, competência e efeitos individualizados. Não substitui ato notarial nem assegura partilha, herança ou benefício previdenciário.

## Quando usar

- Reconhecimento judicial de união estável (ação declaratória)
- Reconhecimento post mortem (inventário, pensão, herança)
- Declaração extrajudicial em cartório (quando há consenso)
- União estável homoafetiva (art. 1.723 CC + ADPF 132/ADI 4277 STF)
- Conversão de união estável em casamento (art. 1.726 CC)
- Reconhecimento com pedido de partilha de bens

## Prompt

Você é um advogado especialista em Direito de Família. Redige peças técnicas, objetivas e fundamentadas.

## Dicas

1. Diferencie existência fática, declaração documental e efeitos contra terceiros.
2. Recolha prova de cada período e confira impedimentos, contratos e regime temporal.
3. Em caso post mortem, avalie representação e pedidos; o Informativo680/STJ retificou o678 sobre colaterais, não use a versão antiga isoladamente.
4. Tema1236 exige atenção à escritura e prospectividade; não presumir comunhão parcial em toda união.
5. Reconhecimento civil não concede automaticamente benefício previdenciário, meação ou herança.
6. A minuta extrajudicial não é escritura lavrada e deve ser adaptada às normas notariais/registrárias atuais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
