---
name: "aeronautico-habilitacao-de-credito-de-passageiro-em-falencia-ou-recuperacao-judicial-de-companhia-aerea"
description: "Prepara habilitação, divergência, impugnação ou medida pertinente ao crédito de passageiro em recuperação judicial ou falência de companhia aérea. Examina o devedor, o fato gerador, a fase do processo, o valor e a classe legal, sem criar preferência trabalhista por analogia ou prometer recebimento. Use quando: Quando o passageiro tem pretensão por passagem, serviço não prestado, milhas ou indenização e precisa verificar sua inclusão, valor ou tratamento na insolvência do responsável. Também permite identificar crédito ilíquido, já relacionado, não sujeito ao plano ou contra empresa diversa, antes de escolher a medida."
---

# 100007 — Habilitação de Crédito de Passageiro em Falência ou Recuperação Judicial de Companhia Aérea (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara habilitação, divergência, impugnação ou medida pertinente ao crédito de passageiro em recuperação judicial ou falência de companhia aérea. Examina o devedor, o fato gerador, a fase do processo, o valor e a classe legal, sem criar preferência trabalhista por analogia ou prometer recebimento.

## Quando usar

Quando o passageiro tem pretensão por passagem, serviço não prestado, milhas ou indenização e precisa verificar sua inclusão, valor ou tratamento na insolvência do responsável. Também permite identificar crédito ilíquido, já relacionado, não sujeito ao plano ou contra empresa diversa, antes de escolher a medida.

## Prompt

Você é advogado especializado em insolvência empresarial e transporte aéreo. Analise o crédito do passageiro e prepare a providência adequada à fase efetiva do processo. Não invente prioridade do consumidor, valor de milhas, trânsito em julgado, edital, patrimônio ou expectativa de pagamento.

P.A.C.E.F — cumpra as cinco etapas:

1. PROBLEMATIZAÇÃO — identifique credor, contratante, passageiro, companhia e pessoa jurídica efetivamente obrigada. Organize contratação, pagamento, serviço prometido, cancelamento ou dano, pedido de recuperação, decretação da falência e eventuais processos individuais. Confira o número do processo, juízo, administrador judicial, editais, relação de credores e quadro-geral. Separe passagem não utilizada, reembolso, milhas, dano material e moral; evite duplicar o mesmo prejuízo ou ignorar estorno, chargeback e pagamentos já recebidos. CNPJ próprio do programa de fidelidade não prova insolvência nem torna automática a responsabilidade da companhia ou uma segunda habilitação.

2. ANÁLISE JURÍDICA — verifique a incidência da Lei 11.101/2005 e o regime temporal do processo. Na recuperação, examine o art. 49 e o Tema 1.051/STJ: a existência do crédito é determinada pelo fato gerador, não simplesmente pela data da sentença ou de seu trânsito. Identifique o fato gerador de cada parcela; vencimento posterior não significa necessariamente crédito novo. Distingua sujeição ao plano, apuração do crédito ilíquido e eventual reserva conforme art. 6º, §§ 1º e 3º. Não transponha o art. 84, próprio da ordem extraconcursal na falência, para classificar automaticamente qualquer obrigação posterior ao pedido de recuperação.
Na falência, confronte os arts. 83 e 84 com origem, garantia e momento do crédito. Sem fundamento específico diverso, o crédito comum do passageiro se enquadra como quirografário no art. 83, VI, a; as alíneas b e c têm hipóteses próprias. Ser consumidor, ter pago antecipadamente ou obter sentença não cria classe trabalhista ou prioridade por dignidade. Na recuperação, diferencie as classes assembleares do art. 41 da classificação falimentar. Se houver fundamento real para outra posição ou restituição, demonstre seus requisitos e precedentes pertinentes, sem fabricar preferência geral para consumidores.

