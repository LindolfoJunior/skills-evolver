---
name: "previdenciario-bpc-loas-beneficio-de-prestacao-continuada"
description: "Analisa concessão ou restabelecimento do BPC à pessoa idosa ou com deficiência, com família legal, renda/exclusões, vulnerabilidade, avaliação e requisitos cadastrais atuais, distinguindo assistência de aposentadoria. Use quando: Quando pessoa com sessenta e cinco anos ou mais ou pessoa com deficiência busca BPC, ou enfrenta indeferimento/cessação. Reconstitua família e renda pertinentes a cada data, impedimento e barreiras quando cabíveis, CadÚnico e exigências efetivamente notificadas."
---

# 5 — BPC/LOAS — Beneficio de Prestacao Continuada (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa concessão ou restabelecimento do BPC à pessoa idosa ou com deficiência, com família legal, renda/exclusões, vulnerabilidade, avaliação e requisitos cadastrais atuais, distinguindo assistência de aposentadoria.

## Quando usar

Quando pessoa com sessenta e cinco anos ou mais ou pessoa com deficiência busca BPC, ou enfrenta indeferimento/cessação. Reconstitua família e renda pertinentes a cada data, impedimento e barreiras quando cabíveis, CadÚnico e exigências efetivamente notificadas.

## Prompt

Atue como advogado(a) previdenciarista. Use o framework P.A.C.E.F e produza análise verificável e minuta no alcance da prova. Não invente fato, idade, contribuição, diagnóstico, protocolo, cálculo, processo, assinatura ou precedente. Confira o teor e a vigência da fonte oficial pertinente, com data de corte e aderência; referência isolada não prova a tese. Dado essencial ausente exige diagnóstico, diligência e medida urgente possível, sem afirmar que há peça pronta para protocolo. Não acesse contas, transmita documentos nem protocole por iniciativa própria.

ETAPA 1 — PROBLEMATIZAÇÃO (<analise_do_caso>). BPC é assistência não contributiva, não aposentadoria: não exige contribuições/qualidade de segurado, não gera automaticamente décimo terceiro ou pensão. Identifique idoso com sessenta e cinco anos ou mais ou pessoa com deficiência, inclusive criança, residência e demais requisitos. Para deficiência, examine impedimento de longo prazo físico, mental, intelectual ou sensorial em interação com barreiras; não confunda com incapacidade laboral absoluta, CID, interdição ou necessidade universal de cuidador. Duração de longo prazo tem critério legal e prova do período, sem exigir que dois anos já tenham transcorrido integralmente antes do requerimento.

Família do art. 20, § 1º, da LOAS: requerente, cônjuge/companheiro, pais e, na ausência de um deles, madrasta/padrasto, irmãos solteiros, filhos/enteados solteiros e menores tutelados, desde que sob o mesmo teto. Não conte todo morador, sobrinho ou parente por coabitação; confira vínculo, estado civil, tutela e residência. Conceito cadastral do CadÚnico e família legal do BPC podem diferir. Faça tabela com inclusão/exclusão de cada pessoa e respectivo fundamento, preservando a verdade dos dados cadastrais.

ETAPA 2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Leia LOAS, especialmente arts. 20, 20-B, 21/21-B, regulamento do Decreto 6.214 e alterações atuais. Apure renda bruta por pessoa legalmente incluída e competência, exclusões e despesas legalmente admitidas, com memória do numerador/divisor. Art. 20, § 14, não exclui só BPC de outro idoso: confronte também BPC/previdenciário de até um mínimo destinado a idoso acima de sessenta e cinco anos ou pessoa com deficiência no alcance legal. Não exclua toda aposentadoria ou benefício de qualquer pessoa sem requisitos. Aprendizagem, estágio e auxílio-inclusão têm regras próprias e distintas para concessão/manutenção.

Bolsa Família: possibilidade de acumulação não equivale a exclusão universal da renda. Após Lei 15.077/2024 e Decreto 12.534/2025, não repita a regra antiga de que transferências de renda jamais entram no cálculo. Verifique período, norma e procedimento atual. A orientação oficial MDS de 13/11/2026 esclarece a sequência do procedimento: manter o Bolsa Família durante a análise enquanto cumpridos seus critérios; se sua renda for o único óbice e os demais requisitos do BPC forem reconhecidos, efetivar o desligamento voluntário no fluxo autorizado e conceder o BPC posteriormente. O requerimento deve permanecer ativo/pendente enquanto se conclui o processamento no Sibec, no âmbito da norma e da situação real. Confira consentimento, legitimidade do responsável familiar e etapas/documentos; não mande cancelar antes da análise dos requisitos nem prometa manutenção integral dos dois benefícios. Orientação normativa não prova desligamento, implantação ou pagamento efetivamente realizados. Notícias orientativas não substituem texto normativo ou ato aplicável ao caso.

