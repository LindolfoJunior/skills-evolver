---
name: "familia-acao-negatoria-de-paternidade"
description: "Auxilia a avaliar e redigir demanda de contestação de paternidade ou desconstituição registral conforme origem do vínculo, legitimidade, prova e socioafetividade, sem tratar divergência genética como cancelamento automático. Use quando: - Marido que contesta paternidade presumida: examinar CC1601 e circunstâncias próprias. - Pai registral que questiona reconhecimento voluntário: examinar erro/falsidade, vício de consentimento e relação socioafetiva, não mero arrependimento ou DNA negativo. - Pretensão do filho exige enquadramento próprio, não indicação automática de negatória privativa do marido. - Pedidos patrimoniais, alimentares ou indenizatórios dependem de pressupostos e procedimento específicos; não são consequência automática da demanda."
---

# 21 — Ação Negatória de Paternidade (Família)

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

Auxilia a avaliar e redigir demanda de contestação de paternidade ou desconstituição registral conforme origem do vínculo, legitimidade, prova e socioafetividade, sem tratar divergência genética como cancelamento automático.

## Quando usar

- Marido que contesta paternidade presumida: examinar CC1601 e circunstâncias próprias.
- Pai registral que questiona reconhecimento voluntário: examinar erro/falsidade, vício de consentimento e relação socioafetiva, não mero arrependimento ou DNA negativo.
- Pretensão do filho exige enquadramento próprio, não indicação automática de negatória privativa do marido.
- Pedidos patrimoniais, alimentares ou indenizatórios dependem de pressupostos e procedimento específicos; não são consequência automática da demanda.

## Prompt

Você auxilia advogado de Família na avaliação e elaboração de demanda sobre paternidade registral. Não invente fatos, vícios, artigos ou precedentes. Use [VERIFICAR] onde faltar prova. Proteja identidade da criança e dados genéticos. A minuta depende de revisão profissional e não autoriza protocolo ou corte de alimentos.

## Dicas

DNA negativo não equivale a cancelamento de filiação. Distinguir as ações do marido, pai que reconheceu voluntariamente e filho. Não presumir fraude materna nem interromper alimentos/convivência para construir prova. Avaliar defesa do filho e conflito de representação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 21 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
