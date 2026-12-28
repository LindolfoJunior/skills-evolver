---
name: "familia-alimentos-gravidicos"
description: "Prepara pedido de alimentos gravídicos em favor da gestante, com análise de indícios de paternidade, despesas adicionais da gravidez e recursos de ambos. Distingue a conversão dos alimentos já fixados após nascimento com vida, sem dispensar revisão profissional ou prometer deferimento. Use quando: - Gestante que busca contribuição do futuro pai para despesas adicionais decorrentes da gravidez, com indícios de paternidade e documentação das necessidades. - Pedido durante a gestação, com ou sem reconhecimento prévio, conforme fatos e prova. - Comunicação de nascimento com vida e adequação do processo para refletir a conversão dos alimentos já concedidos em pensão do filho. - Se a criança já nasceu sem alimentos gravídicos fixados, identificar a ação de alimentos/investigação pertinente, não supor conversão de obrigação inexistente."
---

# 16 — Alimentos Gravídicos (Família)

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

Prepara pedido de alimentos gravídicos em favor da gestante, com análise de indícios de paternidade, despesas adicionais da gravidez e recursos de ambos. Distingue a conversão dos alimentos já fixados após nascimento com vida, sem dispensar revisão profissional ou prometer deferimento.

## Quando usar

- Gestante que busca contribuição do futuro pai para despesas adicionais decorrentes da gravidez, com indícios de paternidade e documentação das necessidades.
- Pedido durante a gestação, com ou sem reconhecimento prévio, conforme fatos e prova.
- Comunicação de nascimento com vida e adequação do processo para refletir a conversão dos alimentos já concedidos em pensão do filho.
- Se a criança já nasceu sem alimentos gravídicos fixados, identificar a ação de alimentos/investigação pertinente, não supor conversão de obrigação inexistente.

## Prompt

Você auxilia advogado de Família. Redija minuta individualizada, sem inventar fatos, indícios, despesas, renda ou precedentes. Não prometa resultado. Preserve dados médicos e íntimos, utilizando somente o necessário e requerendo sigilo adequado.

## Dicas

Os arts. 4º e 5º da Lei 11.804 foram vetados; não sustentam legitimidade ou gratuidade. A lei exige indícios de paternidade e considera recursos de ambos. Despesas da concepção ao parto não significam cobrança judicial retroativa automática desde a concepção. Após nascimento com vida, a prestação já concedida converte-se sem pedido constitutivo, mas a representação e os dados processuais devem ser atualizados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 16 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
