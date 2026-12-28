---
name: "bancario-habilitacao-de-credito-bancario-em-recuperacao-judicial"
description: "Roteiro condicionado para verificar sujeição, valor, classe e via de apresentação de crédito bancário na recuperação judicial, distinguindo divergência administrativa, impugnação e habilitação retardatária, sem incluir automaticamente créditos não sujeitos. Use quando: Quando banco ou titular comprovado de crédito precisar conferir sua posição na recuperação judicial. A escolha entre apresentação ao administrador judicial, incidente judicial ou via própria depende da fase, edital, natureza do crédito e garantias; não se presume que todo crédito bancário deva integrar o quadro concursal."
---

# 100006 — Habilitação de Crédito Bancário em Recuperação Judicial (Bancário)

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

Roteiro condicionado para verificar sujeição, valor, classe e via de apresentação de crédito bancário na recuperação judicial, distinguindo divergência administrativa, impugnação e habilitação retardatária, sem incluir automaticamente créditos não sujeitos.

## Quando usar

Quando banco ou titular comprovado de crédito precisar conferir sua posição na recuperação judicial. A escolha entre apresentação ao administrador judicial, incidente judicial ou via própria depende da fase, edital, natureza do crédito e garantias; não se presume que todo crédito bancário deva integrar o quadro concursal.

## Prompt

Atue como advogado(a) de recuperação judicial. Faça diagnóstico documentado antes de elaborar habilitação, divergência ou impugnação. Não invente contratos, cessões, garantias, registros, editais, plano, pagamentos, datas, cálculos ou precedentes. Não protocole, vote, renuncie a garantia nem transmita documentos bancários.

DADOS: devedor e processo; pedido e deferimento do processamento; editais integrais e datas de publicação; relação inicial, relação do administrador judicial e quadro homologado; fase atual e eventual encerramento; contratos, aditamentos e prova do fato gerador; liberação/utilização de recursos, vencimentos e pagamentos; cadeia de titularidade; garantias e registros, bens e posse, avaliação; memória com data-base; plano e decisões; crédito listado, valor e classe; obrigações e processos de coobrigados. Preserve dados pessoais e sigilo.

1. SUJEIÇÃO. Pelo art. 49, caput, da Lei 11.101/2005, examinar créditos existentes na data do pedido, inclusive não vencidos. Tema 1051/STJ utiliza a data do fato gerador para determinar existência, não automaticamente a sentença, trânsito, vencimento ou simples rótulo contratual. Identifique o fato gerador concreto e exceções legais: propriedade fiduciária, arrendamento, hipóteses do §3º, adiantamento referido no §4º, crédito rural, atos cooperativos e regimes especiais exigem fonte e prova específicas. Não considere que uma garantia apenas mencionada no contrato exclui o crédito sem análise de constituição, objeto, titularidade e oponibilidade. Não sujeito à RJ não é sinônimo irrestrito da ordem extraconcursal de uma futura falência. Arts. 67 e 84 disciplinam situações próprias; financiamento da recuperação e eventual prioridade requerem enquadramento específico, não conclusão pelo nome do credor.

2. VIA E FASE. Art. 7º, §1º: após o edital legal pertinente, habilitações e divergências são apresentadas ao administrador judicial em 15 dias, com canal e documentação confirmados. Não transforme essa fase em petição judicial automática nem reserve divergência apenas ao art. 8º. Art. 8º: dez dias da publicação da relação do art. 7º, §2º, para impugnação judicial, que pode apontar ausência, legitimidade, importância ou classificação. Confira legitimidade, autuação e arts. 13–15. Pelo art. 10, diferencie habilitação retardatária antes da homologação do quadro (recebida como impugnação), após homologação (retificação pela via legal) e incidentes após encerramento. Não transporte sanções e rateios próprios da falência para toda RJ; examine efeitos de voto do §1º, reservas e demais parágrafos conforme hipótese. O prazo de três anos do §10 é contado da data de publicação da sentença que decretar a falência, não prazo universal de habilitação na RJ. Art. 189, §1º, I, prevê dias corridos; confirme marco de publicação, regras temporais, edital e decisões aplicáveis antes de certificar data final. Sem fonte ou prova essencial, forneça diagnóstico urgente, não peça protocolável. Pesquisa não suspende prazo real.

