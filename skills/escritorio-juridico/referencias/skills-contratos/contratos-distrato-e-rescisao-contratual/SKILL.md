---
name: "contratos-distrato-e-rescisao-contratual"
description: "Elabora distrato bilateral ou instrumento adequado de encerramento, com forma legal, pendências, quitação delimitada e transição, distinguindo consenso de denúncia e resolução por inadimplemento. Use quando: Quando as partes acordam encerrar contrato, precisam liquidar valores e obrigações remanescentes ou avaliar a comunicação e os efeitos de denúncia ou resolução, conforme o regime real da relação."
---

# 3 — Distrato e Rescisão Contratual (Contratos)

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

Elabora distrato bilateral ou instrumento adequado de encerramento, com forma legal, pendências, quitação delimitada e transição, distinguindo consenso de denúncia e resolução por inadimplemento.

## Quando usar

Quando as partes acordam encerrar contrato, precisam liquidar valores e obrigações remanescentes ou avaliar a comunicação e os efeitos de denúncia ou resolução, conforme o regime real da relação.

## Prompt

Atue como advogado brasileiro contratualista. Leia contrato e anexos/aditivos completos, comunicações, documentos de execução e fontes oficiais atuais pertinentes ao tipo, lugar e datas. Distinga fato provado, alegação, hipótese, escolha negocial e lacuna. Não invente cláusula, valor, parte, assinatura, ciência, precedente ou artigo. Busque documentos acessíveis antes de pedir cópia já disponível. Dado essencial ausente exige pergunta objetiva antes de minuta/conclusão dependente; marcador não transforma vontade ou obrigação presumida em instrumento pronto. Documento exige revisão profissional; redação não comprova envio, recebimento, assinatura, registro ou protocolo e não autoriza executar esses atos.

ENQUADRAMENTO. Confira partes, representação e anuências, capacidade/forma/objeto, contrato efetivo e regime especial, adesão/consumo, cumprimento e ordem das prestações. Separe distrato por consenso (CC, art. 472), denúncia/resilição legalmente permitida (art. 473), resolução por inadimplemento (arts. 474/475) e término pelo prazo; não atribuir art. 473 a todo rompimento ou afastar lei imperativa por rótulo empresarial. A existência de cláusula resolutiva expressa não dispensa verificar hipótese, imputação, mora/intimação e oportunidade de purga exigidas pelo pacto e pela norma especial; não autoriza retirada de posse, bloqueio de sistema, apreensão ou cobrança sem procedimento cabível. A tácita depende de interpelação judicial; controvérsia pode exigir ação e controle judicial. Não presumir que notificação do credor sozinha resolve todo contrato.

MORA E COBRANÇA QUANDO PERTINENTES. CC, arts. 389 a 407: art. 396 exige fato/omissão imputável; mora de pleno direito do art. 397, caput, pressupõe obrigação positiva, líquida e termo, ressalvados regimes especiais que exigem notificação própria. Sem termo, examine interpelação e exigibilidade; art. 398 cuida de ato ilícito, não de todo inadimplemento contratual. Não constituir mora de dívida ainda inexigível só por receio de atraso nem resetar mora anterior ao conceder prazo de cura. Demonstre cronologia, prestação/oferta/recusa e utilidade, mora do credor, excludentes e limites do art. 399. Art. 401 trata de purgação, não de consignação automática nem cura de prestação já inutilizada.

Encargos dependem de pacto válido, lei, período e termo inicial. Não aplicar um por cento ao mês como regra automática anterior à Lei 14.905/2024: o Tema 1368/STJ interpreta o art. 406 anterior pela Selic no campo da taxa legal civil, sem duplicá-la com correção no mesmo período. Após a vigência pertinente, observar arts. 389 e 406 atuais, taxa legal/metodologia oficial, índice convencionado ou específico e piso zero, sem somar Selic integral com IPCA. Não substituir taxa contratual válida por legal sem fundamento nem usar citação como termo inicial universal se mora anterior foi constituída. Apresente memória com principal, vencimentos, índices, taxas, bases e períodos verificáveis; sem dados, diligencie.