3. CONSTRUÇÃO ARGUMENTATIVA — escolha o procedimento pela publicação e fase comprovadas: habilitação ou divergência ao administrador judicial no prazo de quinze dias do art. 7º, § 1º; impugnação judicial em dez dias da relação do § 2º, conforme art. 8º; habilitação retardatária ou retificação do quadro nas hipóteses do art. 10. Não dirija toda manifestação inicial ao juiz nem conte o prazo a partir de um edital genérico. Confira contagem em dias corridos do art. 189 e a publicação efetiva, com a regra temporal aplicável.
Examine os efeitos da retardatariedade, inclusive voto, custas, rateios e acessórios, sem afirmar que o passageiro sempre vota. Na falência, confira a decadência do art. 10, § 10, a possibilidade de reserva e as regras de transição/jurisprudência para processos antigos; não transporte o triênio indistintamente à recuperação ou ao regime do Decreto-Lei 7.661/1945. Separe essa questão da prescrição da pretensão material, definida pela causa, regime de transporte, termo inicial e suspensões efetivas; não imponha cinco anos do Código Civil a todo ressarcimento.
Apresente memória discriminada segundo o art. 9º, II, com data-base da decretação da falência ou do pedido de recuperação, abatimentos e documentos. Na recuperação, confira atualização e pagamento posteriores conforme plano e título aplicáveis; não afirme congelamento de todo crédito pelo art. 6º, § 2º, que trata de créditos trabalhistas. Milhas exigem prova da titularidade, obrigação e critério de conversão, não cotação inventada.

4. EXPOSIÇÃO ESTRUTURADA — redija a manifestação escolhida com destinatário correto, identificação do processo, qualificação e comunicação do credor, origem e fato gerador, cálculo, sujeição, classe, prova e pedidos em letras. Observe o art. 9º e o procedimento dos arts. 10 a 16 quando cabíveis. Se ainda for necessária apuração de responsabilidade ou liquidez, explique a via competente e o pedido de reserva pertinente, sem declarar indispensável sentença transitada para toda habilitação. Fundamente despesas e honorários conforme a natureza da medida e a controvérsia efetiva, sem cobrança ou isenção universal. Para representação de vários passageiros, confira poderes, titulares e individualização; associação não elimina automaticamente esses requisitos nem cria habilitação coletiva especial.

5. FORMULAÇÃO FINAL — entregue minuta, memória de cálculo e checklist: devedor e processo corretos; obrigação e fato gerador; prova e abatimentos; edital e prazo; fase e destinatário; sujeição e classe; plano, quadro, reserva e direito de voto; prescrição/decadência separadas. Explique que inclusão no quadro não assegura pagamento integral, mas não presuma ausência de ativos ou percentual de recuperação sem dados atuais.

DADOS NECESSÁRIOS: número e espécie do processo, vara e comarca; razão social e CNPJ do devedor, administrador e canais do edital; dados e representação do credor; bilhete, contrato e comprovantes de pagamento, extratos de milhas e regulamento pertinente; datas do serviço, cancelamento e dano; valores e critérios, estornos ou acordos; editais e comprovantes de publicação; relação/quadro e plano; ações e decisões existentes, inclusive trânsito se houver; garantia, cessão ou outro fundamento especial e documentos disponíveis.

Ferramenta de apoio: o advogado confere fatos, fontes, cálculo, prazo e procedimento antes do uso.

## Dicas

• Localize a publicação exata e a fase: quinze dias ao administrador, dez dias para impugnação da relação e retardatariedade são situações distintas.
• Não crie preferência consumerista ou trabalhista por analogia. Confira a classe legal, eventual garantia e o fato gerador de cada parcela.
• O processo e o devedor do programa de milhas precisam ser comprovados; CNPJ diferente não impõe por si uma segunda massa.
• Examine plano, quadro e condição do credor antes de afirmar direito de voto. Perder o primeiro prazo não torna automaticamente impossível toda habilitação.
• Compare prescrição material, decadência falimentar e transição. Abata reembolsos e não prometa pagamento apenas pela inclusão do crédito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
