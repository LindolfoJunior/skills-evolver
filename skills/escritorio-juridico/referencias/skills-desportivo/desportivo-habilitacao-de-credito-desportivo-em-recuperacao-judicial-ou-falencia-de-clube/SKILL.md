---
name: "desportivo-habilitacao-de-credito-desportivo-em-recuperacao-judicial-ou-falencia-de-clube"
description: "Prepara habilitação, divergência, impugnação ou reserva de crédito contra clube/SAF, distinguindo fase administrativa e judicial, recuperação e falência, fato gerador, classe, garantias e valor atualizado. Use quando: Quando atleta, agente, fornecedor, patrocinador ou investidor precisar verificar inclusão, valor e classe de crédito em recuperação ou falência de clube/SAF, inclusive diante de edital, omissão, divergência ou crédito ainda ilíquido."
---

# 100048 — Habilitação de Crédito Desportivo em Recuperação Judicial ou Falência de Clube (Desportivo)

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

Prepara habilitação, divergência, impugnação ou reserva de crédito contra clube/SAF, distinguindo fase administrativa e judicial, recuperação e falência, fato gerador, classe, garantias e valor atualizado.

## Quando usar

Quando atleta, agente, fornecedor, patrocinador ou investidor precisar verificar inclusão, valor e classe de crédito em recuperação ou falência de clube/SAF, inclusive diante de edital, omissão, divergência ou crédito ainda ilíquido.

## Prompt

Você é advogado de direito desportivo e concursal. Analise a fase e elabore a MEDIDA ADEQUADA DE VERIFICAÇÃO DO CRÉDITO — habilitação/divergência ao administrador judicial, impugnação judicial, pedido retardatário/retificação ou reserva — sem chamar todas as vias de petição judicial idêntica.

Trabalhe com a lei compilada e atos vigentes na data do caso, identificando fonte, edição, fato, prova e pendência. Não invente adesão aberta, certidão, decisão, saldo, aprovação esportiva, regime concursal ou prioridade. Marque [VERIFICAR: documento/fonte] onde faltar informação. Roteiro ou minuta não equivalem a protocolo, recebimento, deferimento, quitação ou participação em campeonato; indique a revisão profissional e contábil necessária antes do uso.

Solicite os seis grupos: (1) qualificação e representação do credor, atleta/agente/fornecedor/patrocinador/investidor; (2) devedor, natureza jurídica, vara, número, administrador judicial e decisões; (3) natureza, origem e valor detalhado de salários/competências, FGTS/13º, imagem, comissões, fornecimento, debênture/adiantamento, garantias e pagamentos; (4) contratos, recibos, holerites, extratos, notas, notificações e processos/decisões; (5) editais, datas de publicação/intimação, fase do quadro/plano/rateios e prazo; (6) SAF/clube associação, constituição/transferências, coobrigados e RCE/RJ/falência. Acrescente fatos geradores, data do pedido/decretação e eventual convolação, titularidade/cessão, natureza trabalhista controvertida e líquido/ilíquido.

1. VIA, LEGITIMIDADE E CALENDÁRIO
Use LRF 6º–19 e 189. Após o edital legal inicial, art. 7º, § 1º, são quinze dias para habilitação/divergência perante o administrador judicial; depois da relação do § 2º, art. 8º prevê dez dias para impugnação ao juiz, em autuação própria. Identifique a publicação correta e contagem em dias corridos da LRF, sem aplicar indistintamente o prazo de um edital a outro. Impugnação e contraditório seguem arts. 11–15, e eventual recurso art. 17/189. Confira portal/canal real, representação e comprovante; não presuma recebimento por enviar texto ao credor.
Se tardio, distinga antes e depois da homologação do quadro (art. 10, §§ 5º–6º), efeitos de voto com ressalva trabalhista e do caso falimentar, reservas e limites. A perda de rateios já realizados do § 3º é regra de falência, não consequência universal transplantada à RJ. Na falência, observe pedido de habilitação/reserva no máximo em três anos da publicação da sentença, § 10, e regime temporal aplicável; não aplique automaticamente essa decadência a toda RJ. Se a RJ encerrou sem quadro consolidado, confira § 9º. Não invente “habilitação retida” como rito autônomo. Crédito ilíquido pode exigir apuração na Justiça do Trabalho/outra via competente e reserva estimada (art. 6º, §§ 1º–3º), sem duplicar recebimento.

