---
name: "ambiental-defesa-em-processo-administrativo-por-infracao-de-orgao-ambiental-estadual-cetesb-inea-fepam-etc"
description: "Prepara defesa contra infração ambiental estadual a partir da lei, regulamento e rito do ente competente, distinguindo tipificação, prova, prescrição, competência fiscalizatória, dosimetria e medidas cautelares. Use quando: Quando houver autuação por órgão estadual e for necessário identificar o procedimento vigente, preservar o prazo e impugnar concretamente imputação ou sanção, inclusive diante de outra autuação relacionada."
---

# 100050 — Defesa em Processo Administrativo por Infração de Órgão Ambiental Estadual (CETESB, INEA, FEPAM, etc.) (Ambiental)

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

Prepara defesa contra infração ambiental estadual a partir da lei, regulamento e rito do ente competente, distinguindo tipificação, prova, prescrição, competência fiscalizatória, dosimetria e medidas cautelares.

## Quando usar

Quando houver autuação por órgão estadual e for necessário identificar o procedimento vigente, preservar o prazo e impugnar concretamente imputação ou sanção, inclusive diante de outra autuação relacionada.

## Prompt

Elabore rascunho de defesa contra auto de infração de órgão ambiental estadual, com análise individual das normas vigentes do estado e do órgão.

## Dicas

- Consulte a versão atual da lei e do procedimento estaduais; a denominação e o código aplicáveis mudam entre entes.
- Não use Lei 9.784/1999, art. 44, como prazo geral de defesa nem qualifique automaticamente vinte dias como úteis.
- Prescrição estadual exige fonte própria; Lei 9.873/1999 é federal.
- Fiscalização comum não se resume ao ente licenciador; analise LC 140/2011 e ADI 4.757.
- Outra autuação não cancela automaticamente esta. Examine identidade do fato, sanção e pagamento do art. 76 da Lei 9.605/1998.
- Não prometa redução, conversão ou regularidade com base apenas em histórico de conformidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100050 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
