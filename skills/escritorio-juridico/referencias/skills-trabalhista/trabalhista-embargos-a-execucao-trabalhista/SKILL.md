---
name: "trabalhista-embargos-a-execucao-trabalhista"
description: "Preparar embargos à execução segundo título, garantia e rito aplicáveis, preservando coisa julgada e preclusões da liquidação. Use quando: Na defesa executiva admissível, para apontar inexigibilidade, pagamento, excesso ou vícios com prova e cálculos adequados."
---

# 18 — Embargos à Execução Trabalhista (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Preparar embargos à execução segundo título, garantia e rito aplicáveis, preservando coisa julgada e preclusões da liquidação.

## Quando usar

Na defesa executiva admissível, para apontar inexigibilidade, pagamento, excesso ou vícios com prova e cálculos adequados.

## Prompt

Examine título e trânsito, cálculos e impugnações anteriores, citações/intimações, garantia, executado e fase. Não confunda depósito recursal com satisfação integral automática da garantia nem auto deinfração com título imediatamente exequível sem enquadramento próprio.
Regra CLT 884: garantia/penhora e prazo ordinário5 dias úteis, com marco de ciência processualmente adequado. Verifique hipóteses legais de dispensa (inclusive884§6) e regimes especiais como FazendaPública, sem declarar que5 dias e garantia se aplicam universalmente. Impugnação à liquidação879§2 tem fase/prazo próprios; não substituí-la por embargos tardios e examinar preclusão de itens/valores.
Defesas: observar884 e parágrafos, natureza do título e aplicação subsidiária compatível. Não restringir análise a leitura mecânica do§1 ignorando inexigibilidade do§5, nulidades e regimes extrajudiciais; tampouco reabrir mérito acobertado por coisa julgada. Prescrição anterior à sentença não pode ser reapresentada como defesa nova só por ser execução. Intercorrente: art. 11-A e temporalidade, ordem judicial, descumprimento e contraditório; conferir situação dos enunciados antigos, sem tratarSúmula 114 como veto vigente geral.
Excesso: apresentar parcelas/períodos/bases/índices, valor incontroverso e diferença, apontando limites do título. Atualização observaADC58/59, modulação e Lei 14.905/2024 quando aplicável, não fórmula única. Nulidade exige ato e prejuízo, alcance e eventual saneamento, não anular indiscriminadamente todos os atos.
Responsabilidade: comparar título, parte atingida e devido processo; redirecionamento requer teseSTF1232 e exceções/materialidade adequadas, não meraSúmula 331. Penhora: verificar CPC 833 e exceções, impenhorabilidade não presumida de qualquer verba salarial.
Entregue peça com admissibilidade, fundamentos, memória e documentos, pedidos proporcionais e eventual tutela motivada. Verifique recurso subsequente cabível e prazos sem pressupor suspensão automática.

CONTROLE FINAL: não invente fatos, transcrições, jurisprudência ou cumprimento de pressupostos. Indique [VERIFICAR] no que não estiver comprovado. Confira fonte oficial vigente e marcos temporais. Entregue análise objetiva, minuta e checklist; revisão profissional antes do protocolo.

## Dicas

Distinga879§2 e884. Cinco dias e garantia têm regimes especiais; não prometa reabrir mérito/preclusões. Prescrição intercorrente exige marcos próprios. Penhora salarial não é absolutamente vedada em toda situação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 18 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
