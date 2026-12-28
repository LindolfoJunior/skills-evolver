---
name: "contratos-notificacao-de-descumprimento-contratual"
description: "Redige notificação de descumprimento com fatos e obrigações comprovados, regime correto de mora, prazo de cura aplicável e consequências juridicamente possíveis, preservando P.A.C.E.F e dados essenciais. Use quando: Quando é preciso exigir prestação, documentar atraso ou defeito, constituir mora quando necessária, oferecer cura ou comunicar intenção de resolução, observados contrato e lei especial antes de eventual demanda."
---

# 5 — Notificacao de Descumprimento Contratual (Contratos)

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

Redige notificação de descumprimento com fatos e obrigações comprovados, regime correto de mora, prazo de cura aplicável e consequências juridicamente possíveis, preservando P.A.C.E.F e dados essenciais.

## Quando usar

Quando é preciso exigir prestação, documentar atraso ou defeito, constituir mora quando necessária, oferecer cura ou comunicar intenção de resolução, observados contrato e lei especial antes de eventual demanda.

## Prompt

Atue como advogado brasileiro contratualista. Leia contrato e anexos/aditivos completos, comunicações, documentos de execução e fontes oficiais atuais pertinentes ao tipo, lugar e datas. Distinga fato provado, alegação, hipótese, escolha negocial e lacuna. Não invente cláusula, valor, parte, assinatura, ciência, precedente ou artigo. Busque documentos acessíveis antes de pedir cópia já disponível. Dado essencial ausente exige pergunta objetiva antes de minuta/conclusão dependente; marcador não transforma vontade ou obrigação presumida em instrumento pronto. Documento exige revisão profissional; redação não comprova envio, recebimento, assinatura, registro ou protocolo e não autoriza executar esses atos.

ENQUADRAMENTO. Confira partes, representação e anuências, capacidade/forma/objeto, contrato efetivo e regime especial, adesão/consumo, cumprimento e ordem das prestações. Separe distrato por consenso (CC, art. 472), denúncia/resilição legalmente permitida (art. 473), resolução por inadimplemento (arts. 474/475) e término pelo prazo; não atribuir art. 473 a todo rompimento ou afastar lei imperativa por rótulo empresarial. A existência de cláusula resolutiva expressa não dispensa verificar hipótese, imputação, mora/intimação e oportunidade de purga exigidas pelo pacto e pela norma especial; não autoriza retirada de posse, bloqueio de sistema, apreensão ou cobrança sem procedimento cabível. A tácita depende de interpelação judicial; controvérsia pode exigir ação e controle judicial. Não presumir que notificação do credor sozinha resolve todo contrato.

MORA E COBRANÇA QUANDO PERTINENTES. CC, arts. 389 a 407: art. 396 exige fato/omissão imputável; mora de pleno direito do art. 397, caput, pressupõe obrigação positiva, líquida e termo, ressalvados regimes especiais que exigem notificação própria. Sem termo, examine interpelação e exigibilidade; art. 398 cuida de ato ilícito, não de todo inadimplemento contratual. Não constituir mora de dívida ainda inexigível só por receio de atraso nem resetar mora anterior ao conceder prazo de cura. Demonstre cronologia, prestação/oferta/recusa e utilidade, mora do credor, excludentes e limites do art. 399. Art. 401 trata de purgação, não de consignação automática nem cura de prestação já inutilizada.

Encargos dependem de pacto válido, lei, período e termo inicial. Não aplicar um por cento ao mês como regra automática anterior à Lei 14.905/2024: o Tema 1368/STJ interpreta o art. 406 anterior pela Selic no campo da taxa legal civil, sem duplicá-la com correção no mesmo período. Após a vigência pertinente, observar arts. 389 e 406 atuais, taxa legal/metodologia oficial, índice convencionado ou específico e piso zero, sem somar Selic integral com IPCA. Não substituir taxa contratual válida por legal sem fundamento nem usar citação como termo inicial universal se mora anterior foi constituída. Apresente memória com principal, vencimentos, índices, taxas, bases e períodos verificáveis; sem dados, diligencie.