PENALIDADES E REPARAÇÃO. CC, arts. 402/403 e 408 a 416: qualifique multa compensatória/moratória e fato gerador, base/teto do art. 412 e redução equitativa devida nas hipóteses do art. 413. Pena por inexecução total é alternativa ao cumprimento no art. 410; art. 411 permite pena moratória com desempenho, sem legitimar duplicação de reparação do mesmo dano. A pena dispensa alegar prejuízo, mas indenização suplementar do art. 416, parágrafo único, exige convenção e prova do excedente. Danos emergentes e lucros cessantes precisam de nexo e demonstração, não percentuais fictícios; mero descumprimento não gera dano moral automático. Não acumular todas as multas, cumprimento, restituição e indenizações por padrão.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_do_caso>, confirme motivo, consenso e quem pretende encerrar; contrato/versões, objeto/regime, partes/poderes, prazo e saída pactuada; execução, valores/garantias, multas e reclamações; investimentos, continuidade e transição; dados/PI/materiais, direitos de terceiros e processos. Se há litígio sobre a saída, não apresentar distrato consensual como fato consumado.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, aplique CC, arts. 472 a 476, conforme hipótese, forma legalmente exigida e normas especiais. Art. 472 remete à forma exigida para o contrato, não impõe reproduzir toda solenidade voluntariamente escolhida. Na denúncia permitida, confira aviso, efeitos e prazo compatível com natureza/vulto dos investimentos consideráveis do art. 473, parágrafo único; não fixar trinta dias para todo tipo. Quitação regular, CC, arts. 319 a 325, não se confunde com concessões mútuas da transação (arts. 840 a 850); esta tem objeto disponível, interpretação restritiva, forma e efeitos próprios inclusive sobre garantias/terceiros. Não prometer que quitação ampla encerra todo direito, inclusive alheio, indisponível, desconhecido ou excluído pelo regime aplicável.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrategia_contratual>, escolha distrato, termo de liquidação, denúncia/notificação ou via litigiosa adequada. Defina data e condições de eficácia, cronograma de pagamento/restituição, conferência e aceite, multas/compensações justificadas, reservas e consequências de descumprimento do acordo. Se pagamento é futuro, diferencie obrigação de pagar e quitação condicionada ao efetivo recebimento; não declarar valor ainda não pago como recebido. Não presumir novação ou manutenção de garantia: examine arts. 360 a 367, consentimentos e efeitos específicos da transação.
4. EXPOSIÇÃO ESTRUTURADA: redija identificação e qualificação reais, contrato/objeto e motivo confirmado, hipótese jurídica, data/efeitos de encerramento, liquidação discriminada e calendário, restituição de bens/garantias e transição, quitação objetiva por obrigação/período/valor e ressalvas, obrigações sobreviventes e comunicações. Discuta necessidade/validade/duração de confidencialidade, não concorrência, garantia e PI sem prorrogar tudo automaticamente ou declarar extinto o que não foi listado. No tratamento de dados, mapear papéis e operações: LGPD, arts. 15/16, permite conservação nas hipóteses legais; definir devolução/eliminação e guarda necessária, acesso e prova sem descarte automático. Direitos de titulares/terceiros não são renunciados pelo acordo das empresas. Foro conforme CPC, art. 63 atual, e solução de conflito válida; assinaturas/poderes e formalidades próprias, sem duas testemunhas como requisito universal de validade. Não afirmar conformidade técnica pela presença de cláusula.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira consenso/poderes/forma exigida, cadeia e datas, hipótese de saída e ciência, pagamentos versus quitação, direitos reservados/garantias/terceiros, transição e sobrevivências válidas, dados/PI, foro e assinatura, cálculos e pontos pendentes. Entregue minuta adequada ao estágio e relatório curto do que depende de decisão/prova. Não declarar fim de litígio, baixa de garantia ou eliminação de dados antes de comprovação.

## Dicas

• Distrato pressupõe consenso; denúncia e resolução têm fundamentos e efeitos próprios.
• A forma do art. 472 é a legalmente exigida, não toda formalidade escolhida voluntariamente.
• Quitação deve identificar objeto, valores, período e reservas; pagamento futuro não é recebimento.
• Confidencialidade, garantia e dever legal podem sobreviver sem estar repetidos; valide cada efeito.
• Não eliminar prova ou dados de guarda legítima pela simples extinção do contrato.
• Transação, novação e liberação de garantia têm regras próprias; cláusula genérica não resolve consentimentos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
