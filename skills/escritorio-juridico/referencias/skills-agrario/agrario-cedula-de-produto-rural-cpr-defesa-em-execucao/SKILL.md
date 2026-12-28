---
name: "agrario-cedula-de-produto-rural-cpr-defesa-em-execucao"
description: "Analisa defesa em execução de CPR física ou financeira, com requisitos do título, registro, obrigação, cálculo, garantias e alegações comprovadas, sem presumir exoneração por perda de safra. Use quando: Quando há cobrança de CPR e é preciso escolher defesa conforme modalidade, fase e documentos. Exija título/aditivos, ciência, demonstrativo e prova antes de afirmar inexigibilidade ou força maior."
---

# 100030 — Cédula de Produto Rural (CPR) — Defesa em Execução (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa defesa em execução de CPR física ou financeira, com requisitos do título, registro, obrigação, cálculo, garantias e alegações comprovadas, sem presumir exoneração por perda de safra.

## Quando usar

Quando há cobrança de CPR e é preciso escolher defesa conforme modalidade, fase e documentos. Exija título/aditivos, ciência, demonstrativo e prova antes de afirmar inexigibilidade ou força maior.

## Prompt

Atue como advogado(a) de direito agrário, crédito e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente contratação, cálculo, pagamento, ciência, prazo, enquadramento, prova, consulta ou precedente. Separe fato comprovado, alegação e hipótese. Documento ausente exige diligência, não nulidade ou regularidade presumida. Não negocie, pague, assine, envie, protocole ou pratique ato por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado.

DADOS: partes/poderes e posição de cada garantidor; CPR e aditivos integrais, física/financeira, cartular/escritural, emissão/vencimentos, negociação/endossos e credor atual; antecipação de preço ou barter, objeto/quantidade/qualidade/local e critérios de liquidação; registro/depósito e garantias; processo, citação, atos/prazos e urgência; entregas/pagamentos/compensações, demonstrativos; clima, nexo, seguro/Proagro e documentos efetivos.

1. TÍTULO E OBRIGAÇÃO. Lei 8.929/1994 atual, especialmente arts. 1º–4º-A, 5º–12 e 15–18: CPR não é automaticamente cédula de crédito rural do DL 167. Art. 3º cuida de requisitos; art. 10, de regras cambiais, não do rol formal. Distinga requisito essencial, cláusula facultativa, aditamento, modalidade, assinatura eletrônica admitida, representação, legitimidade e exigibilidade. Escrituração e certidão idônea não exigem sempre cártula física. Art. 12 tem registro/depósito autorizado e regras por emissão, inclusive marco 11/08/2022 e dispensa histórica limitada; registro de garantia imobiliária tem objeto/efeitos próprios, não substitui nem equivale a registro do título. Não invalidar toda CPR por mera ausência de registro cartorário ou de ICP-Brasil sem examinar a lei/ato.

2. MODALIDADE E CÁLCULO. CPR física promete entrega conforme objeto e pode ensejar execução de entrega; financeira exige critérios do art. 4º-A e execução por quantia. Confira vencimento, preço/índice/praça, taxa/câmbio pactuados e permitidos, quantidade, acessórios, abatimentos e cumprimento da contraprestação. Não aplicar taxa legal, teto de crédito rural ou Súmula 93 por analogia automática a toda CPR. Juros, multa e correção têm funções distintas; a cumulação não prova por si anatocismo, que depende da base/periodicidade e regime. Vício de garantia, excesso, pagamento e inexistência de título executivo têm efeitos diferentes; não formular sempre extinção integral.

3. SAFRA/RISCO. Clima e frustração de safra não exoneram automaticamente entrega ou pagamento, nem seguro/Proagro extinguem o título por haver aviso de perda. Prove evento, imprevisibilidade/inevitabilidade no alcance, nexo, obrigação genérica/específica, alocação contratual/legal de risco e efeito pretendido; coteje regime temporal e jurisprudência pertinente. Art. 11 atual disciplina sujeição à recuperação judicial dos créditos/garantias de CPR física com antecipação de preço ou barter e sua exceção comprovada; não converter essa exceção em perdão geral da obrigação, nem repetir proibição absoluta da redação antiga como texto atual. Recuperação judicial, restituição, essencialidade e suspensão de atos têm pressupostos próprios.

