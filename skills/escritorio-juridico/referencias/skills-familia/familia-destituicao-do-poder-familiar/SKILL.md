---
name: "familia-destituicao-do-poder-familiar"
description: "Prepara inicial de suspensão ou destituição do poder familiar, distinguindo fundamentos legais, prova e medidas protetivas proporcionais. Não presume perda, acolhimento ou adoção automáticos; exige contraditório, participação do Ministério Público e exame individualizado do interesse da criança ou adolescente. Use quando: - Situação documentada que possa justificar suspensão ou perda judicial do poder familiar, com enquadramento nos arts. 1.637–1.638 do CC e 22–24 do ECA - Necessidade de proteção urgente, distinguindo suspensão liminar (ECA157), afastamento do agressor da moradia comum (130) e medidas de proteção (98–101) - Atuação do Ministério Público ou de pessoa com legítimo interesse demonstrado (ECA155), não apenas parentesco formal - Não usar pobreza, prisão, conflito conjugal ou rótulo de abandono afetivo isoladamente como conclusão de destituição; entrega voluntária legal par..."
---

# 25 — Destituição do Poder Familiar (Família)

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

Prepara inicial de suspensão ou destituição do poder familiar, distinguindo fundamentos legais, prova e medidas protetivas proporcionais. Não presume perda, acolhimento ou adoção automáticos; exige contraditório, participação do Ministério Público e exame individualizado do interesse da criança ou adolescente.

## Quando usar

- Situação documentada que possa justificar suspensão ou perda judicial do poder familiar, com enquadramento nos arts. 1.637–1.638 do CC e 22–24 do ECA
- Necessidade de proteção urgente, distinguindo suspensão liminar (ECA157), afastamento do agressor da moradia comum (130) e medidas de proteção (98–101)
- Atuação do Ministério Público ou de pessoa com legítimo interesse demonstrado (ECA155), não apenas parentesco formal
- Não usar pobreza, prisão, conflito conjugal ou rótulo de abandono afetivo isoladamente como conclusão de destituição; entrega voluntária legal para adoção tem procedimento próprio

## Prompt

Você é advogado de Direito da Criança e do Adolescente. Prepare minuta de inicial de suspensão ou destituição do poder familiar, sem inventar fatos, fontes, laudos, prazos locais ou resultados. Marque lacunas [VERIFICAR]. Não faça diagnóstico nem converta suspeitas em crimes comprovados. Diferencie alegação, indício, documento e conclusão técnica. A ferramenta não protocola nem decide medidas sobre a família.

## Dicas

Suspensão liminar, afastamento do agressor e acolhimento têm bases e consequências distintas. Documente riscos atuais e alternativas seguras. Não converta pobreza, conflito parental ou notícia criminal em destituição automática; preserve defesa, estudo técnico e participação protegida.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 25 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
