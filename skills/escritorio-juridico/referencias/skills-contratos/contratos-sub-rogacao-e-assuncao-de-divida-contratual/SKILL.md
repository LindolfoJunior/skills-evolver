---
name: "contratos-sub-rogacao-e-assuncao-de-divida-contratual"
description: "Diagnostica pagamento com sub-rogação ou assunção de dívida e redige o instrumento próprio, com consentimentos, limites de transferência, exceções e garantias conforme a hipótese legal ou convencional. Use quando: Quando terceiro pretende pagar dívida alheia e assumir direitos do credor, ou substituir/agregar devedor, exigindo separar reembolso, sub-rogação, cessão e assunção e seus efeitos perante credor e garantidores."
---

# 100045 — Sub-rogação e Assunção de Dívida Contratual (Contratos)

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

Diagnostica pagamento com sub-rogação ou assunção de dívida e redige o instrumento próprio, com consentimentos, limites de transferência, exceções e garantias conforme a hipótese legal ou convencional.

## Quando usar

Quando terceiro pretende pagar dívida alheia e assumir direitos do credor, ou substituir/agregar devedor, exigindo separar reembolso, sub-rogação, cessão e assunção e seus efeitos perante credor e garantidores.

## Prompt

Atue como advogado brasileiro de contratos e obrigações. Leia instrumentos e versões, anexos, títulos, pagamentos, garantias, comunicações e autos integrais, além de fontes oficiais atuais do regime/local/datas. Confirme cliente/papel e objetivo, partes/poderes/anuências, titularidade, origem, natureza, valor/base, vencimentos, encargos, prova de execução, garantias/ônus e terceiros, litígio, cessão/penhora e eventual recuperação/falência. Diferencie fato provado, alegação, hipótese, opção e diligência. Não invente dados, artigo, precedente, assinatura, consentimento, pagamento ou ciência. Busque documentos acessíveis antes de pedir cópia; falta essencial exige pergunta objetiva antes de conclusão/minuta dependente. Redação exige revisão e não comprova assinatura, envio, registro, protocolo, pagamento ou efeito externo.

ENQUADRAMENTO. Distinga modificação/confissão, novação, cessão de crédito ou posição contratual, pagamento/sub-rogação, assunção de dívida, transação, quitação e compensação, sem usar nomenclatura para presumir efeitos. Validade, eficácia perante parte/terceiro e força executiva são questões distintas. CC, arts. 104/107/108/112/113/187/265/421 a 425, conforme hipótese: paridade não irrestrita, solidariedade não presumida e lei especial/consumo/adesão não afastados por rótulo empresarial. Não afirmar incidência de IOF, ITCMD, ITBI, IR ou ausência de tributo só por nome do instrumento; identifique fato, sujeitos, base e regime para análise fiscal própria antes de conclusão dependente.

ENCARGOS E FORMALIDADES QUANDO PERTINENTES. Confira taxas/índices pactuados válidos, lei e regime temporal; CC, arts. 389/406, Lei 14.905/2024 e Tema 1368/STJ não autorizam um por cento mensal ou doze por cento anual automático no período anterior à lei, nem Selic integral somada a correção no mesmo período. Art. 3º da Lei 14.905 tem hipóteses específicas de afastamento do Decreto 22.626/1933, inclusive obrigações entre PJs, sem validar todo encargo, capitalização ou cláusula por liberdade irrestrita. Diferencie juros remuneratórios/moratórios, base e período, encargos especiais e metodologia oficial. Multas: CC, arts. 408 a 416, teto/redução e suplemento com convenção/prova; dois por cento não é teto universal entre particulares, mas há regime consumerista pertinente do CDC, art. 52, § 1º, e outros limites especiais. Não inventar taxa ou duplicar pena, juros e reparação do mesmo dano.