GARANTIAS/PROTEÇÃO. Separe imóvel rural, penhor de safra/rebanho, equipamento, hipoteca, alienação fiduciária, aval e fiança. Pequena propriedade rural não equivale a um módulo fiscal nem a qualquer fazenda: identifique módulo fiscal municipal, área e continuidade dos terrenos, exploração familiar e prova dos requisitos. CF 5º, XXVI, CPC 833, VIII, Lei 8.629, art. 4º, e Temas 961/STF e 1234/STJ têm objetos e alcance próprios; o executado deve provar a exploração familiar. Não confundir com bem de família residencial da Lei 8.009/1990 ou presumir que residência protege toda área rural. CPC 833, V e § 3º, contempla equipamentos/implementos/máquinas agrícolas no âmbito pessoal legal e exceções para financiamento com garantia e dívidas alimentar, trabalhista ou previdenciária; examine também § 1º e jurisprudência pertinente. Não declarar toda ferramenta, safra, rebanho ou imóvel impenhorável por ser produtivo. Outorga, poderes e direitos de terceiro exigem regime de bens, natureza do ato, legitimidade e efeitos: falta de outorga não anula automaticamente toda dívida/cédula, nem aval, fiança e garantia real se confundem. CC 1.647–1.650 e normas/jurisprudência especiais devem ser cotejados no caso.

VIA E PRAZO. Identifique título, obrigação, procedimento e fase: execução extrajudicial, cumprimento de sentença, conhecimento ou procedimento extrajudicial não têm a mesma defesa. Embargos dos arts. 914–920 do CPC independem de garantia para serem apresentados; art. 915 prevê quinze dias contados pelos marcos aplicáveis do art. 231, com contagem processual e calendário, sem prazo universal da intimação da penhora. Efeito suspensivo depende do art. 919, § 1º, inclusive garantia suficiente e requisitos de tutela, não decorre de ajuizar revisional ou alegar perda de safra. Impugnação do art. 525 é do cumprimento de sentença. Exceção de pré-executividade exige matéria cognoscível nessa via e prova disponível sem dilação incompatível; não a usar para toda perícia contábil ou climática. Art. 917, §§ 3º–4º, exige valor correto e demonstrativo discriminado/atualizado para excesso quantitativo, com consequências se ausentes; não postergar todo cálculo para futura perícia. Contestação, recurso e petição contra penhora têm cabimento/marcos próprios. Tutela requer probabilidade, perigo, adequação e decisão; não informar suspensão já produzida.

4. PRODUTO. Faça matriz fato/prova/cláusula/norma/cálculo/defesa/efeito. Se apto, redija a defesa correta com juízo/processo/partes, cabimento e tempestividade, cronologia, teses individualizadas, memória do valor quando exigida, prova e pedidos sustentados de extinção/redução/ajuste da garantia/tutela ou outro efeito. Preserve incontroverso e limites da prova, sem incluir todas as teses do catálogo. Antes de concluir confira título e credor, modalidade, registro temporal, vencimento, obrigação/abatimentos, risco, garantia, prazo e suporte de cada pedido. Sem elemento essencial, diligência urgente e minuta condicionada.

## Dicas

• CPR física/financeira e CCR do DL 167 têm regimes diferentes; leia o título.
• Art. 3º contém requisitos; art. 12 separa registro/depósito e garantias, com marcos temporais.
• Clima e art. 11 não geram perdão automático; recuperação judicial e obrigação são questões distintas.
• Cumular multa/juros não prova anatocismo; cálculo exige cláusula, base e período.
• Vício de garantia/outorga não extingue por rotina toda cédula ou dívida.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
