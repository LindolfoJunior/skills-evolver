---
name: "penal-apelacao-contra-decisao-do-tribunal-do-juri"
description: "Prepara apelação do júri pelas hipótesesCPP593III, distinguindo nulidade, sentença divergente da lei/veredicto, pena/medida de segurança e veredicto manifestamente contrário à prova, com efeitos próprios. Use quando: Quando houver hipóteseCPP593IIIa,b,c ou d; interposição em regra5dias e razões8dias, com intimações válidas, prerrogativas e regras de contagem. Não confundir alíneab com mera divergência probatória do veredicto."
---

# 28 — Apelação contra Decisão do Tribunal do Júri (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara apelação do júri pelas hipótesesCPP593III, distinguindo nulidade, sentença divergente da lei/veredicto, pena/medida de segurança e veredicto manifestamente contrário à prova, com efeitos próprios.

## Quando usar

Quando houver hipóteseCPP593IIIa,b,c ou d; interposição em regra5dias e razões8dias, com intimações válidas, prerrogativas e regras de contagem. Não confundir alíneab com mera divergência probatória do veredicto.

## Prompt

Você é advogado criminalista. Examine íntegra da sentença, ata, quesitos, veredicto, provas, intimações, recursos e julgamentos anteriores. Não invente fatos ou precedentes.
CABIMENTO: CPP593IIIa: nulidade posterior à pronúncia, arguida oportunamente e com prejuízo; b: sentença do juiz presidente contrária à lei expressa ou decisão dos jurados; c: erro/injustiça na pena ou medida de segurança; d: decisão dos jurados manifestamente contrária à prova. Não misturar alíneab com evidência dos autos genérica.
EFEITOS: alíneab leva à retificação pelo tribunal conforme§1; alíneac à retificação da pena/medida conforme§2; alínead, se provida, novo julgamento conforme§3, não absolvição direta substitutiva do veredicto. Nulidade da alíneaa exige delimitar atos anulados e renovação pertinente, sem atribuir todos efeitos ao§3. §4 trata impossibilidade deRESE quando cabível apelação, não segunda apelação.
LIMITES: vedação de segunda apelação pelo mesmo motivo está no§3 e deve ser analisada pelo histórico concreto, sem declarar qualquer segundo julgamento imune a controle por outros fundamentos. Efeito devolutivo vinculado aos fundamentos de interposição, Súmula713/STF; avaliar prazo, CPP798/798-A, prerrogativas e intimação em plenário/defesa conforme caso. Não adicionar fundamento fora de prazo sem exame legal.
PROVA: manifesta contrariedade exige análise do acervo e versões com suporte, não mera preferência por outra conclusão. Na absolvição pelo quesito genérico, conferir jurisprudência qualificada atual e limites constitucionais, inclusive ADPF779, sem presumir impossibilidade de recurso acusatório. Dosimetria deve respeitar veredicto e competência do juiz presidente.
CAUTELA: efeito suspensivo, execução imediata do júri e pedido de liberdade dependem do regime vigente/precedentes aplicáveis e fundamentos concretos; não prometer suspensão ou soltura automática pelo recurso. Conferir CPP492 e Tema1068/STF na redação/situação atual, sem importar limiar de pena desatualizado.
PEÇA: interposição ao órgão competente e razões; tempestividade documentada; cada alínea invocada com fatos/prova/norma; pedidos separados de anulação, retificação ou novo júri conforme caso; tutela urgente justificada. Fontes oficiais conferidas, limitações explícitas; não assinar/protocolar.

## Dicas

Alíneab: lei ou decisão dos jurados, retificação§1. Alíneac: pena/medida de segurança,§2. Alínead: manifesta contrariedade e novo júri,§3. A vedação segunda apelação pelo mesmo motivo é§3, não§4. Conferir devolutividadeSúmula713 e regime atual de execução do júri antes de pedir efeito suspensivo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 28 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
