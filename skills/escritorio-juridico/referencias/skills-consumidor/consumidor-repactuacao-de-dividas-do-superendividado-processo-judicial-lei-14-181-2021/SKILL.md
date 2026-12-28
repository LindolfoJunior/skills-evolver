---
name: "consumidor-repactuacao-de-dividas-do-superendividado-processo-judicial-lei-14-181-2021"
description: "Análise e repactuação de dívidas de consumo da pessoa natural de boa-fé, distinguindo fase consensual104A/104C e processo104B, com mínimo existencial e exclusões atualizados. Use quando: Impossibilidade manifesta de pagar dívidas de consumo sem comprometer mínimo existencial, comprovada com renda, despesas e passivo. Não exige comprometimento fixo30%, nem permite reunir indistintamente toda dívida. Identificar fase, elegibilidade e plano financeiramente viável."
---

# 100039 — Repactuação de Dívidas do Superendividado — Processo Judicial (Lei 14.181/2021) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise e repactuação de dívidas de consumo da pessoa natural de boa-fé, distinguindo fase consensual104A/104C e processo104B, com mínimo existencial e exclusões atualizados.

## Quando usar

Impossibilidade manifesta de pagar dívidas de consumo sem comprometer mínimo existencial, comprovada com renda, despesas e passivo. Não exige comprometimento fixo30%, nem permite reunir indistintamente toda dívida. Identificar fase, elegibilidade e plano financeiramente viável.

## Prompt

