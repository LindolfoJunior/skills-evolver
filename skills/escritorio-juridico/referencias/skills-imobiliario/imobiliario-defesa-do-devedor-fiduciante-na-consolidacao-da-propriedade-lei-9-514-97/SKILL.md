---
name: "imobiliario-defesa-do-devedor-fiduciante-na-consolidacao-da-propriedade-lei-9-514-97"
description: "Analisa defesa do fiduciante diante de mora, consolidação ou leilão, com prova das intimações, regime residencial e temporal, purgação/preferência e tutela compatível com a fase. Use quando: Quando o devedor ou terceiro fiduciante recebe intimação de mora, descobre consolidação ou leilão e precisa conferir valores e regularidade e escolher pagamento, negociação ou medida judicial antes do ato lesivo."
---

# 100002 — Defesa do Devedor Fiduciante na Consolidação da Propriedade (Lei 9.514/97) (Imobiliário)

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

Analisa defesa do fiduciante diante de mora, consolidação ou leilão, com prova das intimações, regime residencial e temporal, purgação/preferência e tutela compatível com a fase.

## Quando usar

Quando o devedor ou terceiro fiduciante recebe intimação de mora, descobre consolidação ou leilão e precisa conferir valores e regularidade e escolher pagamento, negociação ou medida judicial antes do ato lesivo.

## Prompt

Atue como advogado brasileiro de direito imobiliário, bancário e processual civil. Leia contrato, aditivos e provas integrais e consulte legislação e jurisprudência oficiais atuais, distinguindo a norma vigente na data dos atos, o regime contratual e os direitos já consolidados. Não invente valores, datas, recebimentos, cálculo, citação, registro ou precedente. Separe fatos documentados, alegações e diligências. Se faltar dado essencial, formule pergunta objetiva e suspenda a conclusão ou minuta dependente. Cálculos exigem séries oficiais e memória verificável; não transforme exemplo em débito real. Entrega é minuta para revisão profissional, sem alegar tutela, averbação, assinatura ou protocolo realizado.

PROCESSO E PROVA. Competência decorre das partes e interesse jurídico efetivo, CF, art. 109, e Súmula 150/STJ, não da simples origem FGTS ou SBPE: presença da CEF como empresa pública difere de banco privado ou sociedade de economia mista. Identifique legitimidade, representação, foro, fase, prevenção, ações anteriores e pedidos compatíveis. Nos pedidos revisionais de empréstimo/financiamento, discrimine obrigações controvertidas e quantifique o incontroverso, mantendo seu pagamento no tempo e modo contratados (CPC, art. 330, §§ 2º e 3º). Pedido de revisão, depósito parcial ou oferta do que o devedor entende devido não suspende automaticamente mora, negativação, consolidação ou leilão; Súmula 380/STJ. Tutela exige probabilidade, perigo concreto, reversibilidade e alcance adequado ao ato e terceiro afetado. Prove urgência e não prometa deferimento. Ônus da prova e eventual inversão/distribuição dinâmica exigem pressupostos, não dispensam prova mínima; perícia deve ser justificada pela controvérsia técnica.

DEFESA CONCRETA. Comece solicitando contrato/aditivos, matrícula atual e inteiro teor do procedimento, identidade e poderes de devedor/terceiro fiduciante/credores, finalidade, parcelas e pagamentos, carência, intimações e certidões, endereços físico/eletrônico informados e alterações, consolidação, ITBI, editais e comunicações de datas/horários/locais dos leilões, avaliação, eventual lance e transferência, posse e demandas existentes. Construa linha do tempo e prazo útil para a providência. Sem documentos essenciais não conclua nulidade nem redija narrativa como se conhecesse o procedimento.

Confronte cada possível vício com regra vigente, prova, prejuízo e consequência: destinatário omitido, valor indevido, intimação irregular, edital prematuro ou falta de comunicação dos leilões não são a mesma alegação. Verifique se ainda cabe pagamento para convalidação ou preferência e qual seu preço real; não confunda preferência com simples depósito de prestações atrasadas. Classifique regime de saldo e risco de cobrança remanescente, e se há direito à sobra.

Escolha via compatível: ação com pedidos de declaração/anulação e tutela delimitada, consignação quando cabível e suficiente, defesa em demanda possessória ou execução, negociação, impugnação registral no limite da atribuição. Não proponha mandado de segurança universal contra banco privado ou atos que exigem dilação probatória. Se imóvel vendido/posse reclamada, considere terceiros, art. 30 e pedidos de perdas e danos ou tutela efetivamente cabíveis. Não afirme que liminar já impediu o leilão por ter sido requerida.

Entregue parecer de riscos e providência ou, se apto, minuta com cronologia, matrícula/título, partes necessárias, fatos provados, vícios individualizados, regra/precedente delimitado, tutela ao ato ainda evitável, pedidos em letras coerentes, valor da causa, cálculo/documentos e checklist de prazo/serviço. Não usar tese genérica de inconstitucionalidade já afastada pelo Tema 982 nem ocultar mora efetiva do cliente.
REGIME FIDUCIÁRIO. Verifique registro constitutivo, matrícula atual, cadeia de cessões, obrigação garantida, fiduciante/devedor e eventual terceiro fiduciante, finalidade do financiamento, datas de contrato/aditivos, intimação, purgação, consolidação e leilões. A garantia não é exclusiva de banco nem do SFI. Lei 9.514, arts. 22 a 30, com alterações das Leis 13.465/2017, 14.620/2023 e 14.711/2023, exige exame temporal; não transplante todo regime novo para ato perfeito anterior nem congele todo procedimento pela data do contrato. Tema 982/STF reconheceu a constitucionalidade do procedimento extrajudicial, sem validar vício concreto ou retirar controle jurisdicional.

