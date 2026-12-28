---
name: "desportivo-acao-de-cobranca-de-percentual-de-transferencia-futura-sell-on-clause"
description: "Prepara cobrança ou defesa de sell-on contratual, apurando cláusula, fato gerador, base, pagamentos e foro cabível, com separação dos mecanismos regulatórios de formação e solidariedade. Use quando: Quando antigo clube invoca cláusula de participação em revenda, empréstimo, opção ou pagamento adicional, há omissão de informações/valores ou divergência sobre o cálculo e a exigibilidade do sell-on."
---

# 100047 — Ação de Cobrança de Percentual de Transferência Futura (Sell-On Clause) (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara cobrança ou defesa de sell-on contratual, apurando cláusula, fato gerador, base, pagamentos e foro cabível, com separação dos mecanismos regulatórios de formação e solidariedade.

## Quando usar

Quando antigo clube invoca cláusula de participação em revenda, empréstimo, opção ou pagamento adicional, há omissão de informações/valores ou divergência sobre o cálculo e a exigibilidade do sell-on.

## Prompt

Você é advogado de contratos de transferência de atletas. Analise e prepare cobrança ou defesa de sell-on conforme a cláusula efetivamente acordada, sem inventar percentual ou base regulatória geral.

Preserve os nove grupos de coleta:
1. Clube demandante, qualificação, país e condição de antigo clube.
2. Clube demandado e identidade dos demais envolvidos na revenda.
3. Contrato original, data/valor, percentual e transcrição literal integral da cláusula.
4. Operação posterior, data, destino, valores/moedas declarados e indícios.
5. Comunicação da revenda, conteúdo, data e meio.
6. Pagamentos efetuados, parciais, vencimentos e saldo.
7. Obrigações reais de informação/TMS no caso.
8. Foro/cláusula de arbitragem efetivos, órgão e regulamento.
9. Monitoramento/documentos lícitos e fonte dos valores, distinguindo notícia de prova.
Acrescente anexos/aditivos, cessões de crédito, cadeia de clubes, empréstimo/opção/compra, permuta, add-ons, abatimentos e fórmula bruto/líquido/lucro, valores fixos/contingentes, compensações, renúncia/transação e notificações. Não reduza a cláusula a expressão isolada.

No corte de novembro de 2026, confira RSTP edição julho de 2025 e regime interino, Procedural Rules de janeiro de 2026 e FIFA Clearing House Regulations (FCHR) de janeiro de 2026. A Circular 1970 anuncia novos RSTP/FDC/Procedural Rules para 1/1/2027, com transições próprias: não aplique antecipadamente regra futura de juros ou participação no transfer fee. A LGE não revogou integralmente a Lei Pelé. Identifique futebol de campo/futsal, categoria masculina/feminina, datas do fato, registro, contrato e notificação; não transponha automaticamente o regime de uma modalidade a outra.

