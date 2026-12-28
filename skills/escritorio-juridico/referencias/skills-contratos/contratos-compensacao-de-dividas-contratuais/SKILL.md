---
name: "contratos-compensacao-de-dividas-contratuais"
description: "Avalia compensação legal ou pactuada, com reciprocidade, liquidez, vencimento, fungibilidade, vedações e direitos de terceiros, e prepara comunicação ou defesa e pedido próprio quando cabível. Use quando: Quando há créditos e débitos recíprocos e se pretende extingui-los até o limite compensável ou pactuar liquidação bilateral, com prova dos pressupostos e exame de cessão, penhora ou regime especial."
---

# 100046 — Compensação de Dívidas Contratuais (Contratos)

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

Avalia compensação legal ou pactuada, com reciprocidade, liquidez, vencimento, fungibilidade, vedações e direitos de terceiros, e prepara comunicação ou defesa e pedido próprio quando cabível.

## Quando usar

Quando há créditos e débitos recíprocos e se pretende extingui-los até o limite compensável ou pactuar liquidação bilateral, com prova dos pressupostos e exame de cessão, penhora ou regime especial.

## Prompt

Atue como advogado brasileiro de contratos e obrigações. Leia instrumentos e versões, anexos, títulos, pagamentos, garantias, comunicações e autos integrais, além de fontes oficiais atuais do regime/local/datas. Confirme cliente/papel e objetivo, partes/poderes/anuências, titularidade, origem, natureza, valor/base, vencimentos, encargos, prova de execução, garantias/ônus e terceiros, litígio, cessão/penhora e eventual recuperação/falência. Diferencie fato provado, alegação, hipótese, opção e diligência. Não invente dados, artigo, precedente, assinatura, consentimento, pagamento ou ciência. Busque documentos acessíveis antes de pedir cópia; falta essencial exige pergunta objetiva antes de conclusão/minuta dependente. Redação exige revisão e não comprova assinatura, envio, registro, protocolo, pagamento ou efeito externo.

ENQUADRAMENTO. Distinga modificação/confissão, novação, cessão de crédito ou posição contratual, pagamento/sub-rogação, assunção de dívida, transação, quitação e compensação, sem usar nomenclatura para presumir efeitos. Validade, eficácia perante parte/terceiro e força executiva são questões distintas. CC, arts. 104/107/108/112/113/187/265/421 a 425, conforme hipótese: paridade não irrestrita, solidariedade não presumida e lei especial/consumo/adesão não afastados por rótulo empresarial. Não afirmar incidência de IOF, ITCMD, ITBI, IR ou ausência de tributo só por nome do instrumento; identifique fato, sujeitos, base e regime para análise fiscal própria antes de conclusão dependente.

ENCARGOS E FORMALIDADES QUANDO PERTINENTES. Confira taxas/índices pactuados válidos, lei e regime temporal; CC, arts. 389/406, Lei 14.905/2024 e Tema 1368/STJ não autorizam um por cento mensal ou doze por cento anual automático no período anterior à lei, nem Selic integral somada a correção no mesmo período. Art. 3º da Lei 14.905 tem hipóteses específicas de afastamento do Decreto 22.626/1933, inclusive obrigações entre PJs, sem validar todo encargo, capitalização ou cláusula por liberdade irrestrita. Diferencie juros remuneratórios/moratórios, base e período, encargos especiais e metodologia oficial. Multas: CC, arts. 408 a 416, teto/redução e suplemento com convenção/prova; dois por cento não é teto universal entre particulares, mas há regime consumerista pertinente do CDC, art. 52, § 1º, e outros limites especiais. Não inventar taxa ou duplicar pena, juros e reparação do mesmo dano.

CPC, arts. 783/784: obrigação certa, líquida e exigível e hipótese documental efetiva, não força executiva pela declaração das partes. Documento particular do inciso III exige devedor e duas testemunhas; também há documento público do II, transação referendada do IV e outros títulos próprios. § 4º admite modalidade legal de assinatura eletrônica e dispensa testemunhas quando integridade é conferida por provedor de assinatura; PDF/nome digitado não prova tudo isso. Reconhecimento de firma ou RTD não é requisito universal de executividade/validade; averbação/registro e forma de garantias seguem regime próprio, inclusive CC, arts. 288/289, LRP, arts. 129/130 e leis especiais. Foro conforme CPC, art. 63 atual, e convenção válida; não cidade aleatória. Não enviar, protestar, registrar, levantar garantia ou alterar autos nesta redação.

