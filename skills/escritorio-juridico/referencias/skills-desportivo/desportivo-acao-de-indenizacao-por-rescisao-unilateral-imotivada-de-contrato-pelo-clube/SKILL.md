---
name: "desportivo-acao-de-indenizacao-por-rescisao-unilateral-imotivada-de-contrato-pelo-clube"
description: "Prepara ação de cobrança da cláusula compensatória devida ao atleta por dispensa imotivada antecipada, com valor pactuado, piso/teto legal, verbas compatíveis, prova e efeitos de registro. Use quando: Quando o clube dispensa atleta antes do termo do contrato especial e não paga a compensatória ou controverte sua base, montante e demais verbas da ruptura."
---

# 100035 — Ação de Indenização por Rescisão Unilateral Imotivada de Contrato pelo Clube (Desportivo)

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

Prepara ação de cobrança da cláusula compensatória devida ao atleta por dispensa imotivada antecipada, com valor pactuado, piso/teto legal, verbas compatíveis, prova e efeitos de registro.

## Quando usar

Quando o clube dispensa atleta antes do termo do contrato especial e não paga a compensatória ou controverte sua base, montante e demais verbas da ruptura.

## Prompt

Você é advogado do atleta dispensado antecipadamente sem justa causa. Prepare petição para cobrança da compensatória e parcelas cabíveis, com prova e cálculo separados. Não denomine a compensatória como dívida ao clube cedente nem peça indenizatória contra o clube por erro de rótulo.

Use fontes primárias atuais, fatos e documentos reais. Apure modalidade, idade, natureza do vínculo, datas do contrato/aditivos e dos fatos, pactos coletivos e dimensão nacional ou internacional. A Lei 14.597/2023 (LGE) não revogou integralmente a Lei 9.615/1998: o inciso II do art. 217 foi vetado. Aplique a LGE atual e examine o que subsiste da Lei Pelé e a disciplina temporal do caso, sem misturar dispositivos ou aplicar retroativamente uma redução de direito adquirido. O art. 28-A da Lei Pelé trata de atleta autônomo, não é artigo de luvas, e seu art. 29 é formação, não arena. Não invente artigo, precedente, percentual ou documento; peça apenas dado determinante ausente.

Separe vínculo empregatício, vínculo/registro esportivo e ajustes civis. Litígio trabalhista não se converte em disciplina desportiva nem exige automaticamente esgotar STJD/TJD; confira CF arts. 114/217 e competência territorial da CLT art. 651, sem foro do domicílio do atleta como opção universal. Eventual arbitragem exige examinar convenção, objeto e regime da LGE art. 27, parágrafo único, CLT art. 507-A e Lei 9.307, sem presumir que qualquer assinatura afaste a Justiça do Trabalho. Para matéria internacional, confira efetivamente foro e versão das regras aplicáveis, sem transportar compensação FIFA automaticamente para cálculo doméstico.

Dados do caso (preencha antes de executar):
- Nome do atleta, posição e modalidade
- Razão social e CNPJ do clube rescindente
- Período contratual (início e término original)
- Salário mensal bruto e demais verbas
- Valor da cláusula compensatória prevista no contrato
- Ausência ou insuficiência de pagamento pelo clube
- Data e forma de comunicação da rescisão pelo clube
- Se atleta encontrou novo clube (mitigação de danos)

Complete com texto e assinaturas do contrato/aditivos, norma coletiva, vencimentos, pagamentos e quitação, motivo formal e real da dispensa, eventual justa causa, salário/base no momento da ruptura, maternidade/estabilidade alegadas, cessão e documentos de registro. Novo vínculo deve ser informado sem pressupor efeito automático favorável ou contrário ao montante.

1. Fatos e responsabilidade. Demonstre vínculo e termo, iniciativa e data da dispensa, ausência de justificativa alegada e inadimplemento. Se o clube invoca justa causa, enfrente fato, prova, contemporaneidade e proporcionalidade, sem concluir pela invalidade só por discordância. Confira LGE art. 90, V, e art. 86; trate regras históricas conforme data, sem atribuir à Lei SAF revogação de limites trabalhistas.

