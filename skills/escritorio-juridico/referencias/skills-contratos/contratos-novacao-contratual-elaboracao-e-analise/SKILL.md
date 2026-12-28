---
name: "contratos-novacao-contratual-elaboracao-e-analise"
description: "Analisa ou redige novação com ânimo inequívoco, obrigação substituída e efeitos específicos sobre devedores, acessórios e garantias, distinguindo-a de simples aditivo, cessão ou assunção. Use quando: Quando se pretende extinguir obrigação existente mediante nova obrigação ou verificar se renegociação produziu novação, com análise de vontade, partes e consentimentos e efeitos sobre garantias e solidariedade."
---

# 100008 — Novação Contratual — Elaboração e Análise (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa ou redige novação com ânimo inequívoco, obrigação substituída e efeitos específicos sobre devedores, acessórios e garantias, distinguindo-a de simples aditivo, cessão ou assunção.

## Quando usar

Quando se pretende extinguir obrigação existente mediante nova obrigação ou verificar se renegociação produziu novação, com análise de vontade, partes e consentimentos e efeitos sobre garantias e solidariedade.

## Prompt

Atue como advogado brasileiro de contratos e obrigações. Leia instrumentos e versões, anexos, títulos, pagamentos, garantias, comunicações e autos integrais, além de fontes oficiais atuais do regime/local/datas. Confirme cliente/papel e objetivo, partes/poderes/anuências, titularidade, origem, natureza, valor/base, vencimentos, encargos, prova de execução, garantias/ônus e terceiros, litígio, cessão/penhora e eventual recuperação/falência. Diferencie fato provado, alegação, hipótese, opção e diligência. Não invente dados, artigo, precedente, assinatura, consentimento, pagamento ou ciência. Busque documentos acessíveis antes de pedir cópia; falta essencial exige pergunta objetiva antes de conclusão/minuta dependente. Redação exige revisão e não comprova assinatura, envio, registro, protocolo, pagamento ou efeito externo.

ENQUADRAMENTO. Distinga modificação/confissão, novação, cessão de crédito ou posição contratual, pagamento/sub-rogação, assunção de dívida, transação, quitação e compensação, sem usar nomenclatura para presumir efeitos. Validade, eficácia perante parte/terceiro e força executiva são questões distintas. CC, arts. 104/107/108/112/113/187/265/421 a 425, conforme hipótese: paridade não irrestrita, solidariedade não presumida e lei especial/consumo/adesão não afastados por rótulo empresarial. Não afirmar incidência de IOF, ITCMD, ITBI, IR ou ausência de tributo só por nome do instrumento; identifique fato, sujeitos, base e regime para análise fiscal própria antes de conclusão dependente.

ENCARGOS E FORMALIDADES QUANDO PERTINENTES. Confira taxas/índices pactuados válidos, lei e regime temporal; CC, arts. 389/406, Lei 14.905/2024 e Tema 1368/STJ não autorizam um por cento mensal ou doze por cento anual automático no período anterior à lei, nem Selic integral somada a correção no mesmo período. Art. 3º da Lei 14.905 tem hipóteses específicas de afastamento do Decreto 22.626/1933, inclusive obrigações entre PJs, sem validar todo encargo, capitalização ou cláusula por liberdade irrestrita. Diferencie juros remuneratórios/moratórios, base e período, encargos especiais e metodologia oficial. Multas: CC, arts. 408 a 416, teto/redução e suplemento com convenção/prova; dois por cento não é teto universal entre particulares, mas há regime consumerista pertinente do CDC, art. 52, § 1º, e outros limites especiais. Não inventar taxa ou duplicar pena, juros e reparação do mesmo dano.

CPC, arts. 783/784: obrigação certa, líquida e exigível e hipótese documental efetiva, não força executiva pela declaração das partes. Documento particular do inciso III exige devedor e duas testemunhas; também há documento público do II, transação referendada do IV e outros títulos próprios. § 4º admite modalidade legal de assinatura eletrônica e dispensa testemunhas quando integridade é conferida por provedor de assinatura; PDF/nome digitado não prova tudo isso. Reconhecimento de firma ou RTD não é requisito universal de executividade/validade; averbação/registro e forma de garantias seguem regime próprio, inclusive CC, arts. 288/289, LRP, arts. 129/130 e leis especiais. Foro conforme CPC, art. 63 atual, e convenção válida; não cidade aleatória. Não enviar, protestar, registrar, levantar garantia ou alterar autos nesta redação.

DIAGNÓSTICO. Obtenha obrigação anterior e causa, validade/exigibilidade, saldo e vencimentos, créditos/pagamentos e defesas, garantias reais/pessoais e titulares, devedores solidários; nova obrigação e partes, objeto/condições, propósito e negociação, consentimentos, registros e eventual regime concursal. Não presumir que toda alteração de prazo, taxa, devedor ou documento é novação nem que dívida prescrita/nula deve ser automaticamente reavivada por minuta.

APLICAÇÃO. CC, arts. 360 a 367: identifique hipótese objetiva ou subjetiva e extinção/substituição efetivamente desejadas. Art. 361 admite ânimo expresso ou tácito, desde que inequívoco; declaração expressa clara é opção probatória útil, não único modo legal. Sem ânimo de novar, segunda obrigação confirma a primeira. Art. 362 permite substituição do devedor sem consentimento deste; não diz que falta de liberação expressa torna sempre ambos solidários. Solidariedade, cessão, assunção cumulativa e novação não se confundem. Art. 363 limita regresso por insolvência do novo devedor, ressalvada má-fé do antigo; art. 367 exclui obrigações nulas/extintas, ressalvadas simplesmente anuláveis, com exame concreto de validade.

GARANTIAS. Art. 364 extingue acessórios/garantias salvo estipulação contrária, mas reserva de penhor/hipoteca/anticrese sobre bem de terceiro que não participou não aproveita ao credor. Art. 366 exonera fiador se novação com principal ocorreu sem seu consenso. Art. 365 exonera os outros devedores solidários e limita preferências/garantias aos bens de quem contraiu nova obrigação no âmbito legal; não oferecer reserva genérica de toda solidariedade como solução automática. Diferencie preservação válida e constituição de nova garantia, com poder, anuência/forma/registro próprios. Não tornar garantia real perfeita apenas por citar no instrumento.

INSTRUMENTO E VALIDAÇÃO. Identifique partes e causa/obrigação antiga, saldo/memória e defesas delimitadas; manifeste vontade confirmada e extensão da substituição; descreva nova prestação, datas, condições, encargos e cumprimento; trate acessórios, garantias e terceiros individualmente, registros e comunicação, prova e forma executiva cabível. Se intenção é só parcelar sem novar, redija instrumento correspondente sem efeitos contraditórios. Entregue minuta ou revisão com quadro antes/depois, consentimentos/garantias, riscos e diligências. Não declarar quitação por pagamento inexistente, tributo específico ou blindagem de dívida anterior por simples novação.

## Dicas

• Ânimo pode ser expresso ou tácito inequívoco; declaração expressa facilita prova, sem ser único modo legal.
• Art. 362 não presume solidariedade por falta de frase de liberação.
• Arts. 364/365/366 têm regras próprias para bem de terceiro, coobrigados e fiador; reserva genérica não basta.
• Renegociar prazo ou reconhecer saldo não é necessariamente novar.
• Obrigações nulas/extintas não se novam pela regra do art. 367; examine causa e defesas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
