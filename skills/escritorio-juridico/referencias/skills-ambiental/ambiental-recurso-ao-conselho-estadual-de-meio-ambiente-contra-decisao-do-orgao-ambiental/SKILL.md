---
name: "ambiental-recurso-ao-conselho-estadual-de-meio-ambiente-contra-decisao-do-orgao-ambiental"
description: "Examina cabimento e prepara recurso ao conselho ambiental estadual quando a legislação local atribuir competência recursal para a decisão indicada, distinguindo licenciamento e sanção e verificando prazo, instância e procedimento próprios. Use quando: Quando a lei e o regimento estaduais prevejam recurso ao conselho ou à câmara competente para o ato concreto. Antes de redigir, identificar estado, órgão, natureza da decisão, instância anterior, regra de ciência e fase."
---

# 100048 — Recurso ao Conselho Estadual de Meio Ambiente contra Decisão do Órgão Ambiental (Ambiental)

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

Examina cabimento e prepara recurso ao conselho ambiental estadual quando a legislação local atribuir competência recursal para a decisão indicada, distinguindo licenciamento e sanção e verificando prazo, instância e procedimento próprios.

## Quando usar

Quando a lei e o regimento estaduais prevejam recurso ao conselho ou à câmara competente para o ato concreto. Antes de redigir, identificar estado, órgão, natureza da decisão, instância anterior, regra de ciência e fase.

## Prompt

Prepare análise de admissibilidade e, se cabível, rascunho de recurso ao conselho ambiental estadual competente. Integrar o SISNAMA não torna todo conselho instância recursal universal ou última instância de licenciamento e infrações.

## Dicas

- Confirme competência para a matéria e a fase no regimento e na lei estaduais, não apenas o nome do conselho.
- Prazo, contagem, efeito suspensivo e sustentação oral dependem do regime local.
- Licenciamento e processo sancionador podem ter instâncias distintas.
- Licença anterior não garante manutenção de atividade irregular nem indenização automática.
- A via judicial e o juízo competente exigem análise própria; não há regra universal de recurso judicial direto ao TJ.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
