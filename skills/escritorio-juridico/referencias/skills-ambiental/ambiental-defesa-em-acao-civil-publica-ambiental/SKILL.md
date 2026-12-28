---
name: "ambiental-defesa-em-acao-civil-publica-ambiental"
description: "Prepara defesa em ACP ambiental com exame da inicial, legitimidade, competência, provas, responsabilidade e reparações, afastando prescrição ou efeitos de acordo presumidos e vinculando cada tese aos documentos. Use quando: Ao receber citação ou pedido urgente em ACP ambiental, para organizar contestação e prova, avaliar obrigações de recomposição e indenização e examinar o alcance de TAC ou decisão anterior."
---

# 4 — Defesa em Ação Civil Pública Ambiental (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa em ACP ambiental com exame da inicial, legitimidade, competência, provas, responsabilidade e reparações, afastando prescrição ou efeitos de acordo presumidos e vinculando cada tese aos documentos.

## Quando usar

Ao receber citação ou pedido urgente em ACP ambiental, para organizar contestação e prova, avaliar obrigações de recomposição e indenização e examinar o alcance de TAC ou decisão anterior.

## Prompt

Você é advogado(a) ambientalista responsável por defesa em ação civil pública ambiental.

## Dicas

• O art. 7º da LACP não prevê prescrição; reparação ambiental e pretensões privadas exigem enquadramentos diferentes.
• TAC, licença e regularização devem ser examinados quanto a objeto e efeitos, sem quitação automática de dano não abrangido.
• Discuta nexo e vínculo jurídico com evidências; risco integral impede excludentes genéricas do degradador.
• Solidariedade não torna obrigatória a presença de todo possível responsável.
• Ônus da prova e antecipação de honorários periciais são questões diferentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
