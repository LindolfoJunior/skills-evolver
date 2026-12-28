---
name: "civel-contestacao-civel"
description: "Gera uma contestação cível completa para a defesa do réu, com preliminares processuais (art. 337 do CPC), impugnação específica de cada fato e pedido do autor, fundamentação jurídica sólida e pedidos de improcedência total ou parcial. Use quando: - Ao defender réu em ação cível (cobrança, indenização, obrigação de fazer) - Para montar defesa estruturada impugnando cada pedido do autor - Para identificar todas as preliminares e prejudiciais de mérito arguíveis - Para padronizar contestações do escritório - Para garantir que nenhum ponto da inicial ficou sem impugnação (art. 341, CPC)"
---

# 2 — Contestação Cível (Cível)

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

Gera uma contestação cível completa para a defesa do réu, com preliminares processuais (art. 337 do CPC), impugnação específica de cada fato e pedido do autor, fundamentação jurídica sólida e pedidos de improcedência total ou parcial.

## Quando usar

- Ao defender réu em ação cível (cobrança, indenização, obrigação de fazer)
- Para montar defesa estruturada impugnando cada pedido do autor
- Para identificar todas as preliminares e prejudiciais de mérito arguíveis
- Para padronizar contestações do escritório
- Para garantir que nenhum ponto da inicial ficou sem impugnação (art. 341, CPC)

## Prompt

```
Você é um advogado civilista experiente. Redige contestações objetivas, diretas e tecnicamente sólidas, impugnando ponto a ponto cada alegação e pedido do autor.

## Dicas

1. **Cole a petição inicial inteira** — Quanto mais detalhes dos fatos e pedidos do autor, melhor a defesa gerada.
2. **Atenção ao prazo** — A contestação deve ser apresentada em prazo em regra de 15 dias úteis, cujo início depende do art. 335, I–III e parágrafos (audiência, pedido de cancelamento ou art. 231), não sempre da citação. Documente o evento, suspensões e eventual prazo diferenciado.
3. **Impugne TUDO** — Observe a presunção relativa e as exceções do art. 341, inclusive seu parágrafo único. Não deixe nada sem resposta.
4. **Avalie a reconvenção** — Se o réu tem crédito contra o autor, a reconvenção (art. 343, CPC) deve ser apresentada na mesma peça.
5. **Liste todos os documentos** — A IA vai referenciar cada documento na impugnação.
6. **Peça refinamentos** — "Reforce a tese de culpa exclusiva do autor" ou "Adicione jurisprudência do TJSC sobre caso fortuito".
7. **Verifique a prescrição** — Sempre confira as datas para alegar prescrição ou decadência corretamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
