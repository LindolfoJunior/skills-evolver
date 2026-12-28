---
name: "familia-tutela-de-menor"
description: "Auxilia a preparar nomeação de tutor para criança/adolescente nas hipóteses legais, ou pedido próprio de remoção/exoneração, com controle judicial, participação, administração e contas. Não substitui guarda ou adoção nem presume perda do poder familiar por ausência física ou deficiência. Use quando: - Ambos os pais faleceram e é necessário nomear tutor (art. 1.728 CC) - Pais tiveram poder familiar suspenso ou destituído (CC1.734/ECA36, com decisão e pressupostos pertinentes) - Tutor testamentário (indicação em testamento ou outro documento autêntico, sujeita a controle judicial — CC1729/ECA37) - Tutela legítima (na ausência de testamento — art. 1.731 CC) - Tutela dativa (nomeada pelo juiz na ausência de tutor testamentário ou legítimo — art. 1.732 CC) - Remoção de tutor e nomeação de substituto (arts. 1.766 e 1.764 CC)"
---

# 13 — Tutela de Menor (Família)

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

Auxilia a preparar nomeação de tutor para criança/adolescente nas hipóteses legais, ou pedido próprio de remoção/exoneração, com controle judicial, participação, administração e contas. Não substitui guarda ou adoção nem presume perda do poder familiar por ausência física ou deficiência.

## Quando usar

- Ambos os pais faleceram e é necessário nomear tutor (art. 1.728 CC)
- Pais tiveram poder familiar suspenso ou destituído (CC1.734/ECA36, com decisão e pressupostos pertinentes)
- Tutor testamentário (indicação em testamento ou outro documento autêntico, sujeita a controle judicial — CC1729/ECA37)
- Tutela legítima (na ausência de testamento — art. 1.731 CC)
- Tutela dativa (nomeada pelo juiz na ausência de tutor testamentário ou legítimo — art. 1.732 CC)
- Remoção de tutor e nomeação de substituto (arts. 1.766 e 1.764 CC)

## Prompt

Você é um advogado especialista em Direito de Família e da Criança. Redige peças técnicas e fundamentadas.

## Dicas

1. Examine ambos os genitores e a causa jurídica, não apenas ausência de cuidados.
2. Nomeação documental exige controle judicialECA37; ordem1731 não se limita a avós/irmãos.
3. Diferencie representação até16 e assistência depois, autorizações e proibições patrimoniais.
4. Balanço anual e contas periódicas são obrigações diferentes.
5. Nomeação, remoção e exoneração têm pedidos/ritos próprios.
6. Preserve participação, vínculos fraternos, MP e contraditório.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
