---
name: "familia-acao-de-alimentos"
description: "Gera petição de ação de alimentos completa — fixação, revisão ou exoneração — com fundamentação no binômio necessidade/possibilidade, cálculo estimado e pedido de alimentos provisórios, nos termos da Lei 5.478/68 e do Código Civil. Use quando: - Fixação inicial de alimentos (filhos menores, ex-cônjuge, pais idosos) - Revisão de alimentos (majoração ou redução por mudança de circunstâncias) - Exoneração de alimentos (filho maior, mudança de situação) - Pedido de alimentos provisórios/liminares (urgência alimentar) - Inadimplemento: apenas identificar necessidade de peça executiva própria, sem confundir fixação/revisão/exoneração com execução ou prisão civil"
---

# 2 — Ação de Alimentos (Família)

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

Gera petição de ação de alimentos completa — fixação, revisão ou exoneração — com fundamentação no binômio necessidade/possibilidade, cálculo estimado e pedido de alimentos provisórios, nos termos da Lei 5.478/68 e do Código Civil.

## Quando usar

- Fixação inicial de alimentos (filhos menores, ex-cônjuge, pais idosos)
- Revisão de alimentos (majoração ou redução por mudança de circunstâncias)
- Exoneração de alimentos (filho maior, mudança de situação)
- Pedido de alimentos provisórios/liminares (urgência alimentar)
- Inadimplemento: apenas identificar necessidade de peça executiva própria, sem confundir fixação/revisão/exoneração com execução ou prisão civil

## Prompt

```
Você é um advogado experiente em ações de alimentos. Redige peças objetivas, diretas e tecnicamente sólidas.

## Dicas

1. **Detalhe as despesas** — Quanto mais específica a planilha de gastos, mais forte o pedido. Inclua valores reais e recibos disponíveis.
2. **Apure capacidade com prova lícita** — Sinais exteriores são indícios contextualizados, não autorização para presumir fraude, afastar renda declarada automaticamente ou acessar contas protegidas sem fundamento e decisão competente.
3. **Diferencie a tutela** — No rito especial, confira arts2/4Lei5478 e dispensa expressa; em redução/exoneração, examine CPC300. Não há concessão automática prometida nem interrupção unilateral da pensão.
4. **Necessidade não equivale a qualquer valor** — A presunção dos filhos menores não dispensa individualizar a quantia, despesas disponíveis e capacidade contributiva. Maioridade não exonera automaticamente (S358STJ); conferir necessidade e contraditório.
5. **Revisão exige fundamento concreto** — Identifique alteração relevante comprovável de necessidades ou possibilidades e o título vigente. Inflação não produz majoração automática: distinguir reajuste já previsto de revisão judicial e evitar duplicidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