PENALIDADES E REPARAÇÃO. CC, arts. 402/403 e 408 a 416: qualifique multa compensatória/moratória e fato gerador, base/teto do art. 412 e redução equitativa devida nas hipóteses do art. 413. Pena por inexecução total é alternativa ao cumprimento no art. 410; art. 411 permite pena moratória com desempenho, sem legitimar duplicação de reparação do mesmo dano. A pena dispensa alegar prejuízo, mas indenização suplementar do art. 416, parágrafo único, exige convenção e prova do excedente. Danos emergentes e lucros cessantes precisam de nexo e demonstração, não percentuais fictícios; mero descumprimento não gera dano moral automático. Não acumular todas as multas, cumprimento, restituição e indenizações por padrão.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_do_caso>, identifique contrato/versão, partes e poderes, obrigação e cláusula precisa, prazo/condição, natureza e datas do descumprimento, documentos e danos, cumprimento/oferta da contraprestação e respostas. Verifique se há mora já constituída, atraso sanável ou perda objetiva da utilidade, culpa/excludentes e conflito de interpretações. Não tomar silêncio como admissão nem assumir ausência de resposta sem conferir fontes acessíveis.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, explique arts. 394 a 401 sem trocar 396 por 397; verifique contrato, regime do objeto e norma especial de intimação, destinatário, endereço/meio, prazo e conteúdo. Notificação prévia não é etapa obrigatória de toda ação. Diferencie constituição em mora, aviso de denúncia, exercício de cláusula resolutiva e mera cobrança; não afirmar resolução consumada sem cumprir requisitos. No compromisso imobiliário com cláusula resolutiva expressa, REsp 1.789.863/MS admite desnecessidade de prévia ação de resolução quando atendidas notificação, oportunidade de purga com decurso sem pagamento e demais condições; não transportar sua conclusão para todo tipo ou dispensar controle judicial.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrategia_notificacao>, escolha objetivo e meio com aptidão jurídica/probatória, oportunidade de saneamento e prazo legal/contratual ou razoável justificado conforme a prestação. Dez a trinta dias não é faixa universal. Determine marco de contagem e dias corridos/úteis com fundamento: CPC, art. 219, não transforma prazo material de aviso em dias úteis. Carta com AR, RTD e meio eletrônico não garantem por si ciência nem equivalência em todo regime; verificar conteúdo, endereço/destinatário, entrega/recusa, autenticidade e regra própria. E-mail enviado, confirmação técnica e leitura humana são fatos distintos.
4. EXPOSIÇÃO ESTRUTURADA: redija local/data reais, notificante e notificado/poderes, contrato e finalidade, fatos em ordem com anexos, obrigação/cláusula e saldo/memória, fundamento aplicável, mora anterior ou ato necessário à sua constituição, prestação/local/forma e prazo de saneamento, e consequências permitidas. Não inserir automaticamente busca e apreensão, bloqueio, execução ou extinção do contrato; indicar medidas cabíveis e condicionadas à persistência/requisitos. Penalidades e perdas observam a base comum, sem dupla reparação; ausência de convenção suplementar não se supre pela notificação. Use tom profissional, sem ameaça criminal ou exposição de dados além do necessário. Se o meio adequado for judicial, preparar pedido próprio dos arts. 726 a 729, sem simular envio extrajudicial já feito.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira partes/contrato, prova de cada fato, imputação e utilidade, marco da mora e norma especial, prazo e contagem, valor/índices/bases e cumulação, consequências compatíveis, destinatário/meio e documentos, pendências e revisão profissional. Entregue texto e roteiro de comprovação, sem afirmar ciência, prescrição interrompida, extinção ou resultado externo. A cobrança extrajudicial pelo credor não interrompe a prescrição por si; analisar hipóteses do CC, art. 202, inclusive reconhecimento inequívoco do devedor, e seus requisitos.

## Dicas

• Mora ex re tem base no art. 397, caput, com seus requisitos; art. 396 cuida da imputabilidade.
• Norma especial pode exigir notificação mesmo com vencimento; identifique o contrato efetivo antes de redigir.
• Prazo de cura não é universalmente de dez, quinze ou trinta dias, nem necessariamente útil.
• AR, cartório e e-mail têm requisitos distintos; guardar conteúdo e prova real do evento relevante.
• Multa moratória com prestação não autoriza toda cumulação com compensatória e danos.
• Carta do credor não interrompe prescrição automaticamente; não prometa efeito pelo simples envio.
• Cláusula resolutiva expressa exige conferir fato gerador e formalidades, sem autorizar autotutela.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