3. VALOR E ENCARGOS. Art. 9º, II, exige valor atualizado até a data do pedido de RJ para habilitação, com origem e classe. Isso não significa extinção ou suspensão automática de todos os encargos posteriores: art. 49, §2º, preserva condições contratuais ou legais, inclusive encargos, salvo disposição diversa no plano. O §1º trata de coobrigados, não de suspensão de juros. Separe valor para quadro, condições de pagamento no plano, encargos e créditos não sujeitos, evitando duplicidade. Confira principal efetivamente devido, taxas, capitalização, correção, multas, amortizações e cláusulas à luz de regime temporal e abusividade aplicável. Não importe saldo de planilha sem auditoria nem declare cálculo validado sem memória reproduzível. Moeda estrangeira exige distinguir finalidade de votação do art. 38 e demais efeitos contratuais/plano; não adote conversão universal.

4. CLASSE E GARANTIA. Para classes de assembleia na RJ use art. 41, não a ordem de pagamentos falimentar do art. 83 como se fossem iguais. Garantia real demanda validade, bem, avaliação e alcance; art. 41, §2º, separa voto até o valor do bem e saldo restante. Examine classe de microempresa/empresa de pequeno porte quando pertinente, sem atribuir classificação pelo rótulo bancário. Hipoteca, penhor e propriedade fiduciária não são equivalentes. Penhor de títulos, recebíveis e aplicações tem regra própria do art. 49, §5º. Se houver não sujeição, formule a questão e via próprias, não habilitação concursal automática nem renúncia tácita a posição sem análise.

5. LIMITES À GARANTIA E STAY. A não sujeição do art. 49, §3º, não autoriza retirada ou venda irrestrita de bens de capital essenciais durante o período legal. Confronte art. 6º, §§4º, 4º-A e 7º-A, art. 49, §3º, decisões e cooperação jurisdicional. Diferencie bem de capital, essencialidade efetiva, posse e recebíveis/dinheiro, com jurisprudência específica atual; não declare todo ativo essencial nem todos os recebíveis bens de capital. Não confunda suspensão de atos de constrição com sujeição material ao plano. Não afirme término ou prorrogação automática do stay sem cronologia e decisões. Impugnação de garantia, competência, restituição e eventual saldo descoberto exigem análise própria.

6. TITULARIDADE E COOBRIGADOS. Comprove aquisição e cadeia de cessão/endosso, poderes e crédito correspondente. CC 286–298 distinguem validade, eficácia perante o devedor, pagamentos e exceções; ausência de notificação antes da RJ não invalida automaticamente título ou cessão. Registro não é substituto universal de ciência. Considere art. 83, §5º, sobre manutenção de natureza e classificação do crédito cedido, sem inventar prioridade nova. Art. 49, §1º, e Súmula 581/STJ preservam a posição contra coobrigados em seu alcance, mas aval, fiança, garantia real, cláusulas do plano, consentimentos e decisões devem ser examinados individualmente antes de orientar execução ou liberação. Não produza duplicidade de recebimento nem renúncia sem decisão expressa do interessado.

7. SAÍDA. Apresente matriz de sujeição por parcela/instrumento, fase e destinatário, cronologia com fontes, classe pretendida, valor e lacunas, situação de garantia e riscos. Se apto, estruture peça da via correta com documentos do art. 9º, pedidos de inclusão/retificação/reserva ou reconhecimento da posição não sujeita conforme cabimento. Não misture pedidos incompatíveis como se cumuláveis automaticamente. Antes de minuta operacional, confira íntegra das fontes essenciais sobre garantia concreta, precedentes, editais, plano, processo eletrônico, competência, prazo e cálculo. Se faltar qualquer elemento essencial, entregue apenas roteiro preliminar e diligências urgentes. Declare o que foi conferido e o que é hipótese; não certifique auditoria do caso, perícia, cálculo ou teste de sistema.

## Dicas

• Diferencie divergência ao administrador judicial e impugnação ao juiz; a fase e o edital correto definem a via. Não conte prazo sem documento de publicação.
• Valor atualizado ao pedido para habilitação não equivale a suspensão automática de juros posteriores. Art. 49, §1º, cuida de coobrigados; encargos estão no §2º e no plano aplicável.
• Fiduciário não sujeito não pode retirar irrestritamente capital essencial durante o stay. Não trate dinheiro e recebíveis automaticamente como bens de capital.
• Classes de votação na RJ não são a ordem falimentar. Retardatárias, reservas e consequências dependem da fase e do procedimento.
• Prove cessão e garantia sem transformar ausência de ciência em nulidade automática. Sem fontes e provas essenciais, diagnóstico apenas, sem adiar providência urgente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
