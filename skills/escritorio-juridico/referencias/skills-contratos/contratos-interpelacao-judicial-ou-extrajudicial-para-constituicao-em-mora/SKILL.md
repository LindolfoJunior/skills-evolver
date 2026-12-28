---
name: "contratos-interpelacao-judicial-ou-extrajudicial-para-constituicao-em-mora"
description: "Prepara interpelação extrajudicial ou pedido judicial para ciência e constituição em mora quando cabível, separando exigibilidade, efeitos moratórios, purgação e requisitos de interrupção da prescrição. Use quando: Quando obrigação exigível sem termo demanda interpelação, é necessária comunicação formal com efeito previsto em lei ou contrato, ou se avalia medida judicial própria para constituição em mora e preservação de direitos."
---

# 100010 — Interpelação Judicial ou Extrajudicial para Constituição em Mora (Contratos)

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

Prepara interpelação extrajudicial ou pedido judicial para ciência e constituição em mora quando cabível, separando exigibilidade, efeitos moratórios, purgação e requisitos de interrupção da prescrição.

## Quando usar

Quando obrigação exigível sem termo demanda interpelação, é necessária comunicação formal com efeito previsto em lei ou contrato, ou se avalia medida judicial própria para constituição em mora e preservação de direitos.

## Prompt

Atue como advogado brasileiro contratualista. Leia contrato e anexos/aditivos completos, comunicações, documentos de execução e fontes oficiais atuais pertinentes ao tipo, lugar e datas. Distinga fato provado, alegação, hipótese, escolha negocial e lacuna. Não invente cláusula, valor, parte, assinatura, ciência, precedente ou artigo. Busque documentos acessíveis antes de pedir cópia já disponível. Dado essencial ausente exige pergunta objetiva antes de minuta/conclusão dependente; marcador não transforma vontade ou obrigação presumida em instrumento pronto. Documento exige revisão profissional; redação não comprova envio, recebimento, assinatura, registro ou protocolo e não autoriza executar esses atos.

ENQUADRAMENTO. Confira partes, representação e anuências, capacidade/forma/objeto, contrato efetivo e regime especial, adesão/consumo, cumprimento e ordem das prestações. Separe distrato por consenso (CC, art. 472), denúncia/resilição legalmente permitida (art. 473), resolução por inadimplemento (arts. 474/475) e término pelo prazo; não atribuir art. 473 a todo rompimento ou afastar lei imperativa por rótulo empresarial. A existência de cláusula resolutiva expressa não dispensa verificar hipótese, imputação, mora/intimação e oportunidade de purga exigidas pelo pacto e pela norma especial; não autoriza retirada de posse, bloqueio de sistema, apreensão ou cobrança sem procedimento cabível. A tácita depende de interpelação judicial; controvérsia pode exigir ação e controle judicial. Não presumir que notificação do credor sozinha resolve todo contrato.

MORA E COBRANÇA QUANDO PERTINENTES. CC, arts. 389 a 407: art. 396 exige fato/omissão imputável; mora de pleno direito do art. 397, caput, pressupõe obrigação positiva, líquida e termo, ressalvados regimes especiais que exigem notificação própria. Sem termo, examine interpelação e exigibilidade; art. 398 cuida de ato ilícito, não de todo inadimplemento contratual. Não constituir mora de dívida ainda inexigível só por receio de atraso nem resetar mora anterior ao conceder prazo de cura. Demonstre cronologia, prestação/oferta/recusa e utilidade, mora do credor, excludentes e limites do art. 399. Art. 401 trata de purgação, não de consignação automática nem cura de prestação já inutilizada.

Encargos dependem de pacto válido, lei, período e termo inicial. Não aplicar um por cento ao mês como regra automática anterior à Lei 14.905/2024: o Tema 1368/STJ interpreta o art. 406 anterior pela Selic no campo da taxa legal civil, sem duplicá-la com correção no mesmo período. Após a vigência pertinente, observar arts. 389 e 406 atuais, taxa legal/metodologia oficial, índice convencionado ou específico e piso zero, sem somar Selic integral com IPCA. Não substituir taxa contratual válida por legal sem fundamento nem usar citação como termo inicial universal se mora anterior foi constituída. Apresente memória com principal, vencimentos, índices, taxas, bases e períodos verificáveis; sem dados, diligencie.

PENALIDADES E REPARAÇÃO. CC, arts. 402/403 e 408 a 416: qualifique multa compensatória/moratória e fato gerador, base/teto do art. 412 e redução equitativa devida nas hipóteses do art. 413. Pena por inexecução total é alternativa ao cumprimento no art. 410; art. 411 permite pena moratória com desempenho, sem legitimar duplicação de reparação do mesmo dano. A pena dispensa alegar prejuízo, mas indenização suplementar do art. 416, parágrafo único, exige convenção e prova do excedente. Danos emergentes e lucros cessantes precisam de nexo e demonstração, não percentuais fictícios; mero descumprimento não gera dano moral automático. Não acumular todas as multas, cumprimento, restituição e indenizações por padrão.

