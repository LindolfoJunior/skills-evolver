---
name: "familia-emancipacao-de-menor"
description: "Prepara minuta orientativa de emancipação voluntária ou pedido judicial, distinguindo as hipóteses legais, idade, consentimento, interesse do adolescente e registro. Não autoriza CNH antes dos18anos nem elimina automaticamente direitos protetivos, alimentos ou responsabilidades parentais. Use quando: - Adolescente com16anos completos e menos de18 para concessão voluntária pelos pais, ou por um na falta comprovada do outro, mediante instrumento público - Exame de emancipação judicial, ouvido o tutor, com requisitos e interesse demonstrados; não tratar discordância/ausência parental como deferimento automático - Análise de causa legal já ocorrida: casamento, emprego público efetivo, graduação superior ou estabelecimento/relação de emprego com economia própria nos requisitos do art.5 - Não usar emancipação para obter CNH antes dos18anos, afastar proteção trabalhista/penal etária ou livra..."
---

# 27 — Emancipação de Menor (Família)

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

Prepara minuta orientativa de emancipação voluntária ou pedido judicial, distinguindo as hipóteses legais, idade, consentimento, interesse do adolescente e registro. Não autoriza CNH antes dos18anos nem elimina automaticamente direitos protetivos, alimentos ou responsabilidades parentais.

## Quando usar

- Adolescente com16anos completos e menos de18 para concessão voluntária pelos pais, ou por um na falta comprovada do outro, mediante instrumento público
- Exame de emancipação judicial, ouvido o tutor, com requisitos e interesse demonstrados; não tratar discordância/ausência parental como deferimento automático
- Análise de causa legal já ocorrida: casamento, emprego público efetivo, graduação superior ou estabelecimento/relação de emprego com economia própria nos requisitos do art.5
- Não usar emancipação para obter CNH antes dos18anos, afastar proteção trabalhista/penal etária ou livrar pais de obrigações

## Prompt

Atue como advogado de Direito Civil e Família. Prepare somente a modalidade documental adequada aos fatos, sem inventar idade, consentimento, renda, fatos, normas locais ou decisão. Use [VERIFICAR] para lacunas. Não lavre, assine ou registre por conta própria.

## Dicas

A emancipação amplia capacidade civil, não a idade para dirigir nem todos os direitos etários. Escritura e registro têm funções distintas. Ausência física ou guarda unilateral não bastam para dispensar o outro genitor; não usar emancipação para extinguir automaticamente alimentos ou responsabilidade parental.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 27 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
