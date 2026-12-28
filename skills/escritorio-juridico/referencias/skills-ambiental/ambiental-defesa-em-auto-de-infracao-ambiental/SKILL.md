---
name: "ambiental-defesa-em-auto-de-infracao-ambiental"
description: "Elabora rascunho de defesa administrativa contra auto de infração ambiental, examinando tipificação, prova, culpabilidade, competência, prescrição e dosimetria. Distingue multa, medidas cautelares e reparação e adapta o rito ao órgão e à legislação aplicável. Use quando: - Após ciência de auto de infração, para conferir imediatamente rito, prazo e acesso aos autos. - Para impugnar imputação, prova, vício relevante ou dosimetria com documentos do caso. - Para analisar embargo/apreensão separadamente e avaliar conversão admissível, sem presumir benefício. - No rito federal, a defesa tem referência de vinte dias na Lei 9.605/1998, art. 71, I, e Decreto 6.514/2008, arts. 96, §5º, e 113; confirme ciência e contagem aplicável."
---

# 1 — Defesa em Auto de Infração Ambiental (Ambiental)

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

Elabora rascunho de defesa administrativa contra auto de infração ambiental, examinando tipificação, prova, culpabilidade, competência, prescrição e dosimetria. Distingue multa, medidas cautelares e reparação e adapta o rito ao órgão e à legislação aplicável.

## Quando usar

- Após ciência de auto de infração, para conferir imediatamente rito, prazo e acesso aos autos.
- Para impugnar imputação, prova, vício relevante ou dosimetria com documentos do caso.
- Para analisar embargo/apreensão separadamente e avaliar conversão admissível, sem presumir benefício.
- No rito federal, a defesa tem referência de vinte dias na Lei 9.605/1998, art. 71, I, e Decreto 6.514/2008, arts. 96, §5º, e 113; confirme ciência e contagem aplicável.

## Prompt

Você é advogado(a) ambientalista responsável por preparar defesa contra auto de infração ambiental. Use os documentos efetivamente fornecidos e ajuste a redação ao ente e ao procedimento identificados.

## Dicas

1. Confira a notificação e o processo completo antes de calcular o prazo; a referência legal da defesa é art. 71, I, da Lei 9.605/1998, e não art. 71 do Decreto.
2. Não confunda três anos de paralisação federal com prazo geral da pretensão punitiva.
3. Ausência de dano, CAR ou licença superveniente não eliminam automaticamente infração formal.
4. Atenuantes administrativas exigem enquadramento na norma do órgão; os arts. 14 e 15 da Lei 9.605/1998 não são desconto automático.
5. Embargo só é levantado por decisão competente; mantenha a proteção/reparação exigível enquanto discute a multa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