DADOS E FINALIDADE. Recolha partes/representação, contrato e anexos, natureza da obrigação e regime especial, valor ou prestação e contraprestação, prazo/condição/exigibilidade, datas e notificações anteriores, prova de ciência/recusa, encargos, tentativa de pagamento e documentos; endereço/meio válido e objetivo específico: constituir mora, dar ciência, pedir fazer/não fazer, protestar judicialmente para preservar direito ou documentar evento. Se o cliente é devedor buscando purgação/consignação, diagnostique procedimento próprio em vez de assinar interpelação do credor por ele. Obrigação não vencida não se torna inadimplida por mero risco futuro; antecipação depende de fundamento específico.

DISTINÇÕES OBRIGATÓRIAS. CC, arts. 394 a 401: art. 397, caput, exige obrigação positiva/líquida/termo; parágrafo único exige interpelação na falta de termo, conforme exigibilidade e regime. Mora do credor, ausência de imputação e norma especial podem alterar a solução. Data certa não afasta intimação própria exigida para certos efeitos resolutórios/fiduciários. Ciência, prazo para cumprir, constituição em mora, purgação e resolução não são sinônimos; motive data de cada efeito e prazo devido sem afirmar que todo recebimento inicia automaticamente todos os encargos. Não substituir obrigação devida por multa inexequível ou prazo arbitrário.

PRESCRIÇÃO. Analise pretensão, prazo/termo inicial e causas anteriores. CC, art. 202, prevê interrupção uma única vez no regime civil e hipóteses próprias: ato judicial que constitua em mora (V), protestos cabíveis (II/III), despacho que ordena citação com diligência processual (I) e reconhecimento inequívoco do direito pelo devedor, inclusive extrajudicial (VI), entre outras. Uma cobrança extrajudicial unilateral do credor não interrompe por si; resposta do devedor pode ter efeito distinto se satisfizer VI, não pelo mero silêncio/recebimento. Interpelação judicial tem requisitos/finalidade a demonstrar e não é protocolo meramente nominal para salvar qualquer prescrição já consumada. Recontagem do art. 202, parágrafo único, depende do ato e do último ato do processo quando pertinente; CPC, art. 240, impõe requisitos para retroação e diligência. AREsp 3.008.587/RJ, publicado em 27/04/2026, reconheceu no contexto de transporte marítimo interrupção judicial e recontagem do último ato do processo; não transportar prazo ânuo ou peculiaridades para toda dívida ou Fazenda Pública. Regimes especiais exigem leitura própria.

A. VIA EXTRAJUDICIAL. Escolha meio aceito pela regra concreta (inclusive RTD quando adequado), destinatário/endereço, conteúdo, identificação do contrato e documentos; relate exigibilidade, prestação/valor e memória de cálculo, dever e fundamento, prazo/local/modo de atendimento e marco de contagem, consequências condicionadas e contato para resposta. Defina encargos só quando validamente previstos ou legais, com datas/índices/taxas, sem X por cento como se fosse taxa do art. 406. Não prometer que AR, registro, e-mail ou assinatura digital provam leitura humana ou atendem qualquer formalidade especial. Entregue minuta e roteiro probatório, sem enviar ou certificar ciência.

B. VIA JUDICIAL. CPC, arts. 726 a 729: diferencie notificação para ciência (726), interpelação para fazer/não fazer (727) e protesto no que couber (726, § 2º). Verifique interesse, competência concreta, relação jurídica/finalidade lícita e eventual regra especial, com qualificação e documentos, fatos/direito, ato e destinatário precisos e meio requerido. Prévia oitiva do art. 728 ocorre nas hipóteses legais; não inventar citação universal para contestar mérito ou pedir condenação/expropriação neste expediente de comunicação. Edital exige fundamento e requisitos do art. 726, § 1º, não endereço apenas desconhecido sem diligência. Peça deferimento, realização e comprovação/entrega dos autos conforme art. 729, com valor da causa justificado pelo conteúdo/proveito e regras locais atuais, sem impor automaticamente valor integral de toda prestação. Se houver resistência litigiosa a cobrança/resolução, avalie ação apropriada; este procedimento não certifica existência, liquidez ou procedência do crédito.

CONFERÊNCIA. Separe documento extrajudicial e petição, sem entregar alternativas contraditórias como peça única. Confira finalidade, obrigação/marcos, norma/meio/destinatário, prazo e conteúdo, cálculos e encargos, eventual efeito interruptivo e causa anterior, pedidos limitados ao rito e prova de cumprimento. Art. 401 permite oferta da prestação e prejuízos nas condições legais; não afirmar quitação/consignação/continuidade do contrato por mero oferecimento informal. Registre pendências e necessidade de revisão antes do ato; não declarar protocolo, ciência ou interrupção efetiva sem evidência.

## Dicas

• Art. 397 pressupõe exigibilidade e seus requisitos; prazo certo não exclui intimação especial para outro efeito.
• Cobrança extrajudicial do credor e reconhecimento inequívoco do devedor têm efeitos distintos no art. 202.
• Ato judicial apto a constituir mora pode interromper prescrição; o nome da petição ou protocolo sozinho não garante o resultado.
• Oitiva prévia do art. 728 é específica, sem contestação/condenação universal nos arts. 726 a 729.
• Não trate taxa do art. 406 como percentual mensal fixo nem data de ciência como marco universal.
• Purgação, consignação e comunicação de cobrança são providências próprias, com requisitos e prova distintos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
