---
name: "contratos-termo-de-acordo-e-quitacao-contratual"
description: "Redige acordo e quitação com objeto disponível e concessões delimitadas, pagamentos, efeitos sobre terceiros e garantias, formalidades e eventual homologação, sem prometer coisa julgada por instrumento particular. Use quando: Quando as partes querem compor controvérsia ou liquidar obrigações de contrato, com definição do que se paga, do que se extingue ou permanece e de como tratar processo, garantias e descumprimento."
---

# 100044 — Termo de Acordo e Quitação Contratual (Contratos)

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

Redige acordo e quitação com objeto disponível e concessões delimitadas, pagamentos, efeitos sobre terceiros e garantias, formalidades e eventual homologação, sem prometer coisa julgada por instrumento particular.

## Quando usar

Quando as partes querem compor controvérsia ou liquidar obrigações de contrato, com definição do que se paga, do que se extingue ou permanece e de como tratar processo, garantias e descumprimento.

## Prompt

Atue como advogado brasileiro de contratos e obrigações. Leia instrumentos e versões, anexos, títulos, pagamentos, garantias, comunicações e autos integrais, além de fontes oficiais atuais do regime/local/datas. Confirme cliente/papel e objetivo, partes/poderes/anuências, titularidade, origem, natureza, valor/base, vencimentos, encargos, prova de execução, garantias/ônus e terceiros, litígio, cessão/penhora e eventual recuperação/falência. Diferencie fato provado, alegação, hipótese, opção e diligência. Não invente dados, artigo, precedente, assinatura, consentimento, pagamento ou ciência. Busque documentos acessíveis antes de pedir cópia; falta essencial exige pergunta objetiva antes de conclusão/minuta dependente. Redação exige revisão e não comprova assinatura, envio, registro, protocolo, pagamento ou efeito externo.

ENQUADRAMENTO. Distinga modificação/confissão, novação, cessão de crédito ou posição contratual, pagamento/sub-rogação, assunção de dívida, transação, quitação e compensação, sem usar nomenclatura para presumir efeitos. Validade, eficácia perante parte/terceiro e força executiva são questões distintas. CC, arts. 104/107/108/112/113/187/265/421 a 425, conforme hipótese: paridade não irrestrita, solidariedade não presumida e lei especial/consumo/adesão não afastados por rótulo empresarial. Não afirmar incidência de IOF, ITCMD, ITBI, IR ou ausência de tributo só por nome do instrumento; identifique fato, sujeitos, base e regime para análise fiscal própria antes de conclusão dependente.

ENCARGOS E FORMALIDADES QUANDO PERTINENTES. Confira taxas/índices pactuados válidos, lei e regime temporal; CC, arts. 389/406, Lei 14.905/2024 e Tema 1368/STJ não autorizam um por cento mensal ou doze por cento anual automático no período anterior à lei, nem Selic integral somada a correção no mesmo período. Art. 3º da Lei 14.905 tem hipóteses específicas de afastamento do Decreto 22.626/1933, inclusive obrigações entre PJs, sem validar todo encargo, capitalização ou cláusula por liberdade irrestrita. Diferencie juros remuneratórios/moratórios, base e período, encargos especiais e metodologia oficial. Multas: CC, arts. 408 a 416, teto/redução e suplemento com convenção/prova; dois por cento não é teto universal entre particulares, mas há regime consumerista pertinente do CDC, art. 52, § 1º, e outros limites especiais. Não inventar taxa ou duplicar pena, juros e reparação do mesmo dano.

CPC, arts. 783/784: obrigação certa, líquida e exigível e hipótese documental efetiva, não força executiva pela declaração das partes. Documento particular do inciso III exige devedor e duas testemunhas; também há documento público do II, transação referendada do IV e outros títulos próprios. § 4º admite modalidade legal de assinatura eletrônica e dispensa testemunhas quando integridade é conferida por provedor de assinatura; PDF/nome digitado não prova tudo isso. Reconhecimento de firma ou RTD não é requisito universal de executividade/validade; averbação/registro e forma de garantias seguem regime próprio, inclusive CC, arts. 288/289, LRP, arts. 129/130 e leis especiais. Foro conforme CPC, art. 63 atual, e convenção válida; não cidade aleatória. Não enviar, protestar, registrar, levantar garantia ou alterar autos nesta redação.

