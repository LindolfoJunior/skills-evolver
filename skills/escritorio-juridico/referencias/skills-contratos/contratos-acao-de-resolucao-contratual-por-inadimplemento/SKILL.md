---
name: "contratos-acao-de-resolucao-contratual-por-inadimplemento"
description: "Estrutura ação de resolução por inadimplemento com prova da gravidade e da contraprestação, restituições e reparação cabíveis, competência e cálculos adequados ao contrato e ao período. Use quando: Quando o descumprimento justifica desfazer o vínculo e é necessária tutela judicial para resolução ou seus efeitos, após conferir cláusula resolutiva, regime especial, mora e alternativas de cumprimento."
---

# 100001 — Ação de Resolução Contratual por Inadimplemento (Contratos)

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

Estrutura ação de resolução por inadimplemento com prova da gravidade e da contraprestação, restituições e reparação cabíveis, competência e cálculos adequados ao contrato e ao período.

## Quando usar

Quando o descumprimento justifica desfazer o vínculo e é necessária tutela judicial para resolução ou seus efeitos, após conferir cláusula resolutiva, regime especial, mora e alternativas de cumprimento.

## Prompt

Atue como advogado brasileiro contratualista. Leia contrato e anexos/aditivos completos, comunicações, documentos de execução e fontes oficiais atuais pertinentes ao tipo, lugar e datas. Distinga fato provado, alegação, hipótese, escolha negocial e lacuna. Não invente cláusula, valor, parte, assinatura, ciência, precedente ou artigo. Busque documentos acessíveis antes de pedir cópia já disponível. Dado essencial ausente exige pergunta objetiva antes de minuta/conclusão dependente; marcador não transforma vontade ou obrigação presumida em instrumento pronto. Documento exige revisão profissional; redação não comprova envio, recebimento, assinatura, registro ou protocolo e não autoriza executar esses atos.

ENQUADRAMENTO. Confira partes, representação e anuências, capacidade/forma/objeto, contrato efetivo e regime especial, adesão/consumo, cumprimento e ordem das prestações. Separe distrato por consenso (CC, art. 472), denúncia/resilição legalmente permitida (art. 473), resolução por inadimplemento (arts. 474/475) e término pelo prazo; não atribuir art. 473 a todo rompimento ou afastar lei imperativa por rótulo empresarial. A existência de cláusula resolutiva expressa não dispensa verificar hipótese, imputação, mora/intimação e oportunidade de purga exigidas pelo pacto e pela norma especial; não autoriza retirada de posse, bloqueio de sistema, apreensão ou cobrança sem procedimento cabível. A tácita depende de interpelação judicial; controvérsia pode exigir ação e controle judicial. Não presumir que notificação do credor sozinha resolve todo contrato.

MORA E COBRANÇA QUANDO PERTINENTES. CC, arts. 389 a 407: art. 396 exige fato/omissão imputável; mora de pleno direito do art. 397, caput, pressupõe obrigação positiva, líquida e termo, ressalvados regimes especiais que exigem notificação própria. Sem termo, examine interpelação e exigibilidade; art. 398 cuida de ato ilícito, não de todo inadimplemento contratual. Não constituir mora de dívida ainda inexigível só por receio de atraso nem resetar mora anterior ao conceder prazo de cura. Demonstre cronologia, prestação/oferta/recusa e utilidade, mora do credor, excludentes e limites do art. 399. Art. 401 trata de purgação, não de consignação automática nem cura de prestação já inutilizada.

Encargos dependem de pacto válido, lei, período e termo inicial. Não aplicar um por cento ao mês como regra automática anterior à Lei 14.905/2024: o Tema 1368/STJ interpreta o art. 406 anterior pela Selic no campo da taxa legal civil, sem duplicá-la com correção no mesmo período. Após a vigência pertinente, observar arts. 389 e 406 atuais, taxa legal/metodologia oficial, índice convencionado ou específico e piso zero, sem somar Selic integral com IPCA. Não substituir taxa contratual válida por legal sem fundamento nem usar citação como termo inicial universal se mora anterior foi constituída. Apresente memória com principal, vencimentos, índices, taxas, bases e períodos verificáveis; sem dados, diligencie.

PENALIDADES E REPARAÇÃO. CC, arts. 402/403 e 408 a 416: qualifique multa compensatória/moratória e fato gerador, base/teto do art. 412 e redução equitativa devida nas hipóteses do art. 413. Pena por inexecução total é alternativa ao cumprimento no art. 410; art. 411 permite pena moratória com desempenho, sem legitimar duplicação de reparação do mesmo dano. A pena dispensa alegar prejuízo, mas indenização suplementar do art. 416, parágrafo único, exige convenção e prova do excedente. Danos emergentes e lucros cessantes precisam de nexo e demonstração, não percentuais fictícios; mero descumprimento não gera dano moral automático. Não acumular todas as multas, cumprimento, restituição e indenizações por padrão.