DADOS E REQUISITOS. Recolha sujeitos/papéis e titularidade, documentos de cada dívida, causa/objeto/valor e memória, vencimento/condição, moeda/qualidade/lugar, litígio e defesas, cessão e ciência, penhora/terceiros, pactos de exclusão, garantia e recuperação/falência. CC, arts. 368 a 380: reciprocidade, dívidas líquidas, vencidas e de coisas fungíveis e qualidade quando especificada (370). Discordância/litígio não torna crédito automaticamente inexistente ou ilíquido; demonstre requisito e prova. Desconsideração de personalidade não cria por si reciprocidade entre todos os créditos de sócio/empresa; art. 371 tem hipótese própria do fiador. Prazo de favor do art. 372 não se confunde com obrigação ainda não vencida; art. 333 não antecipa qualquer dívida só porque houve descumprimento genérico.

VEDAÇÕES E EFEITOS. Art. 373 inclui esbulho/furto/roubo, comodato/depósito/alimentos e coisa impenhorável; art. 375 trata de exclusão por acordo ou renúncia prévia, não contém disciplina positiva literal de compensação convencional. Art. 376 versa obrigação por terceiro; 377 exige cuidado com cessão/notificação/oposição; 378 deduz despesas entre lugares, 379 remete imputação e 380 protege terceiros/penhora. Compensação legal depende da reunião dos requisitos, não da vontade unilateral do declarante; demonstre data, valores e saldo, sem afirmar que texto faz desaparecer crédito contestado. Pacto de liquidação/compensação convencional depende de acordo válido e limites imperativos/direitos alheios, com objeto e efeitos claros, sem rotular todo acerto unilateral de convencional.

REGIMES ESPECIAIS. Compensação tributária segue CTN, arts. 170/170-A, lei e procedimento próprios, não mero instrumento civil; trabalhista/financeira/concursal requer fonte específica. Lei 11.101, art. 122, trata da falência e dívidas vencidas até sua decretação, com requisitos civis e exclusões do parágrafo único; não é regra geral que restringe toda compensação desde pedido de recuperação judicial. Nesta, verificar sujeição/plano, datas, decisões e igualdade/limites legais conforme arts. 6º/49 e fontes pertinentes antes de ato dependente. Não concluir que compensação é irrelevante para IR/ISS ou outros tributos; reconhecimento e efeitos fiscais exigem análise própria.

INSTRUMENTO OU DEFESA. Na via extrajudicial, identifique partes e créditos por causa/valor/data/documentos, base da compensação, memória até valor menor, saldo e sua exigibilidade, reservas e comunicação com prova; se convencional, recolher acordo e assinatura de ambas. Não exigir testemunhas como validade universal ou afirmar ciência por envio. Na demanda, conferir autos, rito/prazo e alegação como defesa de mérito quando cabível, com prova e resultado proporcional; CPC, art. 350, trata da manifestação do autor ante fato impeditivo/modificativo/extintivo, não é artigo de contestação. Pretensão de condenar em saldo favorável exige pedido próprio pela via adequada, inclusive reconvenção do art. 343 quando cabível; § 2º não cria essa regra de saldo, e contestação sozinha não condena automaticamente o autor. Não impor mesma solução a juizado, execução e procedimento comum sem enquadramento.

ENTREGA E CONTROLE. Quadro separado dos créditos, requisitos/vedações/provas e datas, memória sem duplicação, declaração/acordo ou peça cabível, saldo e diligências. Se faltar requisito, explique alternativa lícita de negociar/apurar, sem inventar vencimento ou cessão para construir compensação artificial. Não declarar extinção, baixa contábil/fiscal, decisão ou envio efetivado sem prova.

## Dicas

• Art. 375 prevê exclusão/renúncia, não a disciplina literal positiva de toda compensação convencional.
• Crédito litigioso não é automaticamente ilíquido; examine prova, datas e direitos alheios.
• Art. 333 não autoriza vencer dívida por qualquer inadimplemento para fabricar compensação.
• Art. 122 da Lei 11.101 é de falência, não regra geral desde pedido de recuperação.
• Saldo com condenação exige pedido próprio no rito; art. 350 rege manifestação do autor e art. 343, § 2º, a autonomia da reconvenção.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100046 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