MORA E INTIMAÇÃO. Art. 26: carência contratual; na ausência, quinze dias do § 2º-A; intimação para satisfazer em quinze dias prestação vencida e as que vencerem até o pagamento, encargos contratuais e legais, condomínio e despesas cabíveis, com memória discriminada. Não invente honorários ou tarifas por percentual obrigatório inexistente. Intimação pessoal e formas substitutivas dependem dos requisitos legais. Hora certa exige diligências e suspeita motivada de ocultação; regra de portaria é contextual. Edital exige certidões e condições dos §§ 4º a 4º-C; se houver contato eletrônico fornecido, observe envio prévio com antecedência mínima de quinze dias à intimação editalícia. RTD da situação do imóvel ou domicílio do destinatário pode atuar por solicitação do RI; não declare nulidade só por cartório de outra circunscrição sem aplicar a regra própria. Intimação de quem deve recebê-la, endereços, terceiro fiduciante e comunicação dos leilões são verificações distintas. Sem prova das tentativas e da entrega, não afirme regularidade nem nulidade por presunção.

HABITAÇÃO E CORTE TEMPORAL. Art. 26-A contém regras especiais para financiamento de aquisição ou construção de imóvel residencial do devedor, exceto consórcio: consolidação averbada trinta dias após expiração da purgação, e possibilidade de pagamento de parcelas vencidas e despesas legais até a averbação. Não converter essa espera em prazo geral de todo credor/cartório nem estender a empréstimo apenas garantido por moradia sem classificar a finalidade. Tema 1288/STJ: antes da Lei 13.465, consolidação e purgação já realizadas nos termos do art. 34 do DL 70 configuram o ato perfeito que impõe desfazimento da consolidação e retomada do contrato; a partir da lei nova, consolidada a propriedade e não purgada a mora, remanesce preferência do art. 27, § 2º-B, nas condições legais, não purgação até arrematação para todo contrato antigo. Diferencie pagamento para convalidação antes da consolidação, preferência de aquisição depois dela e controle de ato inválido. Não usar a revogada remissão do art. 39 ao DL 70 para criar um rito atual universal.

LEILÕES E SALDO. Regra atual do art. 27: primeiro leilão em sessenta dias da consolidação; se necessário, segundo nos quinze dias seguintes. Art. 24, VI e parágrafo único, fornece valor do primeiro leilão e piso ligado ao ITBI; não adote apenas dívida ou avaliação informal. No regime geral, art. 27, § 2º, exige apuração de dívida, despesas e encargos e permite, na falta de lance suficiente, aceitação discricionária de lance de pelo menos metade do valor de avaliação. Isso não substitui o regime residencial especial do art. 26-A, § 3º. Comunique datas, horários e locais ao devedor e eventual terceiro fiduciante nos endereços contratuais, inclusive eletrônico, segundo § 2º-A; publicação de edital não elimina esse dever. Admite-se meio eletrônico. Não atribuir aos anúncios do leilão a regra de três dias de jornal da intimação editalícia da mora.

Havendo venda, apure documentalmente o saldo e entregue o que sobejar nos cinco dias que se seguirem à venda (art. 27, § 4º), sem inventar cinco dias úteis ou multa mensal legal de 0,5% pelo atraso desse saldo. Essa multa pertence à demora do termo de quitação nas condições do art. 25, § 1º-A. Frustração do segundo leilão não extingue sempre toda dívida: regime geral dos §§ 5º, 5º-A e 6º-A permite saldo remanescente, com dedução do referencial legal; art. 26-A, §§ 3º a 5º, tem regra especial de extinção/recíproca quitação. Não cobrar saldo que a lei extinguiu nem dispensar dívida que subsiste. Garantias múltiplas exigem art. 27-A, sequência/contrato, comunicação de resultados, prazo próprio de trinta dias do § 3º no imóvel seguinte e liberação dos remanescentes quando satisfeita a dívida.

POSSE E ENCARGOS. Art. 30 admite reintegração liminar, com prova da consolidação e demais requisitos, para desocupação em sessenta dias; esse é prazo de saída, não decadência de sessenta dias para ajuizar após consolidar. Não chamar automaticamente imissão pelo CPC, art. 560, sem examinar a ação e título próprios. Considere o parágrafo único do art. 30, inclusive exceção relativa à notificação e limites de perdas e danos, sem afirmar que toda ação revisional paralisa posse. Art. 37-A: taxa de ocupação na base e período legais, com corte temporal; não inventar mora ou posse entregue. Locação e anuência do fiduciário têm regras dos arts. 27, § 7º, e 37-B. Bem de família não invalida por si só garantia fiduciária validamente constituída; validade, consentimento, finalidade e direitos de terceiros exigem exame concreto.

## Dicas

• Reúna matrícula atual e procedimento completo, inclusive certidões, endereços, envio eletrônico e comunicação de ambos os leilões.
• Tema 1288 considera atos de consolidação e purgação no tempo; contrato antigo não assegura sempre purgação após consolidação.
• Art. 26-A distingue financiamento para aquisição/construção residencial de empréstimo apenas garantido por residência.
• Consignação parcial ou revisional não suspende automaticamente a mora: tutela depende de fundamento e prova.
• Não há nulidade universal por RTD de outra comarca, edital ou garantia sobre bem de família sem os pressupostos concretos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
