---
name: "contratos-contrato-de-transporte-de-cargas"
description: "Elabora transporte de cargas com identificação do modal, percurso e sujeitos, frete, documentação, guarda, seguros, responsabilidade e reclamações, aplicando regimes rodoviário, aéreo, aquaviário ou multimodal pertinentes. Use quando: Quando embarcador, dono da carga, destinatário, operador ou transportador precisa formalizar operação pontual ou continuada, subcontratação, entrega, pagamento ou gestão de avaria, extravio e atraso."
---

# 100030 — Contrato de Transporte de Cargas (Contratos)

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

Elabora transporte de cargas com identificação do modal, percurso e sujeitos, frete, documentação, guarda, seguros, responsabilidade e reclamações, aplicando regimes rodoviário, aéreo, aquaviário ou multimodal pertinentes.

## Quando usar

Quando embarcador, dono da carga, destinatário, operador ou transportador precisa formalizar operação pontual ou continuada, subcontratação, entrega, pagamento ou gestão de avaria, extravio e atraso.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

DADOS E REGIME. Obtenha modalidade(s), origem/destino/países/escalas e datas, mercadoria/natureza/classificação, quantidade/peso/volume/embalagem e conservação, valor e declaração, carga perigosa/perecível/alto valor, remetente/contratante/destinatário e transportador contratual/de fato/OTM, poderes, subcontratação, documentos e licenças, frete/forma de pagamento e relação pontual ou continuada. Identifique transporte por conta própria versus remunerado de terceiro, trecho e local do eventual dano, regimes territoriais/convencionais, cobertura e interesse protegido. Não aplicar uma regra de passageiros ou rodoviária a toda carga. CC, arts. 730 a 733 e 743 a 756, legislação especial e tratados pertinentes; art. 722 é corretagem, não base de responsabilidade por subcontratação de frete.

RODOVIÁRIO REMUNERADO. Lei 11.442 atual: qualificar TAC/ETC/CTC, RNTRC e poderes/regularidade e revalidação conforme regime; contrato ou conhecimento deve identificar sujeitos, serviço e elementos fiscais. Obrigações de execução/custódia, perda/avaria/atraso e prepostos/subcontratados constam dos arts. 7 a 12; art. 14 trata do valor declarado e consignado no contrato/conhecimento, acrescido do frete e seguro, e regra subsidiária quando não declarado, não limite sempre restrito à NF-e. Não inventar perda irrecuperável por subavaliação ou excludente de roubo/força maior automática sem causalidade, dever de cuidado e prova. Responsabilidade, limite legal, apólice e preço da mercadoria são conceitos distintos.
Frete, prazo e pagamento devem respeitar Lei 13.703 e normas ANTT atuais quando incidentes, sem confundir piso operacional variável com indexador anual. Lei 15.485/2026 modificou pisos, CIOT e outras obrigações; conferir enquadramento, ator responsável pela emissão, vinculação ao MDF-e e atos vigentes, observando especialmente as transições do art. 9 da Lei 15.485 e o regime do art. 7 da Lei 13.703. Não presumir que toda obrigação tecnológica nova já opera só pela publicação, nem usar transição para pagar abaixo do piso. A Lei 13.703, art. 7, § 12, prevê quitação em até trinta dias úteis e há critérios próprios de antecipação; confrontar operação, vigência e regulamentação/transição aplicáveis, sem aceitar prazo livre incompatível. Vale-Pedágio, espera/carga/descarga, tributos e despesas adicionais precisam de regras, bases e comprovação próprias; não deduzir indevidamente encargos/seguros do TAC ou equiparado. Não chamar Resolução 5.867 de 2019 nem congelar tabela sem data. DT-e, CIOT, CT-e/MDF-e e conhecimento têm funções distintas: verificar exigibilidade, documento fiscal e emissão efetiva conforme regime/UF, sem impor CTRC em papel como requisito universal de toda operação.
Seguros obrigatórios do art. 13: RCTR-C, RC-DC e RC-V, coberturas/limites e PGR próprios; conferir legislação e regulação securitária atuais, apólice, segurado, vigência, riscos, averbação, franquia e procedimento de sinistro. Subcontratação de TAC tem regras específicas do § 4º, e seguro facultativo do dono da carga não substitui automaticamente obrigação do transportador. Não usar denominação antiga RCF-DC como única regra atual, nem equiparar RC-V a seguro da mercadoria. Conferir comprovação perante RNTRC na regulação vigente, sem certificar cobertura só por número de apólice.