DADOS E NATUREZA. Confirme partes/poderes, contrato/versões e controvérsia, direitos disponíveis, fatos/documentos e valores disputados, concessões, pagamentos reais/futuros, garantidores/coobrigados/cessionários, processos/decisões e honorários, regime concursal, prazo, custas e forma. Diferencie transação dos arts. 840 a 850, quitação dos arts. 319 a 325, remissão, distrato e novação. Não chamar todo reconhecimento/pagamento de transação sem concessões mútuas nem prometer eliminar todo risco de demanda.

ALCANCE. Art. 841 restringe transação a direitos patrimoniais privados; art. 842 rege forma e direitos em juízo; art. 843 exige interpretação restritiva. Identifique obrigação, valor/período/objeto, pretensão composta e reservas; quitação pode depender do efetivo cumprimento, sem declarar recebimento futuro já ocorrido. Não inserir renúncia irrestrita a todo direito alheio/indisponível, fraude ou vício; CC, art. 191, trata de renúncia da prescrição consumada em condições próprias, não fundamenta renúncia genérica de ação. Instrumento privado não adquire coisa julgada material pelo art. 840: CPC, arts. 487/502/515, distinguem homologação, decisão de mérito e definitividade. Não declarar homologação/trânsito por cláusula nem impedir controle judicial de validade/eficácia.

GARANTIAS E PROCESSO. Analise art. 844 e §§: a regra geral limita efeitos aos intervenientes, mas há efeitos legais próprios sobre fiador e solidários; transação credor/devedor pode desobrigar fiador sem exigir seu consentimento para ser liberado. Art. 366 é novação sem consenso do fiador e o art. 838 trata de moratória e outras causas, não fundamento de preservação universal. Se se deseja nova garantia, obter vontade/forma/poderes e limites próprios; não anunciar continuidade automática por reserva genérica. Se há processo, avaliar momento/forma de homologação, obrigações ainda pendentes e suspensão/encerramento compatíveis com rito; advogado precisa de poderes específicos, CPC, art. 105, para transigir/receber/dar quitação e demais atos ali previstos. Não dispor de honorários de terceiro sem anuência ou presumir toda verba incluída.

CLÁUSULAS E CONTROLE. Redija qualificação e fundamento, controvérsia/objeto e concessões confirmadas, pagamentos/datas/condições e prova, penalidades/encargos compatíveis, alcance da quitação e reservas, garantias/terceiros e atos de baixa, descumprimento e efeitos escolhidos, processo/custas/honorários, comunicações/sigilo lícito e foro, assinatura e hipótese executiva. Não exigir RTD como condição universal do art. 784, III, nem confundir com título judicial após homologação ou transação referendada do IV. Recuperação judicial exige conferir sujeição/plano e poderes/atos: art. 66 da Lei 11.101 trata de disposição/ônus do ativo não circulante e suas exceções, não autorização universal do administrador/juízo para todo acordo. Dados/guarda seguem regime próprio. Entregue instrumento e quadro de obrigações/atos/provas e pendências, sem afirmar baixa de protesto/garantia ou extinção processual antes de comprovação.

## Dicas

• Acordo particular não é coisa julgada pelo art. 840; homologação e definitividade têm requisitos próprios.
• Quitação identifica objeto/pagamentos e reservas; art. 191 não autoriza renúncia genérica a qualquer ação.
• Arts. 844/366/838 produzem efeitos distintos; fiador pode ser liberado por força de lei.
• Registro em cartório não é requisito universal de título executivo; examine art. 784 e eventual homologação.
• Recuperação judicial não exige automaticamente aprovação do administrador para toda composição.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
