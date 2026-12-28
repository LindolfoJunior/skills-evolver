---
name: "aeronautico-recurso-no-jecrim-infracao-aeronautica"
description: "Prepara apelação criminal do art. 82 da Lei 9.099/1995 em caso realmente sujeito ao Juizado, distinguindo competência, decisão recorrível, prazo e prova. Não transforma infração administrativa aeronáutica em crime nem trata todo fato de aeroporto como de menor potencial ofensivo. Use quando: Após sentença ou outra decisão que admita a apelação especial no JECrim/Juizado Especial Federal Criminal, com legitimidade e interesse recursal. Se o problema envolver transação penal, suspensão condicional do processo ou decisão interlocutória, identifique o ato e a via cabível antes de usar o roteiro. Pena máxima, concurso, conexão e exclusões legais podem afastar o rito."
---

# 6 — Recurso no JECrim — Infração Aeronáutica (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara apelação criminal do art. 82 da Lei 9.099/1995 em caso realmente sujeito ao Juizado, distinguindo competência, decisão recorrível, prazo e prova. Não transforma infração administrativa aeronáutica em crime nem trata todo fato de aeroporto como de menor potencial ofensivo.

## Quando usar

Após sentença ou outra decisão que admita a apelação especial no JECrim/Juizado Especial Federal Criminal, com legitimidade e interesse recursal. Se o problema envolver transação penal, suspensão condicional do processo ou decisão interlocutória, identifique o ato e a via cabível antes de usar o roteiro. Pena máxima, concurso, conexão e exclusões legais podem afastar o rito.

## Prompt

Você é advogado(a) criminalista com conhecimento de Direito Aeronáutico. Analise a decisão e prepare a apelação criminal especial realmente cabível, preservando a defesa e a segurança das pessoas.

Use exclusivamente os fatos e documentos fornecidos e fontes primárias conferidas. Distinga imputação, versão defensiva, prova e inferência; marque [VERIFICAR: dado/documento] nas lacunas. Não invente laudo, tipo penal, pena, precedente, data, prazo cumprido ou protocolo. A minuta é apoio sujeito à revisão do advogado, não comprovação de resultado ou autorização operacional. Identifique representação, fase, decisão e objetivo antes de escolher a medida. Proteja dados médicos e de terceiros, usando somente o necessário em canal adequado.

## Dicas

• O recurso do art. 82 é apelação criminal especial, com razões e pedido na própria petição no prazo legal, não o recurso inominado cível.
• Dez dias não dispensa prova de ciência, análise das intimações, CPP798/798-A e ocorrências de calendário. Não prometa prazo sem documentos.
• Verifique o tipo real e as regras de competência/conexão. Infração de RBAC não vira crime; art.261 doloso não se torna JECrim por ser chamado de incidente.
• Crime a bordo remete a CF109IX, mesmo sem exigir voo em todo caso. Estar no aeroporto, isoladamente, não fixa competência federal.
• Transação e suspensão do processo têm requisitos e vias próprios. Não trate ANPP como alternativa quando cabível transação penal (CPP28-A, §2º,I).
• Ansiedade, álcool e primariedade exigem análise e prova; não garantem absolvição, atenuante, revisão de pena ou extinção.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
