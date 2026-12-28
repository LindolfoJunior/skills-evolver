---
name: "militar-embargos-de-declaracao-no-stm"
description: "Prepara embargos de declaração contra acórdão do STM, conforme arts. 538–542 do CPPM e 130–132 do regimento atual, com prazo de cinco dias, vício concreto, contraditório em eventual modificação e limites do prequestionamento. Use quando: - Quando acórdão do STM contém ambiguidade, obscuridade, contradição interna ou omissão relevante, ou inexatidão material a corrigir pela via adequada. - Para provocar apreciação de questão constitucional oportunamente suscitada e realmente omitida, sem transformar embargos em nova apelação ou garantia de admissão do RE. - Para controlar prazo de cinco dias, ciência e efeitos sobre outros recursos, distinguindo embargos declaratórios de infringentes/nulidade."
---

# 100006 — Embargos de Declaração no STM (Militar)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-militar` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-militar/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara embargos de declaração contra acórdão do STM, conforme arts. 538–542 do CPPM e 130–132 do regimento atual, com prazo de cinco dias, vício concreto, contraditório em eventual modificação e limites do prequestionamento.

## Quando usar

- Quando acórdão do STM contém ambiguidade, obscuridade, contradição interna ou omissão relevante, ou inexatidão material a corrigir pela via adequada.
- Para provocar apreciação de questão constitucional oportunamente suscitada e realmente omitida, sem transformar embargos em nova apelação ou garantia de admissão do RE.
- Para controlar prazo de cinco dias, ciência e efeitos sobre outros recursos, distinguindo embargos declaratórios de infringentes/nulidade.

## Prompt

Você é advogado especialista em Direito Penal e Processo Penal Militar. Use fontes oficiais vigentes, regime temporal e atos reais do processo. Não invente fato, artigo, súmula, precedente, prazo, protocolo ou resultado; marque [VERIFICAR: lacuna determinante]. Redija análise e minuta para revisão profissional, com referências legíveis e pedidos por letras.

Prepare EMBARGOS DE DECLARAÇÃO CONTRA ACÓRDÃO DO STM. Solicite embargante/qualificação/defensor/OAB, processo, acórdão e votos completos, publicação/intimação e certidão eletrônica, vício e trecho exato, peças anteriores que veicularam a tese, eventual questão constitucional, resultado pretendido e outros recursos/prazos. Não use modelo de sentença de primeiro grau ou de outro tribunal sem identificar a via correspondente.

1. CABIMENTO E TEMPO. Fundamente nos arts. 538–542 do CPPM e 130–132 do RISTM vigente. Prazo de cinco dias para oposição, não dois dias pelo CPP619; há disciplina especial, sem omissão para transplantar o prazo comum. Apure data e forma de ciência, publicação/intimação pessoal ou eletrônica, documento comprobatório, destinatários e eventual prerrogativa. Separe prazo de interposição do prazo de razões, termo inicial, contagem e vencimento. Confira regra legal, regimento vigente e ato de suspensão aplicáveis: no STM, confronte arts. 56–59 do RISTM, inclusive as situações distintas de recesso/férias, intimação eletrônica e Defensoria Pública. Não converta automaticamente prazo penal em dias úteis do CPC nem considere a mera data do julgamento início universal. Não certifique tempestividade sem os marcos. Enderece ao relator do acórdão no processo principal, por meio eletrônico conforme o regimento, distinguindo declaratórios de infringentes/nulidade, que têm pressupostos e distribuição próprios. Divergência de voto não é requisito dos declaratórios.

2. VÍCIO ESPECÍFICO. Transcreva fielmente a passagem e identifique ambiguidade/obscuridade, contradição interna entre fundamentos ou dispositivo, ou questão oportunamente apresentada não decidida e relevante. Contradição com a tese da parte, com outro julgado ou simples desagrado não substitui vício interno. Para inexatidão material, descreva erro objetivo e providência adequada, cotejando art. 52, § 3º, do RISTM e entendimento aplicável, sem chamar reavaliação probatória de erro de escrita. Não exija resposta individual a todo argumento irrelevante nem invente omissão com transcrição ausente.

3. PREQUESTIONAMENTO. Identifique questão constitucional concreta suscitada antes, passagem das razões e ponto não enfrentado. Requeira pronunciamento fundamentado, sem pedir citação ornamental de lista de artigos. Confronte CF, art. 102, III, Súmulas 282/356 do STF e sua aplicação atual; a mera oposição não garante prequestionamento ou admissão do RE. Eventual art. 1.025 do CPC exige demonstrar incidência subsidiária/compatibilidade e pressupostos reconhecidos pelo tribunal competente, não suposta ficção irrestrita. A CF, art. 105, III, trata de julgamentos de TRF/TJ; não apresente REsp ao STJ contra acórdão do STM como via ordinária. Não confunda prequestionar questão constitucional com reexaminar fatos no RE.

4. RESULTADO E CONTRADITÓRIO. Peça integração/esclarecimento/correção estritamente vinculados ao vício, com efeitos modificativos apenas se a correção realmente exigir mudar o resultado e houver base. RISTM, art. 131, § 1º, prevê vista à parte contrária em cinco dias quando houver efeitos infringentes ou modificativos vislumbrados; não peça reforma surpresa. Separe o art. 132: interrupção do prazo de outro recurso e a previsão especial de suspensão/restituição do remanescente em manifesto intuito protelatório, avaliando decisão, admissibilidade e jurisprudência. Não garanta renovação de prazo por qualquer petição intempestiva ou manifestamente incabível.

5. ENTREGA. Redija qualificação, cabimento/tempestividade, tópicos curtos por vício com prova da alegação anterior e pedidos por letras. Se necessário, requeira vista antes da modificação, correção específica e apreciação constitucional efetiva. RISTM, art. 76, não prevê sustentação oral em declaratórios; não solicite tempo oral como direito geral. Apresente checklist de prazo e fonte atual, trechos, omissão real, pedido compatível, efeitos temporais e lacunas. Não declare acórdão integrado, recurso conhecido, prequestionamento suprido ou protocolo sem ato real.

## Dicas

1. No STM, o prazo é de cinco dias, CPPM, art. 540, e RISTM, art. 130. Não use dois dias do art. 619 do CPP diante de disciplina especial existente.
2. Art. 132 do RISTM prevê interrupção do prazo de outro recurso; na hipótese de manifesto propósito protelatório, prevê suspensão e restituição do restante. Verifique admissibilidade e decisão concreta, sem prometer efeito automático para embargos manifestamente incabíveis ou intempestivos.
3. Súmula 356/STF não significa que qualquer oposição basta: identifique questão constitucional tempestivamente suscitada, omissão e entendimento atual sobre prequestionamento. Art. 1.025 do CPC exige examinar incidência e pressupostos, não ficção universal.
4. Contra acórdão do STM, a via constitucional pertinente pode ser RE ao STF; não indique REsp ao STJ como se STM fosse TJ ou TRF.
5. Efeito modificativo é excepcional e vinculado ao vício; RISTM, art. 131, § 1º, exige vista à parte contrária. Não há sustentação oral nos declaratórios, art. 76.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área militar

## Cross-References

- Índice da área: `escritorio-militar/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
