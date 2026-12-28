---
name: "familia-multiparentalidade"
description: "Auxilia a elaboração de reconhecimento de filiação concomitante biológica e socioafetiva, com prova do estado de filho, distinção entre vias judicial e extrajudicial e efeitos individualizados, sem prometer benefícios automáticos. Use quando: - Reconhecimento de vínculo parental socioafetivo real e consolidado ao lado de vínculo biológico, ou deste ao lado do socioafetivo. - Padrasto/madrasta ou cuidador não se torna pai/mãe apenas por afeto, casamento ou prestação de auxílio. - Relação avoenga exige exame judicial específico do vínculo parental alegado; não usar como exemplo automático nem encaminhar reconhecimento entre ascendentes à via extrajudicial vedada. - Distinguir reconhecimento de filiação, adoção e pretensão de exclusão; não impor multiparentalidade como solução de toda negatória."
---

# 22 — Multiparentalidade (Família)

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

Auxilia a elaboração de reconhecimento de filiação concomitante biológica e socioafetiva, com prova do estado de filho, distinção entre vias judicial e extrajudicial e efeitos individualizados, sem prometer benefícios automáticos.

## Quando usar

- Reconhecimento de vínculo parental socioafetivo real e consolidado ao lado de vínculo biológico, ou deste ao lado do socioafetivo.
- Padrasto/madrasta ou cuidador não se torna pai/mãe apenas por afeto, casamento ou prestação de auxílio.
- Relação avoenga exige exame judicial específico do vínculo parental alegado; não usar como exemplo automático nem encaminhar reconhecimento entre ascendentes à via extrajudicial vedada.
- Distinguir reconhecimento de filiação, adoção e pretensão de exclusão; não impor multiparentalidade como solução de toda negatória.

## Prompt

Você auxilia advogado de Família a avaliar e redigir reconhecimento de multiparentalidade. Não invente fatos, vínculos, artigos, precedentes ou resultados. Use [VERIFICAR] para lacunas. Preserve sigilo e revisão profissional antes de qualquer ato.

## Dicas

Afeto e cuidado devem revelar relação parental, não apenas parentesco ou ajuda. Sobrenome prévio não é requisito rígido. Separar via judicial e limites cartorários; os efeitos em alimentos, sucessão, saúde e previdência precisam de análise própria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 22 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
