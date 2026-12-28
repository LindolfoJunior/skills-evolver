---
name: "consumidor-contestacao-em-acao-consumerista"
description: "Redige uma contestação completa para defesa do fornecedor em ação consumerista, com preliminares processuais, excludentes de responsabilidade (art. 12, §3º e art. 14, §3º do CDC), impugnação de danos e pedidos, fundamentação no CDC, CC e jurisprudência do STJ. Abrange vícios, defeitos, cobrança indevida e negativação. Use quando: - Para defender empresa/fornecedor em ação de consumidor - Para alegar excludentes de responsabilidade (culpa exclusiva do consumidor, inexistência de defeito, etc.) - Para impugnar pedidos de dano moral excessivos - Para contestar pedidos de restituição em dobro (demonstrar engano justificável) - Para defender em ação de negativação (comprovar débito legítimo) - Para defesa em Juizados Especiais Cíveis ou Varas Cíveis"
---

# 2 — Contestação em Ação Consumerista (Consumidor)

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

Redige uma contestação completa para defesa do fornecedor em ação consumerista, com preliminares processuais, excludentes de responsabilidade (art. 12, §3º e art. 14, §3º do CDC), impugnação de danos e pedidos, fundamentação no CDC, CC e jurisprudência do STJ. Abrange vícios, defeitos, cobrança indevida e negativação.

## Quando usar

- Para defender empresa/fornecedor em ação de consumidor
- Para alegar excludentes de responsabilidade (culpa exclusiva do consumidor, inexistência de defeito, etc.)
- Para impugnar pedidos de dano moral excessivos
- Para contestar pedidos de restituição em dobro (demonstrar engano justificável)
- Para defender em ação de negativação (comprovar débito legítimo)
- Para defesa em Juizados Especiais Cíveis ou Varas Cíveis

## Prompt

```
Você é um advogado consumerista experiente. Redige peças objetivas, diretas e tecnicamente sólidas.

## Dicas

1. Leia a inicial e documentos integralmente; responda a fatos e pedidos sem fabricar negações.
2. Laudo unilateral não é prova absoluta nem substitui exame de contraditório, nexo e regime de responsabilidade.
3. Tom conciliatório ou firme não altera fatos nem autoriza culpa exclusiva sem prova.
4. CDC26 exige analisar durabilidade, termo inicial inclusive vício oculto e causas obstativas; CDC27 apenas no recorte correspondente, demais pretensões com regime próprio.
5. Defesa subsidiária de redução exige fundamento concreto; não pressupor condenação inevitável nem tabelar dano moral.
6. Confira prazo/rito, honorários e intervenção de terceiros antes de protocolar; nunca presumir15dias universais ou sucumbência automática no JEC.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
