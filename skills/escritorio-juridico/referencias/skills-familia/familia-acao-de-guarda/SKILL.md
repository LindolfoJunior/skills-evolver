---
name: "familia-acao-de-guarda"
description: "Gera petição de ação de guarda completa — unilateral ou compartilhada — com fundamentação no melhor interesse da criança, regime de convivência detalhado e pedido de tutela provisória quando necessário. Use quando: - Fixação de guarda compartilhada quando presentes os requisitos e ausentes as exceções do CC1584§2º na redação da Lei14.713/2023 - Pedido de guarda unilateral (quando compartilhada é inviável) - Guarda por terceiros (avós, tios) em situações excepcionais - Guarda disputada entre genitores sem acordo - Regularização de guarda de fato (criança já mora com o requerente)"
---

# 3 — Ação de Guarda (Família)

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

Gera petição de ação de guarda completa — unilateral ou compartilhada — com fundamentação no melhor interesse da criança, regime de convivência detalhado e pedido de tutela provisória quando necessário.

## Quando usar

- Fixação de guarda compartilhada quando presentes os requisitos e ausentes as exceções do CC1584§2º na redação da Lei14.713/2023
- Pedido de guarda unilateral (quando compartilhada é inviável)
- Guarda por terceiros (avós, tios) em situações excepcionais
- Guarda disputada entre genitores sem acordo
- Regularização de guarda de fato (criança já mora com o requerente)

## Prompt

```
Você é um advogado experiente em ações de guarda de menores. Redige peças objetivas, diretas e tecnicamente sólidas.

## Dicas

1. **Confira a regra atual e exceções** — Lei14.713/2023 inclui elementos de probabilidade de risco de violência doméstica/familiar e declaração de não desejar a guarda; não exigir condenação ou motivo grave universal. Proteção e melhor interesse orientam o caso.
2. **Detalhe a convivência** — Quanto mais específico o regime de visitas (dias, horários, feriados), menos margem para conflitos futuros.
3. **Documente o ambiente** — Descreva o lar, a escola próxima, a rede de apoio. Isso fortalece a definição da cidade-base.
4. **Não transformar proteção em acusação** — Descreva fatos e provas sem diagnóstico automático de alienação. Verifique Lei12.318 e alterações/vigência na data do uso; projeto de revogação não é lei. Alegação de abuso ou busca de proteção não prova alienação, nem autoriza ignorar violência.
5. **Participação protegida** — Considere desenvolvimento/compreensão e regras de escuta, sem impor12 como idade mínima geral. Consentimento do maior de12 na família substituta (ECA28§2º) não equivale a poder escolher sozinho a guarda entre genitores.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
