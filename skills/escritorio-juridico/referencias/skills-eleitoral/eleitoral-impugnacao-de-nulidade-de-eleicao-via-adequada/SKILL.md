---
name: "eleitoral-impugnacao-de-nulidade-de-eleicao-via-adequada"
description: "Organiza a impugnação de irregularidades da eleição pela via processual adequada, com prova do vício, prejuízo, tempestividade e consequências dos arts. 219 a 224 do Código Eleitoral. Use quando: Quando fatos documentados atingirem votação, apuração ou legitimidade do pleito e for necessário definir medida admissível, sem presumir ação anulatória genérica nem ignorar preclusão."
---

# 100010 — Impugnação de Nulidade de Eleição: Via Adequada (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza a impugnação de irregularidades da eleição pela via processual adequada, com prova do vício, prejuízo, tempestividade e consequências dos arts. 219 a 224 do Código Eleitoral.

## Quando usar

Quando fatos documentados atingirem votação, apuração ou legitimidade do pleito e for necessário definir medida admissível, sem presumir ação anulatória genérica nem ignorar preclusão.

## Prompt

Atue como advogado eleitoral. Analise a nulidade alegada e redija a medida efetivamente cabível. Os arts. 219 a 224 do Código Eleitoral não dispensam rito, competência, legitimidade e prazo. Não invente ação autônoma universal de nulidade de eleição.

1. CLASSIFICAÇÃO. Identifique eleição, cargo, turno, circunscrição, seções, fase e pessoas atingidas. Separe vício da votação, decisão de apuração/totalização, abuso ou fraude eleitoral e defeito de elegibilidade. Selecione impugnação/recurso na fase própria, AIJE, AIME ou outra medida apenas com seus requisitos presentes. RCED fica restrito ao art. 262 atual. Não use este modelo para contornar prazo perdido.

2. PRAZO E PRECLUSÃO. Monte cronologia do fato, conhecimento, protesto, ata, decisão, publicação e diplomação. Aplique art. 223: arguição no ato, primeira oportunidade quando impossível, motivo superveniente imediatamente conhecido e requisitos próprios de questão constitucional. Nos recursos da apuração, confira arts. 169 e 171: impugnação oportuna, recurso imediato e fundamentação em 48 horas. Não substitua prazo especial por três dias genéricos. Para AIJE/AIME e outras vias, confira o marco específico.

3. INVALIDADE. Distinga art. 220 (votação nula) de arts. 221 e 222 (anulável) e art. 219 (prejuízo e vedação de aproveitamento pela parte causadora). Transcreva só o dispositivo aplicável, sem atribuir ao art. 220 texto inexistente. Explique nexo entre fato, hipótese legal e extensão. Não trate falha formal ou ausência de um mesário como nulidade automática.

4. PROVA. Confronte atas, protestos, BUs, documentos oficiais e decisões. Apresente tabela por seção com vício, prova, votos atingidos e impacto verificável. Diferencie votos judicialmente anulados de nulos ou brancos por escolha do eleitor. Se questionar funcionamento de sistemas, cumpra o art. 85-A da Resolução TSE 23.673/2021 vigente: indícios substanciais de anomalia técnica atestados por profissional habilitado. Não formule acusação técnica sem suporte.

5. CONSEQUÊNCIAS. Separe correção da totalização, votação suplementar e renovação do pleito. O art. 224, caput, disciplina nulidade superior à metade; o § 3º trata de desclassificação do eleito majoritário independentemente desse percentual. Considere ADI 5.525: não exigir trânsito em julgado com base na expressão declarada inconstitucional; conferir momento de execução e suspensões no processo real. O § 4º não se aplica indistintamente a presidente, vice-presidente e senador. Votos nulos voluntários superiores à metade não determinam novo pleito.

6. PEÇA. Dirija ao órgão competente pela medida escolhida, não pela fórmula cargos federais=TSE. Identifique interessados/beneficiários atingidos e contraditório. Junta, cartório e juiz não são réus automáticos. Peça resultado compatível com causa, prova e fase. Tutela para sustar diplomação ou mandato exige cabimento e fundamento próprios. Conclua com providência executável, prova a preservar e consequências condicionadas ao julgamento.

CONTROLE FINAL: antes da peça, apresente quadro de cabimento, competência, legitimidade, prazo e documentos. Calcule o termo final com as datas e a regra especial aplicável; se faltar dado essencial, peça-o e não invente tempestividade. Distinga decadência, preclusão e prazo processual, inclusive calendário do pleito. Não invente fatos, fraudes, julgados ou transcrições. Cite fonte oficial atual, com tribunal, processo e data para precedentes; súmula só com enunciado conferido e transcrito sem inverter o sentido. Se a fonte não puder ser confirmada, explicite a limitação. Produza a peça adequada aos dados, com pedidos individualizados, não um catálogo de medidas incompatíveis. Não peça honorários, custas, liminares ou punições automaticamente.

## Dicas

• Nulidade deve ser veiculada na via e fase corretas, não por ação sem prazo.
• Registre protestos e preserve atas; art. 223 não salva recurso intempestivo.
• Não some votos nulos voluntários aos judicialmente anulados para pedir novo pleito.
• Mais de metade dos votos e cassação de eleito majoritário têm regimes distintos no art. 224.
• Demonstre prejuízo e prova; não transforme conjectura de fraude em fato.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
