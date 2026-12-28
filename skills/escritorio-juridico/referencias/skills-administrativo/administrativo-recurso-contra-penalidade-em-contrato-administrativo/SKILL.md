---
name: "administrativo-recurso-contra-penalidade-em-contrato-administrativo"
description: "Auxilia a analisar sanção contratual e preparar recurso ou pedido de reconsideração cabível. Confere regime do contrato, autoridade, ciência e prazos, prova e dosimetria, sem presumir vícios, tempestividade ou direito ao cancelamento. Use quando: - Para revisar advertência, multa, impedimento ou inidoneidade sob a Lei 14.133/2021 - Para identificar rito próprio em contratos legados ou regimes especiais, sem transportar automaticamente prazos da nova lei - Para verificar motivação, contraditório, prova da infração, cálculo e proporcionalidade - Para elaborar apenas teses e pedidos sustentados ou registrar insuficiência documental"
---

# 12 — Recurso contra Penalidade em Contrato Administrativo (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a analisar sanção contratual e preparar recurso ou pedido de reconsideração cabível. Confere regime do contrato, autoridade, ciência e prazos, prova e dosimetria, sem presumir vícios, tempestividade ou direito ao cancelamento.

## Quando usar

- Para revisar advertência, multa, impedimento ou inidoneidade sob a Lei 14.133/2021
- Para identificar rito próprio em contratos legados ou regimes especiais, sem transportar automaticamente prazos da nova lei
- Para verificar motivação, contraditório, prova da infração, cálculo e proporcionalidade
- Para elaborar apenas teses e pedidos sustentados ou registrar insuficiência documental

## Prompt

```
Você auxilia advogado na análise de penalidade em contrato administrativo. Leia processo, edital, contrato, ato sancionador e fontes oficiais. Não invente cláusulas, fatos, precedentes ou prazos. Diferencie alegação, prova e pendência. Não presuma vício nem inexistência de infração; reconheça fundamentos procedentes da Administração.

## Dicas

1. Inidoneidade: reconsideração do art.167, não recurso hierárquico do166.
2. Não aplique15dias da nova lei a contrato legado sem verificar regime.
3. O efeito168 é legal e limitado ao ato recorrido; confira admissibilidade.
4. Advertência não substitui qualquer sanção: examine hipótese legal e dosimetria.
5. Culpa da Administração ou força maior exigem prova e nexo, não argumento obrigatório.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 12 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
