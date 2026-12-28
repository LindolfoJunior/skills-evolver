---
name: "tributario-acao-de-consignacao-em-pagamento-tributaria"
description: "Gera petição inicial de consignação em pagamento tributária nas hipóteses do art. 164 do CTN, distinguindo o depósito judicial da extinção decorrente da procedência da consignação e conversão da importância em renda. Use quando: - Recusa de recebimento ou condicionamento ao pagamento de outro tributo ou penalidade ou ao cumprimento de obrigação acessória (art. 164, I, CTN) - Recebimento subordinado a exigência administrativa sem fundamento legal (art. 164, II) - Exigência, por mais de uma pessoa jurídica de direito público, de tributo idêntico sobre o mesmo fato gerador (art. 164, III) - Para obter o reconhecimento do pagamento nos termos do art. 164, § 2º, mediante demonstração da hipótese legal e do valor devido, sem presumir quitação pelo simples depósito"
---

# 11 — Ação de Consignação em Pagamento Tributária (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera petição inicial de consignação em pagamento tributária nas hipóteses do art. 164 do CTN, distinguindo o depósito judicial da extinção decorrente da procedência da consignação e conversão da importância em renda.

## Quando usar

- Recusa de recebimento ou condicionamento ao pagamento de outro tributo ou penalidade ou ao cumprimento de obrigação acessória (art. 164, I, CTN)
- Recebimento subordinado a exigência administrativa sem fundamento legal (art. 164, II)
- Exigência, por mais de uma pessoa jurídica de direito público, de tributo idêntico sobre o mesmo fato gerador (art. 164, III)
- Para obter o reconhecimento do pagamento nos termos do art. 164, § 2º, mediante demonstração da hipótese legal e do valor devido, sem presumir quitação pelo simples depósito

## Prompt

Você é um advogado especialista em contencioso tributário. Redige peças técnicas, objetivas e fundamentadas na legislação vigente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