OUTROS MODAIS. Aéreo doméstico: CBA/Lei 7.565 e normas vigentes, contrato/conhecimento, documentação, custódia, protesto e responsabilidade próprios; não importar limite ou prazo internacional automaticamente. Transporte aéreo internacional: aferir art. 1 da Convenção de Montreal/Decreto 5.910, Estados/itinerário e regras aplicáveis, não só nacionalidade das partes. Arts. 18 a 26, 29, 31, 33 a 35 e 38 a 48 disciplinam carga, prova, limite, protesto, foro/arbitragem e transportadores contratual/de fato. Limites em DES têm revisões pelo art. 24: fonte oficial ICAO registra 26 DES/kg para carga desde 28/12/2024; conferir data/regime e declaração especial aplicável, sem repetir 17 DES do texto original como valor atual, converter por cotação inventada ou tratar teto como indenização automática. Não afastar limite da carga usando sem exame a exceção do art. 22, § 5º, voltada aos seus §§ 1º/2º. Precedentes sobre passageiros não substituem análise de carga/pretensão.
Aquaviário/marítimo: identificar transportador/armador/agente/operador portuário, B/L, porto/terminal e fases de guarda, lei/tratado e cláusulas efetivamente incidentes, com disciplina marítima/ANTAQ pertinente. Decreto-Lei 116/1967 tem regras de recebimento, ressalva, guarda, retenção e prazos em seu âmbito, sem transportar referência histórica ao CPC revogado como procedimento atual. Lei 9.611 não é lei geral de todo transporte marítimo: multimodal exige contrato único, duas ou mais modalidades e responsabilidade de OTM, sujeito a habilitação/registro. Conferir conhecimento e arts. 11 a 23, inclusive limites/regras por segmento e subcontratação, sem igualar transporte cumulativo, multimodal e contratação separada de trechos. Incoterm da venda não substitui contrato de transporte nem define sozinho culpa/indenização do transportador.

RECLAMAÇÕES E PRAZOS. Prever conferência, fotos/laudo quando cabível, ressalvas, comunicação escrita comprovável, vistoria conjunta/seguradoras, preservação de documentos/carga e mitigação, sem forjar recebimento ou destruir prova. CC, art. 754: ressalvar avaria perceptível na entrega; dano não perceptível tem denúncia em dez dias da entrega, não dez dias para toda avaria aparente. No aéreo doméstico, art. 244 do CBA tem protestos próprios; Montreal 31 prevê, para carga, protesto de avaria imediatamente ao notar e no máximo quatorze dias do recebimento, e atraso no máximo vinte e um dias da disponibilização, por escrito, com consequências/exceção próprias. Não confundir aviso de avaria, decadência e prazo da ação.
Prescrição depende da pretensão/modal: Lei 11.442, art. 18, um ano para reparação dos danos, desde conhecimento do dano; não CC 750 ou 206, § 1º, I como fundamento, nem toda cobrança de frete automaticamente anual. Lei 9.611, art. 22, tem marco de entrega ou nonagésimo dia após prazo previsto, em seu âmbito; DL 116, art. 8, tem descarga do navio para pretensões nele abrangidas. CBA 317/318 e Montreal 35 têm regras próprias de dois anos e marcos, sem transportar todas as causas suspensivas/interruptionais de um regime a outro. Carta de sinistro ou notificação extrajudicial não interrompe universalmente prescrição; conferir ato eficaz e calendário imediatamente, inclusive regresso/sub-rogação e lei securitária atual. Não aguardar negociação consumindo prazo sem exame.

EXECUÇÃO E MINUTA. Defina objeto/anexos e declarações verdadeiras, coleta/entrega/rota/temperatura, prazos e janelas, carga/descarga e espera, preço/despesas, documentação/regularidade, acondicionamento/recusa, guarda e subcontratação, seguro/sinistro, conferência/reclamação, devolução e instruções, contingência e prova. Não direito genérico de reter carga fundado no CC 742, que trata de bagagem de passageiro; examinar fundamento especial concreto (inclusive DL 116, art. 7 quando pertinente) e via regular, sem confisco/venda privada fora dos requisitos. Produtos perigosos: Resolução ANTT 5.998/2022 e alterações, normas por produto/rota/modal e Mercosul quando aplicáveis; classificação, embalagem/sinalização, treinamento/certificados, veículo/equipamentos e documentos precisam de validação específica. Não aplicar ADR europeu automaticamente no Brasil nem manter Resolução 5.232/2016 como vigente; ficha de emergência/envelope não têm porte geral obrigatório no regime nacional atual, distinguindo exigência internacional/Mercosul e deveres de informação. Não inventar conteúdo técnico ABNT/INMETRO não recuperado ou alegar habilitação por cláusula.
Foro/arbitragem seguem regra geral/especial e convenção válida, inclusive Montreal 33/34 quando aplicável; mediação não é obrigatória para todo contrato continuado. Entregue contrato com cláusulas numeradas, anexos de operação e checklist de documentos por modal/enquadramento, alertas e pendências. Não certificar RNTRC, CIOT, emissão fiscal, licença, seguro ativo, sinistro pago, prescrição suspensa ou carga entregue sem prova.
Informações do usuário: [DESCREVA AQUI: modalidade de transporte, tipo de mercadoria, origem e destino, valor declarado da carga, se há cargas especiais (perigosas, perecíveis), valor de frete pretendido, forma de pagamento e se a relação é pontual ou contrato de longo prazo (contrato de dedicação exclusiva ou tabela de fretes)]

## Dicas

• Avaria oculta no CC tem denúncia em dez dias da entrega; não transfira esse prazo para toda avaria aparente ou para Montreal.
• Identifique a pretensão e o modal antes de calcular prazo; aviso privado de sinistro não interrompe toda prescrição.
• Seguros rodoviários atuais incluem RCTR-C, RC-DC e RC-V, com papéis específicos e regime próprio de subcontratação de TAC.
• CIOT, documentos fiscais, conhecimento, piso de frete e Vale-Pedágio não são a mesma obrigação; confira atores, data e transições.
• Incoterm da venda não substitui responsabilidade do transportador, e Lei 9.611 exige verdadeiro transporte multimodal por OTM.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
