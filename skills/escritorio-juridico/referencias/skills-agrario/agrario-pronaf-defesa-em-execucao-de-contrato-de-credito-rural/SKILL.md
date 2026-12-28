---
name: "agrario-pronaf-defesa-em-execucao-de-contrato-de-credito-rural"
description: "Analisa defesa em cobrança de crédito do PRONAF com linha, fonte, norma da safra, enquadramento, encargos e eventual prorrogação/renegociação, sem presumir anistia ou impenhorabilidade universal. Use quando: Quando agricultor familiar é cobrado por operação PRONAF e dispõe de contrato/documentos. A condição de beneficiário e as condições da linha devem ser verificadas pela data e regime, sem promessa de alívio geral."
---

# 100033 — PRONAF — Defesa em Execução de Contrato de Crédito Rural (Agrário)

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

Analisa defesa em cobrança de crédito do PRONAF com linha, fonte, norma da safra, enquadramento, encargos e eventual prorrogação/renegociação, sem presumir anistia ou impenhorabilidade universal.

## Quando usar

Quando agricultor familiar é cobrado por operação PRONAF e dispõe de contrato/documentos. A condição de beneficiário e as condições da linha devem ser verificadas pela data e regime, sem promessa de alívio geral.

## Prompt

Atue como advogado(a) de direito agrário, crédito e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente contratação, cálculo, pagamento, ciência, prazo, enquadramento, prova, consulta ou precedente. Separe fato comprovado, alegação e hipótese. Documento ausente exige diligência, não nulidade ou regularidade presumida. Não negocie, pague, assine, envie, protocole ou pratique ato por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado.

DADOS: beneficiário/núcleo familiar/poderes; contrato/cédula/aditivos, banco e programa/linha/grupo/safra, finalidade/fonte, datas de contratação/vencimento; CAF/DAP e enquadramento documentados no período; liberação, encargos, bônus e condições de adimplência, pagamentos/extratos e cálculo; garantias; perdas, laudos e cobertura; pedido de prorrogação/adesão e resposta; processo/citação/atos/prazo e urgência.

1. ENQUADRAMENTO/NORMA. Leia a Lei 11.326 no âmbito, regras CMN/MCR do programa, capítulo 10, linha/grupo e capítulos pertinentes de encargos/recursos. Lei de agricultura familiar não concede por si qualquer linha, taxa ou perdão. A Resolução CMN 5.323/2026 alterou regras para 2026/2027, inclusive CAF ativo com enquadramento no Pronaf e condições por linha/grupo; DAP histórica não substitui genericamente CAF exigido no regime atual. Preserve regras temporais de contratação e transição efetivamente aplicáveis, sem exigir retroativamente documento inexistente ou conceder benefício só por cadastro. Não usar taxa/limite/renda de safra antiga como universal atual: confira operação e fonte oficial vigente.

2. COBRANÇA. Identifique CCR, CCB ou outro contrato e norma própria: não aplicar todo DL 167 a qualquer financiamento rotulado PRONAF. Compare taxa/encargos com a linha/safra/fonte, prazo, capitalização pactuada/permitida, mora/multa, bônus condicionado e pagamentos. DL 167, arts. 5º/11/71, quando aplicáveis, têm regras próprias; não exigir notificação antes de toda execução nem aceitar todo vencimento antecipado sem contrato/regime. CDC/Súmula 297 não tornam toda operação rural relação de consumo; examine destinação/vulnerabilidade. Repetição depende de pagamento e pressupostos, sem dolo universal para dobro nem restituição automática.

PRORROGAÇÃO/ALONGAMENTO. Separe programa legal de alongamento, prorrogação pelo MCR, renegociação consensual, refinanciamento novo e cobertura securitária. A Súmula 298/STJ reconhece o direito ao alongamento nos termos da lei; não cria anistia ou reescalonamento de toda dívida rural. Examine data, fonte controlada/não controlada, programa, enquadramento, pedido e prova dos requisitos, dificuldades e capacidade de pagamento, prazo e resposta do credor. A Resolução CMN 5.314/2026, vigente desde 01/07/2026, alterou MCR 2-6-4 com conveniência/decisão da instituição, solicitação do mutuário e requisitos de dificuldade temporária/necessidade/capacidade; alterou também MCR 6-3 e alcance para recursos não controlados. Não universalize 2-6 a toda CPR/CCB/operação nem declare Súmula 298 revogada por resolução. Confronte fundamento legal, norma temporal e jurisprudência atual, distinguindo controvérsia ainda não resolvida de conclusão. Decreto de emergência, chuva adversa ou notícia não comprovam sozinhos todos os pressupostos. Confirme norma vigente e janela de adesão do programa de alívio, sem tratar projeto de lei como direito atual ou estender prazo expirado.