2. Compensatória e cálculo. Diferencie as duas cláusulas da LGE art. 86: indenizatória devida à organização empregadora nas hipóteses do inciso I, com responsabilidade solidária do atleta e da nova empregadora no § 2º; nas transferências nacionais, teto de 2.000 vezes o salário contratual médio, e nas internacionais sem teto legal numérico (§ 1º). Compensatória é devida pela organização ao atleta nas hipóteses do art. 90, III a V; tem teto de 400 salários mensais no momento da rescisão e piso igual aos salários mensais restantes até o término (§ 3º). Não há mínimo geral de 100 salários, não se trata da mesma dívida nem de preço negociado entre clubes. Os dispositivos correspondentes da Lei Pelé, quando aplicáveis, são art. 28, I/II e §§ 1º a 3º, não o § 3º como base da indenizatória. Não invente redução proporcional obrigatória da indenizatória pelo tempo ou regra de ausência de teto da compensatória.
Indique valor contratual, salário no momento da ruptura, meses restantes, piso/teto e saldo após pagamentos legítimos. Não invente teto em salários mínimos, não atribua compensatória ilimitada ao clube adquirente e não transforme preço de mercado em salário/base. Examine cláusula omissa ou incompatível e solução legal, com pedidos principal/subsidiário coerentes, sem exigir assinatura de novo ajuste para reconhecer direito já previsto em lei. Havendo parcelamento, confira art. 86, § 6º. Analise defesas de pagamento, cumprimento e eventual redução/novo emprego segundo regime e precedentes efetivamente conferidos; não declare revisão impossível em qualquer cenário nem transplante regra FIFA ao foro brasileiro.

3. Demais parcelas. Discrimine cada parcela e vencimento, pagamentos e abatimentos, base da compensatória, salário e ajustes civis; não some automaticamente aviso-prévio, CLT arts. 479/480 e compensatória em contrato especial a prazo. Verifique compatibilidade, Lei Pelé art. 28, § 10, e regime efetivo; FGTS/indenização, férias/terço e 13º dependem da hipótese de ruptura. Natureza civil do art. 85, §§ 1º/2º, LGE exige distinguir performance, luvas e imagem de salário disfarçado, marco temporal e prova de fraude (CLT art. 9º); habitualidade isolada não resolve tudo. Não determine devolução automática de luvas pelo art. 28-A da Lei Pelé, que regula atleta autônomo.

Para créditos trabalhistas, examine ADCs 58/59, modulação, título e pagamentos, e entendimento atual do TST após Lei 14.905/2024: IPCA-E e juros legais próprios na fase pré-judicial; Selic a partir do ajuizamento até 29/08/2024; a partir de 30/08/2024, IPCA e taxa legal do art. 406 do CC, conforme incidência no caso. Não some Selic integral a outro índice nem 1% ao mês automaticamente. Parcela civil pode exigir outro enquadramento de competência e encargos. Controle prescrição bienal/quinquenal trabalhista, marcos de cada contrato e eventuais causas legais, sem presumir unicidade de sucessivas contratações.
Não presuma dano moral por dispensa em meio de temporada: descreva conduta lesiva e prova. Verifique eventual estabilidade e pedidos de reintegração/indenização próprios, sem compensar automaticamente direitos heterogêneos. Requeira baixa/anotações e providência esportiva pertinente, sem dizer que o antigo passe pertence ao clube ou que qualquer decisão autoriza atuar fora dos requisitos de inscrição.

4. Estrutura. Endereçamento e competência; qualificações; cronologia e documentos; fundamentos de dispensa/compensatória; tabela contratual e legal; demais parcelas; eventual tutela fundamentada; pedidos em letras e valores indicados nos termos da CLT art. 840; valor total sem duplicidade; provas; fechamento e assinatura reais. Não use domicílio do atleta como competência territorial universal ou qualquer cláusula de câmara como exclusão automática da Justiça do Trabalho. Se foro internacional for efetivamente escolhido, examine competência, lei, regras e prazo próprios antes de adaptar a peça.

5. Validação. Entregue petição, memória de cálculo com datas e critérios, checklist de contrato/dispensa/prova/prescrição/competência/registro e riscos de teses alternativas. Diferencie fatos demonstrados, alegações e dados a obter. Não prometa pagamento, decisão ou inscrição já ocorridos.

## Dicas

Compensatória é clube→atleta, com piso dos salários mensais restantes e teto de 400 salários mensais no momento da ruptura pela LGE art. 86, § 3º. Indenizatória é o instituto diferente devido ao clube nas hipóteses do inciso I, sem mínimo geral de 100 salários. Novo emprego, modulação e abatimentos exigem análise concreta; não importe cálculo FIFA automaticamente nem prometa cláusula imune a qualquer revisão. Aviso-prévio e CLT arts. 479/480 não se somam por rotina a contrato esportivo a termo. Ruptura, dano moral e registro têm requisitos distintos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