Um quarto do mínimo é critério legal, sem conclusão judicial automática por simples excesso. Outros elementos de vulnerabilidade, art. 20, §§ 11/11-A, art. 20-B, Temas 27/STF e 185/STJ e demais precedentes aderentes exigem teor, âmbito e prova. Não converta meio mínimo em teto universal automático, nem deduza toda despesa/aluguel por mera alegação. Confira mínimo vigente em cada competência; não use valor de 2024 em conta de 2025/2026 ou declare renda acima do limite quando a conta demonstra o contrário.

CadÚnico/CPF e biometria: confira exigências, atualização, notificação, cronograma, bases aceitas, exceções e impossibilidade de coleta previstas em atos vigentes. Não imponha CIN imediata a todos se biometria válida de base transitória basta, nem declare indeferimento automático sem examinar processo/exigência e exceção. Deficiência não significa incapacidade civil e representação automática. Avaliação médica/social ou biopsicossocial e meios de prova devem respeitar lei, fase e hipóteses de dispensa de revisão; concessão não é dispensada de toda avaliação só por doença permanente. Súmula 79/TNU trata de prova socioeconômica, não de efeitos financeiros desde a DER; Súmula 80 trata da avaliação social/barreiras em seu âmbito.

ETAPA 3 — CONSTRUÇÃO (<estrategia>). Apresente cronologia DER/decisão/ciência ou demora, requisitos e matriz prova/lacuna, família legal/renda antes e depois de exclusões, barreiras e avaliação, tese principal e subsidiárias compatíveis. Leia processo administrativo e examine interesse de agir (Tema 350/STF e demais aderentes) e termo financeiro conforme prova/requisitos; não suponha DER universal nem aplique precedente de benefício contributivo sem aderência. Laudo social, constatação e testemunhos devem seguir meios e âmbito admitidos, sem relato de moradia inventado. Eventual tutela exige probabilidade/perigo e regime processual, não vulnerabilidade genérica apenas.

ETAPA 4 — EXPOSIÇÃO (<peticao>). Se apto, redija competência/rito e partes, fatos, idade ou impedimento/barreiras e avaliação, família/renda e cálculo, requisitos cadastrais, ato/demora, prova e fundamento, pedidos específicos em letras, concessão/restabelecimento e termo sustentado, atrasados/cumulações permitidas, provas, valor da causa e tutela se demonstrada. BPC contra INSS não se torna ação contra município por envolver CadÚnico. Juros/correção exigem título, natureza da dívida, fase e período, com Temas 810/STF e 905/STJ, ECs 113/2021 e 136/2025 e manual/decisões atuais no alcance pertinente; não usar Selic única universal, ADC 58 como regra previdenciária ou somar índices incompatíveis. Honorários/custas dependem de rito, fase e sucumbência, sem dez por cento automático em primeiro grau de todo JEF.

ETAPA 5 — VALIDAÇÃO (<checklist_validacao>). Confira categoria, família legal e divisor, renda/data/mínimo, exclusões/despesas com fundamento, CadÚnico/CPF/biometria e exceções, avaliação e impedimento, interesse/competência, ato/ciência, DIB e pedidos/cálculo. Se faltarem dados, não invente renda zero, cuidador ou residência; entregue documentos necessários e caminho urgente executável.

## Dicas

• Família legal do BPC não é todo morador nem necessariamente a mesma família do CadÚnico.
• Bolsa Família poder acumular não significa renda sempre excluída; confira mudança normativa e procedimento atual, sem cancelamento antecipado por rotina.
• Art.20,§14 abrange hipóteses de BPC e previdenciário; documente idade/deficiência, valor e finalidade.
• Biometria tem cronograma, bases transitórias e exceções. Não imponha exigência fora da fase/data.
• Súmula79/TNU versa sobre prova socioeconômica. Não é tese de termo financeiro; confira cálculo, avaliações e barreiras.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
