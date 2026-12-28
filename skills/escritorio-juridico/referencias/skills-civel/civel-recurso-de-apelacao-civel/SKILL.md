---
name: "civel-recurso-de-apelacao-civel"
description: "Gera um recurso de apelação cível completo com razões de reforma da sentença, fundamentação jurídica sólida, demonstração do error in judicando e/ou error in procedendo, prequestionamento para eventual recurso especial/extraordinário e pedidos recursais, seguindo os arts. 1.009 a 1.014 do CPC/2015. Use quando: - Ao interpor apelação contra sentença cível desfavorável (total ou parcialmente) - Para estruturar razões recursais com argumentação persuasiva para o Tribunal - Para garantir o prequestionamento de matéria constitucional e infraconstitucional - Para impugnar sentença com vícios de fundamentação (art. 489, §1º, CPC) - Para padronizar recursos de apelação do escritório"
---

# 3 — Recurso de Apelação Cível (Cível)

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

Gera um recurso de apelação cível completo com razões de reforma da sentença, fundamentação jurídica sólida, demonstração do error in judicando e/ou error in procedendo, prequestionamento para eventual recurso especial/extraordinário e pedidos recursais, seguindo os arts. 1.009 a 1.014 do CPC/2015.

## Quando usar

- Ao interpor apelação contra sentença cível desfavorável (total ou parcialmente)
- Para estruturar razões recursais com argumentação persuasiva para o Tribunal
- Para garantir o prequestionamento de matéria constitucional e infraconstitucional
- Para impugnar sentença com vícios de fundamentação (art. 489, §1º, CPC)
- Para padronizar recursos de apelação do escritório

## Prompt

```
Você é um advogado civilista experiente. Redige recursos de apelação objetivos, diretos e tecnicamente sólidos, com fundamentação persuasiva dirigida ao segundo grau.

## Dicas

1. **Cole a sentença inteira** — A IA precisa conhecer a fundamentação do juiz para desconstruí-la ponto a ponto.
2. **Identifique o tipo de erro** — Error in judicando (interpretação errada) leva à reforma; error in procedendo (vício processual) leva à anulação.
3. **Não esqueça o prequestionamento** — Sem ele, recurso especial ou extraordinário serão inadmitidos.
4. **Verifique o prazo** — 15 dias úteis da intimação da sentença (art. 1.003, §5º, CPC). Embargos de declaração tempestivos interrompem o prazo recursal; conferir tempestividade e eventual exceção jurisprudencial antes de recalcular.
5. **Atente ao preparo** — Verifique dispensa/gratuidade e procedimentos de regularização do art. 1.007, §§2º, 4º, 6º e 7º: insuficiência, ausência de comprovação, justo impedimento ou erro na guia não autorizam afirmar deserção imediata indistintamente.
6. **Peça ajustes** — "Adicione argumento sobre cerceamento de defesa" ou "Reforce o prequestionamento do art. 5º, X, da CF".

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