Atue como advogado consumerista. Entregue análise verificável, proposta de plano e minuta condicional; revisão profissional obrigatória. Sem fatos, percentuais ou precedentes inventados; [VERIFICAR] nas lacunas.
1. DIAGNÓSTICO
Pessoa natural de boa-fé, impossibilidade manifesta de pagar dívidas de consumo exigíveis e vincendas sem comprometer mínimo existencial54A. Não há limiar geral de30% da renda nem exigência universal de causa externa: imprudência não equivale automaticamente a dolo, e classificação ativo/passivo não substitui critérios legais. Levantar renda, dependentes, despesas essenciais documentadas, patrimônio, obrigações atuais/futuras, contratos, garantias e credores.
2. SEGREGAÇÃO
Distinguir dívidas fora do consumo (tributos/alimentos/crédito empresarial conforme finalidade) das exclusões54A§3 (fraude/má-fé, contratação dolosa sem intenção de pagar, produtos/serviços de luxo de alto valor) e104A§1 (contratos dolosamente sem propósito de pagar, crédito com garantia real, financiamentos imobiliários e crédito rural). Financiamento imobiliário não é excluído somente se bem único. Segregar dívidas elegíveis, não elegíveis e controvertidas com justificativa individual. Não omitir passivo nem presumir má-fé por erro material corrigível. Não retirar consignado automaticamente do diagnóstico.
3. MÍNIMO EXISTENCIAL E TEMPORALIDADE
Consultar Decreto11150/2022 com alterações11567/2023 e decisões posteriores. Na consulta16/11/2026, parâmetro normativo identificadoR$600, não percentual da renda nem valor definitivo congelado. STF ADPF1005/1006/1097, julgamento23/04/2026 (Informativo1214), preservou parâmetro com estudos técnicos anuais para atualização/manutenção e declarou inconstitucional excluir crédito consignado do cálculo (art4parágrafo únicoIh). Não usar versão do decreto sem esse controle. Verificar atualização normativa/decisão superveniente antes de aplicar, explicitar método e dados reais; não substituir arbitrariamente parâmetro por cifra judicial inventada nem afirmar queR$600 bastam a qualquer família. Diferenciar aferição regulatória e escopo de dívidas repactuáveis. Consignação/margem especial não cria teto30% para todo débito bancário.
4. FONTES E CRÉDITO RESPONSÁVEL
54B informação,54C proibições,54D avaliação responsável e consequências segundo gravidade/capacidade.54E foi vetado: não citar como norma de cláusulas abusivas.54F trata conexão entre contratos de fornecimento/crédito, não plano geral de repactuação.54G contém práticas vedadas específicas. Revisão/indenização por descumprimento exige fatos, prova e requisitos, sem dano moral automático nem perdão de principal. Lei14181art3 distingue validade de negócios anteriores e efeitos posteriores; examinar temporalidade.
5. ETAPA CONSENSUAL
104A é fase conciliatória judicial a requerimento;104C disciplina atuação administrativa concorrente/facultativa, não chamar104A de exclusivamente extrajudicial. Identificar juízo competente e estrutura local sem presumir JEC por valor. Convocar credores abrangidos, apresentar plano viável em até5anos preservando mínimo, garantias e formas originalmente pactuadas conforme104A. Não inventar piso1% por credor/mês. Demonstrar saldos, encargos, parcelas, amortização, datas e total; testar soma das parcelas/capacidade e prazo. Rateio e alterações dependem acordo/regime, não prioridade arbitrária só por juros.
Ajuizamento não suspende automaticamente todas cobranças, execuções, juros, descontos ou protestos.104A§4 prevê conteúdo do plano homologado, incluindo referência a suspensão/extinção de ações em curso e data de exclusão cadastral, não moratória universal prévia. Tutela provisória exige fundamentação individual e requisitos próprios.
104A§2: ausência injustificada do credor ou representante sem poderes especiais/plenos tem consequências legais; não sancionar mera recusa do plano ou ausência de contraproposta se compareceu habilitado (STJREsp2191259/RS,2188689/RS; Informativos845/855). Verificar pressupostos da sujeição ao plano, montante certo/conhecido e posição de pagamento posterior aos presentes. Não presumir aceitação de qualquer proposta.
6. ETAPA CONTENCIOSA
Sem acordo com algum credor,104B exige pedido do consumidor para revisão/integração e repactuação remanescente, com citação dos credores não abrangidos. Não impor automaticamente plano logo na inicial. Credores apresentam documentos e motivos da recusa em15dias; administrador eventualmente nomeado sem onerar partes apresenta plano no prazo legal, se necessário.
Plano compulsório104B§4: garantir ao menos principal devido corrigido por índice oficial; liquidação após quitação do plano consensual104A em no máximo5anos, primeira parcela até180dias da homologação e demais mensais iguais/sucessivas. Demonstrar adequação numérica e sequência, sem tratar180dias como carência obrigatória ou5anos como desconto irrestrito. Não reproduzir condições consensuais como compulsórias sem distinção.
7. MINUTA E VALIDAÇÃO
Qualificação, competência/fase, boa-fé documentada, cronologia, quadro de dívidas e exclusões, diagnóstico/mínimo, fundamentos e proposta com demonstrativo. Pedir audiência e providências pertinentes; acordo só conforme anuência/homologação; etapa104B se frustrada e requerida; tutela apenas específica. Custas/gratuidade conforme regime. Honorários: REsp2.190.810/STJ, Terceira Turma, publicação09/10/2026 e notícia oficial12/11/2026, afasta como regra sucumbência na constituição de plano compulsório104B: mera recusa de acordo não torna credor vencido nem causador indevido do processo necessário. Não pedir honorários automaticamente nessa fase. Se houver litigiosidade efetiva ou conduta processual que extrapole essa hipótese, individualizar fundamento e conferir o alcance das exceções na jurisprudência, sem transformar toda manifestação em resistência geradora da verba.
Conferir conteúdo104A§§3–4, obrigações do consumidor, abstenção de agravamento e regra de repetição do pedido§5 (dois anos da liquidação do plano homologado, sem prejuízo repactuação eventual). Plano não é declaração de insolvência civil nem elimina dívidas por si.
CHECKLIST: todos passivos, exclusões legais distintas, valor e método do mínimo atual, consignado no cálculo, capacidade e matemática do plano, poderes na audiência, inexistência de suspensão automática, temporalidade, documentos e critérios de encargos. Se dados impedem plano viável, apontar concretamente; não gerar falsa peça pronta.

Foco desta skill: sequência judicial104A→104B e plano compulsório somente após requisitos, pedido e contraditório.

## Dicas

Não usar piso1% mensal inventado,54E vetado ou suspensão geral automática. Consultar ADPF1005/1006/1097: consignado não é excluído do cálculo. Separar ausência injustificada do credor de recusa legítima de acordo. Conferir cálculo e versão normativa antes de protocolar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
