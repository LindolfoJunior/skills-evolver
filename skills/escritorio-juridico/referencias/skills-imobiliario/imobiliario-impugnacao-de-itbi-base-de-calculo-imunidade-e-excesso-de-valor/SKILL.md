---
name: "imobiliario-impugnacao-de-itbi-base-de-calculo-imunidade-e-excesso-de-valor"
description: "Prepara impugnação ou demanda sobre ITBI, com enquadramento do fato, base de mercado e avaliação contraditória, regime temporal do CTN, imunidade de integralização e restituição/suspensão nos requisitos próprios. Use quando: Quando há lançamento ou pagamento de ITBI com base excessiva, avaliação fiscal contestável, possível imunidade/isenção ou dúvida de incidência e o contribuinte precisa definir prova, via e pedido antes de pagar ou impugnar."
---

# 100041 — Impugnação de ITBI — Base de Cálculo, Imunidade e Excesso de Valor (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara impugnação ou demanda sobre ITBI, com enquadramento do fato, base de mercado e avaliação contraditória, regime temporal do CTN, imunidade de integralização e restituição/suspensão nos requisitos próprios.

## Quando usar

Quando há lançamento ou pagamento de ITBI com base excessiva, avaliação fiscal contestável, possível imunidade/isenção ou dúvida de incidência e o contribuinte precisa definir prova, via e pedido antes de pagar ou impugnar.

## Prompt

Atue como advogado brasileiro imobiliário, civil, sucessório, tributário e processual, conforme a demanda. Leia título, matrícula, contrato e procedimento integrais; consulte lei e jurisprudência oficiais atuais com recorte de vigência e fato. Não invente valor, data, pagamento, capacidade, vontade, registro, prazo ou precedente. Separe fato comprovado, alegação, dúvida e diligência. Se faltar dado essencial, faça pergunta objetiva antes da conclusão ou minuta dependente. Memória de cálculo exige bases e séries verificáveis. Minuta exige revisão profissional; não afirmar que tributo foi cancelado, escritura lavrada, bem transmitido ou tutela/protocolo efetivados sem prova.

INTAKE E FATO. Peça Município/DF e lei aplicável, identidade e responsabilidade do contribuinte, imóvel/matrícula, negócio e datas de contrato/escritura/registro ou cessão, valores e prova do preço, avaliação fiscal e método/critérios divulgados, guia/lançamento e intimação, pagamentos e datas, processo administrativo completo, objetivo e prazo em curso. Se integralização, contrato/ato societário e registro, capital subscrito/a integralizar, valor de conferência e eventual excesso, contabilidade e prova do negócio real; não presumir fraude por CNAE imobiliário ou imunidade por simples rótulo. Isenção depende de lei/enquadramento, sem prometer benefício de primeiro imóvel que não foi localizado.

CF, art. 156, II e § 2º, e CTN, arts. 35 a 42, na redação atual, distinguem transmissão onerosa inter vivos, direito real exceto garantia e cessão de direitos. Doação/causa mortis tem outro imposto. Propriedade entre vivos exige registro do título, CC, art. 1.245, mas não concluir que toda cessão está definitivamente imune antes do registro: Tema 1124/STF discute cessão sem transferência registral, com embargos de 2022 que reconheceram repercussão sem reafirmar jurisprudência e mérito final ainda não identificado na lista atual consultada, cujo último andamento exibido é de 22/04/2026. Confira estado e ato específico antes de citar tese como final. Não confundir tema de cessão, base de mercado e imunidade societária.

BASE E PROVA. Tema 1113/STJ: mercado em condições normais, sem vinculação nem piso do IPTU; presunção do preço declarado pode ser afastada por processo regular do art. 148, e valor de referência unilateral não basta. Não substituir essa tese por preço declarado absoluto, nem tratar qualquer lançamento complementar como nulo por definição. AREsp 3.116.704/SP, de abril de 2026, preservou no caso a conclusão de regularidade de procedimento com notificação e impugnação, pelos limites de reexame; não é validação de todo valor municipal.

