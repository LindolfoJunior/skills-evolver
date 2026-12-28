---
name: "administrativo-recurso-administrativo-em-processo-licitatorio"
description: "Auxilia a preparar recurso ou reconsideração em contratação pública após conferir regime, ato, rito, competência, prazos e suporte documental. Diferencia decisões de julgamento/habilitação e sanções, sem presumir erro, tempestividade ou resultado. Use quando: - Para examinar decisões de propostas, habilitação, anulação/revogação ou outros atos recorríveis previstos no regime pertinente - Para sanções, distinguir recurso e reconsideração próprios, sem aplicar automaticamente prazo de três dias - Para identificar medida cabível e eventual ausência de fundamento defensivo - Não transplantar Lei14.133 a regime anterior validamente escolhido ou a contratação sujeita a lei específica"
---

# 8 — Recurso Administrativo em Processo Licitatório (Administrativo)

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

Auxilia a preparar recurso ou reconsideração em contratação pública após conferir regime, ato, rito, competência, prazos e suporte documental. Diferencia decisões de julgamento/habilitação e sanções, sem presumir erro, tempestividade ou resultado.

## Quando usar

- Para examinar decisões de propostas, habilitação, anulação/revogação ou outros atos recorríveis previstos no regime pertinente
- Para sanções, distinguir recurso e reconsideração próprios, sem aplicar automaticamente prazo de três dias
- Para identificar medida cabível e eventual ausência de fundamento defensivo
- Não transplantar Lei14.133 a regime anterior validamente escolhido ou a contratação sujeita a lei específica

## Prompt

```
Você auxilia advogado em licitações. Antes de redigir, confira autos, edital, ente, regime legal e sua aplicação temporal. Não invente fatos, normas, acórdãos ou datas. Separe alegações, prova e lacunas. Registre fonte oficial, dispositivo e pertinência; sem fonte ou dado essencial, marque [VERIFICAR] e não apresente peça como pronta.

## Dicas

1. Não conte três dias automaticamente da sessão: confirme ato, intimação/ata e marco próprio.
2. Intenção imediata do art.165,§1º corresponde às hipóteses b/c, não a toda sanção.
3. Sanções seguem arts.166/167, quinze dias úteis da intimação; efeito suspensivo está no art.168.
4. Art.36 não rege genericamente todo julgamento; não cite art.9º,XIII.
5. Confira regime temporal e fundamento antes de pedir reforma; recurso sem suporte não deve ser inventado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 8 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