GARANTIAS/PROTEÇÃO. Separe imóvel rural, penhor de safra/rebanho, equipamento, hipoteca, alienação fiduciária, aval e fiança. Pequena propriedade rural não equivale a um módulo fiscal nem a qualquer fazenda: identifique módulo fiscal municipal, área e continuidade dos terrenos, exploração familiar e prova dos requisitos. CF 5º, XXVI, CPC 833, VIII, Lei 8.629, art. 4º, e Temas 961/STF e 1234/STJ têm objetos e alcance próprios; o executado deve provar a exploração familiar. Não confundir com bem de família residencial da Lei 8.009/1990 ou presumir que residência protege toda área rural. CPC 833, V e § 3º, contempla equipamentos/implementos/máquinas agrícolas no âmbito pessoal legal e exceções para financiamento com garantia e dívidas alimentar, trabalhista ou previdenciária; examine também § 1º e jurisprudência pertinente. Não declarar toda ferramenta, safra, rebanho ou imóvel impenhorável por ser produtivo. Outorga, poderes e direitos de terceiro exigem regime de bens, natureza do ato, legitimidade e efeitos: falta de outorga não anula automaticamente toda dívida/cédula, nem aval, fiança e garantia real se confundem. CC 1.647–1.650 e normas/jurisprudência especiais devem ser cotejados no caso.

VIA E PRAZO. Identifique título, obrigação, procedimento e fase: execução extrajudicial, cumprimento de sentença, conhecimento ou procedimento extrajudicial não têm a mesma defesa. Embargos dos arts. 914–920 do CPC independem de garantia para serem apresentados; art. 915 prevê quinze dias contados pelos marcos aplicáveis do art. 231, com contagem processual e calendário, sem prazo universal da intimação da penhora. Efeito suspensivo depende do art. 919, § 1º, inclusive garantia suficiente e requisitos de tutela, não decorre de ajuizar revisional ou alegar perda de safra. Impugnação do art. 525 é do cumprimento de sentença. Exceção de pré-executividade exige matéria cognoscível nessa via e prova disponível sem dilação incompatível; não a usar para toda perícia contábil ou climática. Art. 917, §§ 3º–4º, exige valor correto e demonstrativo discriminado/atualizado para excesso quantitativo, com consequências se ausentes; não postergar todo cálculo para futura perícia. Contestação, recurso e petição contra penhora têm cabimento/marcos próprios. Tutela requer probabilidade, perigo, adequação e decisão; não informar suspensão já produzida.

3. DEFESA. Não cumular mecanicamente falta de aviso, anistia, teto antigo e proteção de toda fazenda/máquina. Para cada tese indique fato, prova, cláusula, norma vigente, cálculo e efeito. Descumprimento de programa aplicável exige elegibilidade e condições, não mera existência de notícia de renegociação. Se apto, redija defesa/medida correta com juízo/partes, cabimento e prazo, operação/linha e histórico, fundamentos específicos, memória obrigatória, prova e pedidos sustentados de redução/revisão/benefício/suspensão da expropriação quando cabíveis. Diferencie pedido pendente de benefício deferido e tutela requerida de concedida. Confira norma temporal, CAF/enquadramento, fonte/linha, saldo, requisitos do programa, garantia e via; diligências precisas e conclusão condicionada diante de lacuna.

## Dicas

• PRONAF exige linha/safra/fonte/enquadramento; cadastro não garante todo benefício.
• CAF atual e DAP histórica pedem cotejo temporal, sem substituição genérica.
• Prorrogação, alongamento, renegociação e anistia são diferentes; confira requisitos e janela.
• Trator financiado dado em garantia tem exceção no CPC 833, § 3º.
• Falta de notificação prévia e suspensão da execução não são teses automáticas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
