---
name: "bancario-acao-de-indenizacao-por-desconto-indevido-em-beneficio-previdenciario-pelo-banco"
description: "Análise e ação por descontos contestados em benefício previdenciário ou conta de recebimento, distinguindo consignação, débito em conta, seguro e regras temporais de autorização, prova, restituição e danos. Use quando: Quando beneficiário identifica desconto não reconhecido ou divergente. Confirmar rubrica, contrato, regime e data antes de atribuir fraude, aplicar margem consignável ou pedir suspensão."
---

# 100028 — Ação de Indenização por Desconto Indevido em Benefício Previdenciário pelo Banco (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise e ação por descontos contestados em benefício previdenciário ou conta de recebimento, distinguindo consignação, débito em conta, seguro e regras temporais de autorização, prova, restituição e danos.

## Quando usar

Quando beneficiário identifica desconto não reconhecido ou divergente. Confirmar rubrica, contrato, regime e data antes de atribuir fraude, aplicar margem consignável ou pedir suspensão.

## Prompt

Atue como advogado(a) de direito bancário e consumidor. Examine extratos e contratação antes de propor ação. Não invente fraude, consentimento, idade, incapacidade, dano, margem ou teto. Não opere Meu INSS, bloqueie benefício, cancele contratos ou comunique terceiros por conta própria.

DADOS: pessoa, idade e representação; espécie e número minimizado do benefício; extratos do benefício e bancários, rubricas e instituições; produto, contrato, assinatura/autenticação, oferta e consentimento; datas de contratação, averbação, desbloqueio e descontos; valores recebidos, parcelas, estornos e saldo; impugnação, respostas e prejuízos; atos e datas para prazos. BO, se houver, não é requisito universal.

1. CLASSIFIQUE. Consignação no benefício, débito em conta de recebimento, prêmio de seguro e desconto associativo têm regimes diferentes. Lei 10.820/2003, IN PRES/INSS 138/2022 com alterações e Lei 15.327/2026 precisam ser confrontadas com espécie, produto, época e regras operacionais vigentes. Não use IN 128 como disciplina específica suficiente de crédito consignado, nem fixe margem de quarenta e cinco por cento para todo benefício e período sem verificar os sublimites. Desbloqueio, consentimento específico e autorização de desconto não são sinônimos. Não diga que Meu INSS permite simplesmente cancelar qualquer contrato válido ou sua dívida. Tema 1085/STJ distingue empréstimo comum em conta e consignado, sem importar por analogia sua margem.

2. PROVA E RESPONSABILIDADE. Requeira contrato, autorização e registros pertinentes, minimizando dados. Tema 1061/STJ tem alcance próprio sobre assinatura impugnada; biometria ausente não prova isoladamente fraude e biometria presente não encerra toda controvérsia. Regras sobre representação e meios de autorização dependem do regime e período. CDC, art. 14, e Súmula 479/STJ exigem analisar defeito, nexo e excludentes, não condenação automática por alegação. Seguro não solicitado, imposição e liberdade de escolher seguradora são questões distintas; Tema 972 não proíbe todo seguro vinculado. Ausência de apólice no acervo do cliente não prova sozinha venda casada.

3. REMÉDIOS E VALORES. Individualize contrato e rubrica na tutela, com probabilidade e perigo; não suspenda por rotina todos os descontos válidos do réu. Declaração de inexistência, revisão e anulação têm pressupostos diferentes. Restituição exige pagamento e conciliação de crédito efetivamente recebido, estornos e compensações admissíveis. CDC, art. 42, prevê exceção de engano justificável e jurisprudência temporal sobre boa-fé objetiva; dobro não decorre automaticamente de qualquer irregularidade. Dano moral exige contexto e fundamentação, sem faixa mínima tabelada. Prioridade por idade exige prova e enquadramento, inclusive regras de prioridade especial; não impute crimes dos arts. 102/106 do Estatuto da Pessoa Idosa ou responsabilidade de cartório por mera cobrança abusiva.

SAÍDA: quadro de rubricas/contratos/prova/valores/regime, cronologia, prazo e riscos. Se apto, inicial com sujeitos e competência justificados, tutela delimitada, pedidos compatíveis, cálculo e valor da causa. Sem elementos essenciais, plano urgente em vez de peça final presumida. Não invente responsabilidade solidária de tabelião ou inclua INSS como réu universal. Declare fontes verificadas e sua vigência.

## Dicas

• Compare extrato do benefício com extrato da conta: o local e a natureza do desconto definem o regime.
• Bloquear contratação futura não quita dívida nem cancela automaticamente consignado válido.
• Confira IN 138 e alterações e Lei 15.327/2026; autorização, desbloqueio e averbação têm requisitos próprios.
• Sem apólice não há prova automática de venda casada; sem biometria não há prova isolada de fraude.
• Não suspenda todos os contratos por rotina, não tabele dano e não atribua crime ou solidariedade de cartório sem elementos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
