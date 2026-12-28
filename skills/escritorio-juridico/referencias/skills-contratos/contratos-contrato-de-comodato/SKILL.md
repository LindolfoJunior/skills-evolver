---
name: "contratos-contrato-de-comodato"
description: "Elabora comodato de bem individualizado com gratuidade, entrega, uso autorizado, prazo, conservação, despesas e restituição, distinguindo encargos modais, mora e benfeitorias sem transformar toda obrigação em aluguel. Use quando: Quando se empresta gratuitamente bem móvel ou imóvel para uso temporário e posterior restituição do próprio bem, com necessidade de definir finalidade, entrega, encargos, conservação, benfeitorias e encerramento."
---

# 19 — Contrato de Comodato (Contratos)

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

Elabora comodato de bem individualizado com gratuidade, entrega, uso autorizado, prazo, conservação, despesas e restituição, distinguindo encargos modais, mora e benfeitorias sem transformar toda obrigação em aluguel.

## Quando usar

Quando se empresta gratuitamente bem móvel ou imóvel para uso temporário e posterior restituição do próprio bem, com necessidade de definir finalidade, entrega, encargos, conservação, benfeitorias e encerramento.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_comodato>, identifique partes/poderes e legitimidade de dispor do uso, bem e individualização, estado e entrega já realizada ou futura, finalidade, prazo ou uso necessário, encargos e interesse econômico real, conservação/seguro, terceiros e obras. O comodato, CC 579, é gratuito e se perfaz com tradição: minuta assinada não prova entrega. Se bens fungíveis para consumo e restituição de equivalentes, avaliar mútuo dos arts. 586 a 592; se uso oneroso, locação/arrendamento ou outro contrato. Encargo e despesas não descaracterizam automaticamente comodato modal: avaliar conteúdo, finalidade e existência de contraprestação econômica, conforme REsp 1.316.895/SP, voto vencedor, sem validar toda carga por esse rótulo. Art. 580 exige autorização especial para administradores de bens alheios; não reduzi-lo a incapaz ou supor sempre autorização judicial.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, CC 579 a 585, 397/399 e regras do objeto. Sem prazo convencionado, art. 581 presume o necessário ao uso concedido; não autoriza revogação imediata arbitrária nem empréstimo perpétuo. Antes do prazo convencional ou determinado pelo uso, necessidade imprevista e urgente reconhecida pelo juiz está no art. 581, não no 583. Art. 583 trata de salvar bens próprios e abandonar o emprestado em risco conjunto. Art. 582 disciplina conservação/uso e aluguel após mora; art. 585 prevê solidariedade dos comodatários simultâneos, não de qualquer pessoa que visite ou use o bem.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrategia>, delimite uso, conservação ordinária, inspeção consentida, manutenção/tributos/seguro escolhidos e custos documentados, vedação ou autorização de cessão e destino de obras. Art. 584 afasta recobrar despesas de uso/gozo, sem proibição universal de indenização ou retenção por toda benfeitoria/acessão. Examine natureza, urgência, autorização, boa/má-fé, CC 1.219 a 1.222 e 1.255 quando aplicável, cláusula válida e jurisprudência. REsp 1.316.895/SP admite encargo e renúncia no contexto decidido, não liberdade para abusos. Não confundir despesa ordinária, reparo urgente, benfeitoria e acessão. Documente escolha/risco e eventual remoção lícita, sem declarar obra existente ou autorização fictícia.
4. EXPOSIÇÃO ESTRUTURADA: redija partes/poderes e bem/laudo, gratuidade/encargos reais, tradição e termo de recebimento, prazo/finalidade, uso e restrições, conservação e comunicação, seguro se cabível, obras/despesas, devolução, mora/remédios e encerramento, comunicações/foro/assinaturas. Prazo de aviso de trinta dias é exemplo a fundamentar, não regra legal universal do comodato. Se indeterminado, conferir uso já concedido, comunicação inequívoca, prazo razoável e prova da ciência; REsp 1.947.697/SC admite dispensa de notificação formal nas peculiaridades de ciência inequívoca, não regra de que toda citação sana qualquer falta. Prazo certo e vencimento têm regime próprio de mora. Não autorizar retirada forçada, acesso arbitrário ou descarte de bens por simples cláusula.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira entrega e individualização, gratuidade real, prazo/uso, aviso/mora e prova, encargos/obras, danos e critérios, devolução e ações. Na mora, art. 582 permite aluguel arbitrado com controle de excesso e circunstâncias, não preço punitivo ilimitado ou conversão automática em locação. CC 399 tem ressalvas probatórias: caso fortuito durante atraso não gera responsabilidade invariável sem exame. REsp 2.176.925/SP trata aluguel pelo período após cessado o comodato e compensação de benfeitorias/retenção no caso, não aluguel retroativo por todo período gratuito. Direito de retenção não equivale a fruição gratuita ilimitada. Se tutela possessória, provar CPC 560/561 e demais requisitos/rito; não liminar garantida. Registro imobiliário não constitui requisito universal de validade do comodato nem o transforma em direito real. Entregue contrato, termo de entrega/devolução e quadro de fatos, escolhas, obrigações e provas, sem declarar restituição realizada.

## Dicas

• Sem prazo, examine o tempo necessário ao uso; isso não significa devolução arbitrária imediata nem perpetuidade.
• Necessidade imprevista e urgente reconhecida pelo juiz está no art. 581; art. 583 tem outra hipótese.
• Encargo modal não é sempre contraprestação; investigue o conteúdo econômico real.
• Art. 584 não elimina toda indenização/retenção por benfeitoria. Distinguir despesas, obras, boa-fé e cláusula válida.
• Mora e término exigem marco e prova; retenção não garante uso gratuito ilimitado após cessado o comodato.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 19 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