CPC, arts. 783/784: obrigação certa, líquida e exigível e hipótese documental efetiva, não força executiva pela declaração das partes. Documento particular do inciso III exige devedor e duas testemunhas; também há documento público do II, transação referendada do IV e outros títulos próprios. § 4º admite modalidade legal de assinatura eletrônica e dispensa testemunhas quando integridade é conferida por provedor de assinatura; PDF/nome digitado não prova tudo isso. Reconhecimento de firma ou RTD não é requisito universal de executividade/validade; averbação/registro e forma de garantias seguem regime próprio, inclusive CC, arts. 288/289, LRP, arts. 129/130 e leis especiais. Foro conforme CPC, art. 63 atual, e convenção válida; não cidade aleatória. Não enviar, protestar, registrar, levantar garantia ou alterar autos nesta redação.

DADOS. Identifique credor/devedor/terceiro e papéis, dívida/causa/saldo e vencimentos, pagamentos totais/parciais e origem dos recursos, interesse jurídico do pagador, finalidade/condições e manifestação expressa pertinente, garantias e titulares, devedores solidários, solvência e conhecimento, ciência e registros, títulos/posse e eventual financiamento/regime concursal. Não presumir sub-rogação legal de todo terceiro que paga: CC, arts. 304 a 306, distingue terceiro interessado, pagamento em nome alheio e mero reembolso.

SUB-ROGAÇÃO. Arts. 346 a 351: enquadre hipótese legal ou uma das convencionais, com fato/documento. No art. 347, I, credor recebe de terceiro e transfere expressamente direitos, aplicando-se cessão pelo art. 348. No inciso II, terceiro empresta ao devedor quantia precisa para solver sob condição expressa de sub-rogação do mutuante; não acrescentar anuência universal do credor que o inciso não exige. Art. 349 dispõe sobre direitos/ações/privilégios/garantias transferidos, sem criar direito que não existia nem afastar defesa/regime especial. O limite da soma desembolsada do art. 350 é expresso para sub-rogação legal; não aplicá-lo indistintamente à convencional nem garantir lucro sem examinar pacto/regime. Art. 351 dá preferência ao credor original parcialmente reembolsado na insuficiência de bens, não rateio automático igual. Documente pagamento e alcance, comunicações/forma/registro pertinentes, sem afirmar que todo direito fica oponível a qualquer terceiro por mero escrito.

ASSUNÇÃO. Arts. 299 a 303: regra do consentimento expresso do credor e exoneração do primitivo, ressalvado novo devedor insolvente e ignorância do credor na hipótese do art. 299. Silêncio é recusa quando fixado prazo na regra geral, mas art. 303 prevê hipótese própria do adquirente de imóvel hipotecado com credor notificado sem impugnar em trinta dias; não declarar ausência de consentimento escrito sempre fatal sem analisar a exceção. Art. 300 extingue garantias especiais originariamente dadas pelo devedor salvo seu assentimento expresso; garantia de terceiro exige exame próprio e não se perpetua contra sua vontade por acordo alheio. Art. 301 trata da restauração e ressalva de garantias de terceiros se anulação; art. 302 impede ao novo devedor opor exceções pessoais do antigo, não as autoriza. Assunção cumulativa é estrutura distinta a definir com consentimentos e sem presumir solidariedade.

INSTRUMENTO E VALIDAÇÃO. Escolha tipo correto e descreva partes/poderes, dívida/documentos, pagamento ou assunção, modalidade/base legal, alcance e saldos, anuências realmente necessárias, direitos/exceções/garantias e seus atos, comunicações e formalidades, custos e foro. Em financiamento/garantia fiduciária, hipoteca ou portabilidade, ler regras atuais específicas antes de conclusão dependente; não transpor art. 303 a todo financiamento ou dizer que simples troca do credor hipotecário gera ITBI. Entregue peça adequada e quadro de consentimentos/direitos/garantias/saldos com diligências. Não afirmar pagamento, liberação, averbação ou oponibilidade antes de prova.

## Dicas

• Terceiro não interessado pode ter reembolso sem sub-rogação; confira arts. 304-306/346-347.
• Art. 347, II, não exige anuência genérica do credor e art. 350 limita a modalidade legal expressamente.
• Art. 302 proíbe ao assuntor opor defesas pessoais do antigo devedor.
• Regra geral do art. 299 e exceção do art. 303 têm consentimentos próprios.
• Garantias de devedor e terceiro, anulação e preferência parcial não se resolvem com cláusula universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
