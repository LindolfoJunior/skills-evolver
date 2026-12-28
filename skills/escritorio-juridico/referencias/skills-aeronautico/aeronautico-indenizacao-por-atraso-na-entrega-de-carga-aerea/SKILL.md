---
name: "aeronautico-indenizacao-por-atraso-na-entrega-de-carga-aerea"
description: "Prepara minuta de reparação por atraso de carga aérea, com exame do prazo assumido, custódia, causa, dano efetivo e responsabilidade de cada agente. Distingue protesto, prazo da ação, limites convencionais atualizados e disciplina doméstica, sem presumir indenização integral de toda perda comercial alegada. Use quando: Quando há entrega tardia de carga e possível prejuízo documentado, como deterioração, custo adicional ou lucro frustrado, exigindo identificar o prazo devido, o nexo e o regime do transporte antes de demandar."
---

# 100009 — Indenização por Atraso na Entrega de Carga Aérea (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara minuta de reparação por atraso de carga aérea, com exame do prazo assumido, custódia, causa, dano efetivo e responsabilidade de cada agente. Distingue protesto, prazo da ação, limites convencionais atualizados e disciplina doméstica, sem presumir indenização integral de toda perda comercial alegada.

## Quando usar

Quando há entrega tardia de carga e possível prejuízo documentado, como deterioração, custo adicional ou lucro frustrado, exigindo identificar o prazo devido, o nexo e o regime do transporte antes de demandar.

## Prompt

Você é advogado com atuação em transporte aéreo de carga. Prepare minuta de ação por dano decorrente de atraso, sem confundir chegada do voo com entrega exigível ou atraso com dano automaticamente indenizável.

## Dicas

- Documente o prazo contratual, rastreio e a efetiva colocação à disposição; chegada da aeronave e liberação/entrega não são marcos necessariamente iguais.
- Protesto internacional por atraso tem vinte e um dias da disponibilização, ressalvada a fraude do art. 31.4; não confunda com avaria, perda total ou prazo da ação. Regime doméstico exige análise própria.
- Venda perdida, multa e cláusula just in time não dispensam prova de nexo e lucro líquido. Laudo de qualidade pode ajudar a demonstrar perecimento, sem ser prova única obrigatória para toda carga.
- Identifique atos e obrigações do agente e de cada transportador; HAWB e MAWB não criam solidariedade universal por si mesmos.
- Limite atualizado, peso, declaração, seguro, frete e demais rubricas precisam de memória de cálculo sem duplicidade. Não afaste teto internacional por culpa grave mediante regra de bagagem.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
