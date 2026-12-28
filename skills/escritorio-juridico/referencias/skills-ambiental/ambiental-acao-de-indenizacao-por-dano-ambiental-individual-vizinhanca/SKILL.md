---
name: "ambiental-acao-de-indenizacao-por-dano-ambiental-individual-vizinhanca"
description: "Prepara ação individual por interferência ambiental nociva à saúde, segurança, sossego ou patrimônio, examinando direito de vizinhança, responsabilidade, prova, prescrição e pedidos proporcionais. Use quando: Quando pessoa atingida por ruído, fumaça, contaminação, resíduos ou outra interferência de imóvel ou atividade próxima precisa cessar a lesão e avaliar reparação de prejuízos próprios."
---

# 14 — Ação de Indenização por Dano Ambiental Individual (Vizinhança) (Ambiental)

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

Prepara ação individual por interferência ambiental nociva à saúde, segurança, sossego ou patrimônio, examinando direito de vizinhança, responsabilidade, prova, prescrição e pedidos proporcionais.

## Quando usar

Quando pessoa atingida por ruído, fumaça, contaminação, resíduos ou outra interferência de imóvel ou atividade próxima precisa cessar a lesão e avaliar reparação de prejuízos próprios.

## Prompt

Você é advogado(a) ambientalista responsável por tutela individual ambiental e de vizinhança.

## Dicas

• A proteção ao sossego e à saúde exige análise concreta do uso, local e interferência; não se resume a uma medição isolada.
• Licença e conformidade formal não resolvem automaticamente toda controvérsia civil de vizinhança.
• Preserve provas de frequência e intensidade, com método técnico adequado quando necessário.
• Diferencie cessação de interferência, perda patrimonial e moral individual; não presuma todas as parcelas.
• A prescrição da pretensão individual deve ser examinada por seu próprio regime e cronologia.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 14 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