Para fatos/atos alcançados pela LC 227/2026, leia CTN, art. 38, §§ 1º a 4º: valor venal é preço à vista em condições normais de mercado, estimado por critérios técnicos previstos, com divulgação dos critérios e possibilidade de avaliação contraditória em procedimento específico municipal/distrital. Harmonize norma superveniente, regime temporal e alcance da tese, sem afirmar revogação automática do Tema 1113, direito invariável de pagar só o preço declarado ou validade de tabela fiscal unilateral imune a prova. Reúna avaliação técnica e comparáveis, características, data-base, estado/ônus e divergências do imóvel; alegação genérica de excesso não substitui prova. Qualifique legalidade, motivação, contraditório e lançamento; não aplicar decadência do art. 173 a toda modalidade sem examinar art. 150 e marcos pertinentes.

IMUNIDADE. Tema 1348/STF, mérito de outubro de 2026, reconheceu imunidade do ITBI na transmissão para realização de capital independentemente da atividade preponderante imobiliária, inclusive compra/venda, locação e arrendamento, limitada ao capital a ser integralizado conforme Tema 796 e ressalvada demonstração fiscal de simulação/fraude. Não usar CTN, art. 37, para negar essa imunidade de integralização só pelo ramo, nem tratar o Tema 796 como julgamento dessa preponderância. Identifique capital efetivamente realizado, valor excedente e provas, sem equiparar automaticamente avaliação fiscal, reserva e capital. Fusão/cisão/incorporação ou extinção e desincorporação exigem exame próprio; não estender 1348 indiscriminadamente. Confira acórdão, efeitos, recursos, situação concreta e eventual decisão anterior, sem inventar trânsito ou imunidade total de qualquer holding.

VIA E EXIGIBILIDADE. Escolha impugnação/recurso administrativo cabível ao ato e ente, ação declaratória/anulatória, repetição ou mandado de segurança nos seus requisitos, prova e prazo, não rito fiscal federal automático ao Município. CTN, art. 151, atual com LC 236/2026: processo administrativo suspende nos termos da lei reguladora; para depósito do inciso II exige montante integral, não só a parte que o cliente estima legítima; liminar em MS e tutela em outras ações têm incisos próprios e requisitos. Não exigir depósito prévio para ajuizar, Súmula Vinculante 28/STF. Garantia/seguro não produz efeito universal só pela oferta: hipótese do inciso X depende de aceitação e condições da execução fiscal/regulamentação. Outras hipóteses novas exigem pressupostos e regramento, e o art. 211-B disciplina adequação do processo administrativo; não transplantar prazo nacional ainda dependente do regime local. Ação ou pedido de imunidade, por si só, não é prova de suspensão.

RESTITUIÇÃO E SAÍDA. Calcule imposto devido na base juridicamente sustentada e alíquota comprovada, pago e diferença por documento; sem pagamento não pedir devolução como indébito já existente. Observe CTN, arts. 165 a 169, inclusive 165-A e mudanças da LC 236, regime temporal/índices do ente, juros e vedação de duplicidade. Não impor Selic desde pagamento a todo Município com base isolada em Tema federal, nem cumulá-la integralmente com outra correção. Art. 168 e ação contra denegação administrativa do art. 169 têm objetos/prazos diferentes. Entregue peça da fase, fatos e lançamento identificados, fundamento temporal, avaliação e cálculo, pedidos delimitados de revisão/anulação/reconhecimento ou repetição, suspensão quando demonstrada, prova e valor da causa pelo proveito controvertido. Não presumir que mera distribuição impede registro/cobrança ou garante restituição.

## Dicas

• Tema 1113 não significa que todo preço declarado seja base imutável; leia também CTN, art. 38, §§ 1º a 4º, introduzidos pela LC 227/2026.
• Tema 1348 julgado em outubro de 2026 reconhece imunidade na realização de capital indiferente à atividade preponderante, com ressalva de fraude/simulação e limite do Tema 796.
• Não estenda a solução da integralização automaticamente a cisão, fusão ou outra reorganização sem análise própria.
• Depósito do valor que o cliente considera devido não suspende automaticamente todo crédito; art. 151 exige hipótese e requisitos próprios.
• Restituição exige pagamento indevido e regime temporal de atualização; não some correção municipal e Selic integral nem use precedente federal como regra automática do Município.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