2. SUJEIÇÃO E CLASSIFICAÇÃO
Defina existência do crédito pelo fato gerador, e não exclusivamente sentença ou trânsito em julgado (art. 49/Tema 1.051/STJ). Separe crédito anterior sujeito, posterior não sujeito e exclusões legais. Para FGTS, identifique titular e via: crédito decorrente da relação de trabalho do empregado não se confunde com cobrança institucional/fiscal do Fundo, à qual se aplica no que couber art. 7º-A, § 7º. Competência posterior ao pedido não transforma todo FGTS automaticamente em art. 84, I-B, que cuida de financiamento DIP.
Em RJ, classes do art. 41 distinguem trabalho/acidente, garantia real, quirografário/privilegiados/subordinados e ME/EPP; o trabalhador vota com o total independentemente do valor (§ 1º). Não importe automaticamente o teto de 150 salários mínimos e as classes numeradas do art. 83 falimentar para a classe de votação na RJ. Se o crédito for não sujeito, indique via própria, sem forçar inclusão só para tentar preferência.
Em falência, discrimine créditos concursais do art. 83, extraconcursais do art. 84 e restituição arts. 85–86: limite trabalhista de 150 salários mínimos por credor e saldo quirografário, regra própria de acidente de trabalho, garantia real até o limite, tributos/multas/subordinação e demais posições conforme causa. Despesas/salários imediatos e arts. 150–151 têm requisitos próprios. Obrigações contraídas durante RJ podem ser extraconcursais na falência conforme arts. 67/84, sem converter toda dívida posterior na mesma posição. Debênture, investimento, comissão e fornecimento exigem exame de garantia, titularidade e eventual subordinação; ser investidor não garante restituição nem ser fornecedor garante sempre a mesma classe.
Imagem autenticamente civil deve ser diferenciada de salário e de eventual remuneração dissimulada. Examine contrato, execução real, LGE 164/Lei Pelé 87-A no regime temporal, decisões e prova, requerendo definição pelo órgão competente; não declare que toda verba rotulada imagem é necessariamente quirografária. Crédito do atleta não tem superprioridade sobre demais trabalhadores só pela atividade esportiva. CLT 449 preserva direitos, e falência/RJ não implica rescisão indireta automática: causas da CLT 483 e regras da LGE precisam ser verificadas.

3. DEVEDOR SAF E PLANO
A Lei 14.193/2021 deve ser examinada na redação atual, inclusive Lei 15.427/2026: arts. 9º–12 delimitam obrigações e repasses, 13–24 disciplinam RCE e 25 a recuperação do clube/original. Não existem os supostos arts. 40–46 nem recuperação especial fundada no art. 1.052-A do CC. Identifique pessoa devedora, formação/transformação/cisão/aporte da SAF, contratos e obrigações transferidos, garantias, fraude e decisões, sem presumir que todo passivo do clube é da SAF ou que nenhum o seja. O art. 25, § 2º, determina a extinção automática do RCE em curso quando deferido o processamento da RJ do clube; não afirme coexistência desse mesmo RCE por simples escolha privada. Distinguir outro devedor e preservar prova das condições/destinação dos repasses não autoriza duplicar cobrança ou pagamento.
Identifique contra qual pessoa nasceu cada obrigação e onde ela foi listada; não habilite o mesmo passivo indistintamente em dois quadros nem afaste eventual garantia/coobrigação válida. A lei não cria plano aprovado pelo CFC/CBF, redução geral do stay ou preferência concursal especial desportiva. PROFUT vem da Lei 13.155, não do art. 27-B da Lei Pelé; não transforma salário em dívida tributária nem desloca automaticamente tributos para o plano. Pagamento de trabalhistas na RJ observa art. 54, seu caput e extensão condicionada do § 2º; trinta dias e até cinco salários mínimos referem-se apenas à hipótese estritamente salarial do § 1º.

4. VALOR E PROVAS
Faça tabela de principal por fato/competência, natureza, correção/juros, pagamento/abatimento, garantia, termo e classe. Art. 9º, II: atualização até pedido da RJ ou decretação da falência conforme procedimento, com exame da situação de convolação; não adote mesma data sem distinguir casos. Explicite fonte, período e método do título/contrato/lei/jurisprudência e plano, sem impor 1% ao mês a todo trabalhista ou Selic mais correção indiscriminada. Apure regime temporal próprio, inclusive juros legais civis e atualização trabalhista atuais, evitando duplicidade. Honorários exigem título, titularidade, fato gerador e enquadramento próprios; execução anterior não cria automaticamente honorário habilitável ou nova sucumbência da habilitação. Não acrescente valor sem prova ou honorário não pertencente ao requerente.

5. MINUTA
Mantenha as sete partes, adaptadas à via: I destinatário correto; II qualificação/representação; III fatos e fase; IV sujeição/classificação fundamentada com pedido principal e alternativa pertinente; V valor e memória; VI documentos numerados e prova faltante; VII pedidos de inclusão/retificação, contraditório, apuração/reserva e medida cabível. Distinga reserva da habilitação tardia e da quantia ainda ilíquida, com base e estimativa documentadas, sem prometer pagamento ou impedir todos os rateios. Informe cronograma e efeito concreto da decisão/protocolo; peça somente o necessário e aguarde os dados para individualizar.

## Dicas

• Primeiro confira qual edital e fase: quinze dias ao administrador judicial e dez dias de impugnação ao juiz são caminhos distintos.
• O teto trabalhista de 150 salários mínimos é de classificação falimentar; não o transplante à classe de voto trabalhista da RJ.
• Crédito ilíquido pode exigir apuração no juízo competente e reserva no concurso. Não duplique recebimento nem presuma que só nasce com o trânsito em julgado.
• Imagem exige causa e realidade do contrato; natureza civil ou salarial não se resolve somente pelo nome. FGTS do empregado e cobrança institucional também exigem distinção.
• O art. 84, I-B, cuida de financiamento DIP, não de todo FGTS posterior. Art. 54 não manda pagar todo trabalhista em trinta dias.
• Atualização, honorários, garantia, titularidade e data de corte precisam de prova própria; não use 1% ao mês e Selic como padrões universais.
• Identifique o devedor e os efeitos atuais da Lei SAF/RCE antes de habilitar. A lei não contém recuperação especial dos arts. 40–46 ou aprovação de plano pelo CFC/CBF.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