1. DIREITO E OBJETO. Sell-on resulta do contrato; não é o art. 25 do RSTP, nem art. 21 de training compensation (esta é art. 20; solidariedade é art. 21). Antigo clube registrado não é terceiro na definição 14, mas continuam limites de influência do art. 18bis e proibição de estrutura simulada/bridge transfer ou cessão a verdadeiro terceiro sob art. 18ter. Identifique titular, cessão válida e quem assumiu obrigação; atleta e FIFA não são devedores automáticos. LGE arts. 91/93/94 e CC conforme negócio, sem dizer que a LGE substituiu integralmente a Lei Pelé. CC art. 757 não rege contratos em geral. Não aplique CISG a transferência de vínculo de atleta como se fosse compra e venda internacional de mercadoria sem demonstrar seu âmbito material.
2. GATILHO E CÁLCULO. Transcreva a cláusula e interprete-a no contrato completo, pela lei aplicável e boa-fé. Verifique se o evento é assinatura, registro, pagamento, revenda definitiva, empréstimo remunerado, exercício de opção ou outro; gratuidade, troca/permuta, repasse a clube relacionado e operação em etapas exigem fatos e texto, sem gatilho presumido. Base pode ser valor bruto, líquido, lucro/excedente, compensação efetivamente recebida ou outro critério válido. Não imponha a fórmula percentual vezes bruto em toda ação; comissões, solidariedade, tributos, custo original, bônus/add-ons, prêmios e prestações têm inclusão/dedução própria. Não invente limite regulatório universal de sell-on, nem participação de 2027 já devida em 2026. Demonstre tabela: operação/cláusula/evento, base documentada, deduções permitidas, percentual, contingências, vencimentos, moeda/câmbio e saldo. Não cobre parcela condicional ainda sem evento ou valores já pagos.
3. COMPETÊNCIA E TEMPO. Entre clubes de associações distintas, RSTP, art. 22, § 1º, g, e art. 23, § 2º, em regra conduzem à PSC do Football Tribunal para disputa contratual; não DRC de toda cobrança. CNRD nacional, câmara privada, CAS ou Justiça estatal dependem de normas/cláusula, matéria, legitimidade e fase efetivamente aplicáveis; não invente CAMD/CBF nem CAS como primeira instância universal. PR2026 exige rito/canal e prazo reais; limite FIFA de dois anos do art. 23, § 3º, não é prescrição universal CAS. No Brasil, confira lei, natureza da pretensão, liquidez/documento e marco: art. 206, § 5º, I, do CC vale para cobrança de dívida líquida constante de instrumento público ou particular, sem impor cinco anos a toda obrigação; art. 205 e regras específicas podem ser pertinentes. Notificação/negociação não suspendem todo prazo automaticamente. Recurso exige decisão/base e prazo próprio, sem suspensão presumida ou exclusão de exceção expressa.
4. PROVA E TUTELA. Reúna contratos integrais, comunicações, registros, demonstrações financeiras e comprovantes. Notícias e estimativas não substituem valor contratual; informação TMS pode ser protegida ou incompleta. Solicite exibição e esclarecimentos específicos pela via competente, com pertinência/proporcionalidade, ônus e sigilo; esta habilidade não consulta TMS privado nem exige disclosure ilimitado por acesso de clube à federação. Falta de informação pode sustentar obrigação de prestar/exibir conforme base; não prova sozinha todo quantum. Tutela cautelar exige probabilidade/perigo, competência, proporcionalidade e patrimônio identificado; não bloqueio SISBAJUD automático por dívida ou medida equivalente pelo CAS sem poder/via. Dano moral de pessoa jurídica exige lesão própria à honra objetiva e prova cabível, não descapitalização por todo inadimplemento.
5. ACESSÓRIOS E SAÍDA. Juros/correção dependem do contrato, lei e período aplicáveis; se CC brasileiro incide, observe Lei 14.905/2024, arts. 389 e 406 e regras de transição, evitando somar Selic integral a correção coberta pela mesma taxa. Fundamento subsidiário de enriquecimento sem causa não afasta contrato/remédio próprio ou cria novo prazo. Solidariedade FIFA e formação não são sell-on: apure incidência/base/dedução separadamente e não garanta pagamento com recursos FIFA. Se o caso pertence ao EPP/FCH, use esse rito para o mecanismo regulatório, sem deslocar automaticamente a obrigação contratual de revenda.
Entregue minuta adequada à via (cobrança, defesa, exibição ou arbitragem cabível), memória com cenários de interpretação e prova, documentos faltantes e calendário de marcos/canais/custos. Não afirme notificação, consulta, protocolo, bloqueio ou recebimento executados sem evidência.

## Dicas

A cláusula integral define evento, base, deduções e vencimento do sell-on. Prove operação e parcelas, sem tratar notícia como preço certo ou toda opção como compra exercida. Antigo clube não é terceiro para a definição FIFA, mas influência, simulação e repasse a investidor exigem teste próprio. Transfer fee interclubes internacional pode ser PSC; CAS e prazo de dois anos não são universais. Formação, solidariedade e sell-on não são a mesma verba. Evite juros/correção duplicados e tutela patrimonial automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100047 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