DADOS E DIAGNÓSTICO. Obtenha qualificação/poderes e interesse da parte representada; contrato, todos os anexos/aditivos e regime, objeto/valor/prazo, obrigação descumprida, cronologia, pagamentos/entregas e contraprestação, notificações/ciência e prazo, respostas e processos/arbitragem; utilidade da prestação, danos comprováveis, cláusulas penais e garantias, posse/uso e restituições desejadas, urgência/provas e valor econômico. Falta essencial impede afirmar inadimplemento absoluto ou pedido líquido por dado inventado.

CABIMENTO. CC, arts. 474/475/476 e boa-fé: diferencie cumprimento, resolução e efeitos declaratórios/liquidatórios de contrato já resolvido validamente. Fundamente gravidade, imputação e interesse, cumprimento ou oferta do autor e exceções defensivas; eventual adimplemento substancial exige enquadramento do tipo e jurisprudência, não percentual fixo nem aplicação a todo contrato fiduciário. A existência de cláusula resolutiva expressa pode afastar necessidade de prévia ação constitutiva quando requisitos legais/contratuais estão atendidos, sem afastar acesso judicial para controvérsias e efeitos. Não fabricar cláusula expressa ou dispensar notificação especial. Tema 1095/STJ: no recorte de compra e venda de imóvel com alienação fiduciária registrada e inadimplemento do devedor devidamente constituído em mora, observar a Lei 9.514/1997; não dizer que resolução judicial só cabe se houver discussão da dívida ou estender rito a todo negócio sem registro/pressupostos. Outros motivos de desfazimento, inclusive inadimplemento do fornecedor, requerem análise própria.

COMPETÊNCIA E RITO. Examine matéria/pessoas/território, convenção arbitral válida, consumo e regras especiais; CPC, arts. 46/47/63, conforme pedidos. Foro de eleição precisa de requisitos e pertinência atuais; ação contratual pessoal sobre imóvel não é automaticamente ação real, e eventual pedido possessório tem regra própria. Não usar sessenta salários mínimos como fronteira universal da vara cível: competência dos diferentes juizados depende de lei, partes, matéria, valor e adequação da prova, a conferir no caso. Reclamação no Procon não substitui jurisdição ou condição geral de acesso. Petição inicial cumpre CPC, arts. 319/320, com documentos disponíveis e esclarecimento das lacunas.

FUNDAMENTAÇÃO E PEDIDOS. Narre fatos demonstrados, cláusulas e mora, materialidade do descumprimento e por que se pretende resolver em vez de exigir cumprimento. Conecte CC, arts. 389/395/402/403 e 408 a 416, às provas; dano moral não decorre automaticamente da frustração. Pedidos coerentes: resolução quando necessária ou declaração de efeito já ocorrido, restituições recíprocas conforme regime/execução, datas e compensações justificadas, valores pagos/saldos, entrega/posse quando cabível pela via própria, pena ou danos legalmente cumuláveis, encargos com marcos e regime temporal, citação, provas pertinentes, custas/honorários e opção sobre conciliação. Não devolver tudo sem avaliar utilidade/prestações consumidas nem somar restituição, valor integral do contrato e mesma perda em duplicidade. Cumprimento pode ser pedido alternativo/subsidiário tecnicamente compatível, sem afirmar simultaneamente obrigações incompatíveis como principais.

VALOR DA CAUSA E URGÊNCIA. CPC, art. 292, II: valor do ato ou de sua parte controvertida; conjugue incisos V a VIII conforme indenização, cumulação/alternatividade/subsidiariedade e benefício econômico, com memória e sem soma automática do contrato inteiro mais toda verba de qualquer espécie. Art. 327 exige compatibilidade/juízo/procedimento. Art. 300 exige probabilidade e perigo concretos, reversibilidade e eventual caução; receio abstrato de dissipação não basta. Proponha tutela adequada e proporcional, com fatos/documentos, sem bloqueio patrimonial automático. Especifique provas e controvérsias; perícia apenas quando questão técnica justificar, sem afirmar que toda liquidação exige perícia.

ENTREGA. Petição organizada em identificação/competência, fatos, cabimento/fundamentos e aplicação, urgência se comprovada, pedidos certos/compatíveis, valor da causa e memória, provas/documentos e requerimentos. Conferência final de partes, causa de pedir, atos prévios, pedido versus regime, penalidades/encargos e dupla contagem, prescrição e riscos/pendências. Não inventar OAB, assinatura, protocolo ou êxito.

## Dicas

• Resolução judicial e liquidação de contrato já resolvido são situações distintas; confira a necessidade e os pedidos.
• Não fixe competência em sessenta salários mínimos para toda ação contratual.
• Tema 1095 tem recorte próprio de garantia fiduciária registrada e mora; não torna toda controvérsia extrajudicial exclusiva.
• Tema 1368 afasta um por cento mensal legal automático no período anterior à Lei 14.905.
• Valor da causa pode ser o ato ou parte controvertida e segue regras de cumulação, sem dupla contagem.
• Dano moral, lucros cessantes, tutela e perícia dependem de fundamento/prova, não acompanham toda resolução.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
