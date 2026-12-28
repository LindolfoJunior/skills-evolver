---
name: "contratos-earn-out-clausula-e-analise"
description: "Estrutura preço contingente por desempenho com métricas, fórmula, período, governança, informação, apuração, garantias e solução de divergências, separando remuneração por serviços e outros ajustes. Use quando: Quando aquisição ou investimento deixa parcela do preço sujeita a metas futuras e exige conciliar expectativas, conferir critérios contábeis, proteger acesso a dados e tratar mudança de gestão, venda ou encerramento do negócio."
---

# 100020 — Earn-Out — Cláusula e Análise (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura preço contingente por desempenho com métricas, fórmula, período, governança, informação, apuração, garantias e solução de divergências, separando remuneração por serviços e outros ajustes.

## Quando usar

Quando aquisição ou investimento deixa parcela do preço sujeita a metas futuras e exige conciliar expectativas, conferir critérios contábeis, proteger acesso a dados e tratar mudança de gestão, venda ou encerramento do negócio.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

CONTEXTO E NATUREZA. Obtenha operação, partes/poderes/cliente, setor, preço-base, máximo pretendido do earn-out, métricas e histórico do alvo, datas signing/closing, período proposto, gestão e permanência do fundador, contabilidade, risco/garantias e documentos. Distinguir preço contingente, preço fixo diferido, ajuste de dívida/caixa/capital de giro, indenização e pagamento por trabalho/serviços. O nome earn-out não torna toda parcela contrato aleatório nem salário ou ganho de capital automaticamente. CC, arts. 121 a 130, 421 a 425 e 482 a 489, conforme objeto; art. 482 trata de consenso em objeto/preço na venda pura, não é regra de compra e venda com condição. Critérios devem permitir preço objetivamente determinável; fixação ao arbítrio exclusivo de uma parte é vedada (489), e condição puramente potestativa/manipulada tem arts. 122/129.

MÉTRICA E CÁLCULO. Escolher faturamento/receita bruta ou líquida, EBITDA/LAJIDA, lucro ajustado ou metas operacionais adequadas, com unidade e fonte. Definir reconhecimento, regime contábil e reconciliação, escopo de empresa/unidade/grupo, período de corte, cancelamentos/devoluções, impostos, inadimplência, descontos, operações entre relacionadas, despesas extraordinárias, alocação de custos corporativos, aquisições/vendas e mudanças de política. Competência ou caixa não é escolha universal imposta pelo rótulo; definir critério consistente e seus efeitos com contador, sem declarar leitura/atendimento de todos os pronunciamentos IFRS/CPC não conferidos.
Normas contábeis obrigatórias prevalecem na escrituração e divulgação; ajustes contratuais de preço devem ser conciliados, sem autorizar balanço falso. Para períodos no âmbito e vigência da Resolução CVM 156/2022, a divulgação voluntária de LAJIDA/LAJIR pelas companhias abertas distingue cálculo e ajustado, conciliação e justificativas. Conferir a transição já publicada: Resolução CVM 237/2025 revoga a 156 ao entrar em vigor em 1º de janeiro de 2027 e torna obrigatório o CPC 51 às companhias abertas nos exercícios iniciados nessa data ou depois; Resolução CVM 238/2025 aplica o Documento de Revisão 28 nesse mesmo marco, com versão retificada em 2026. Não manter a 156 como regra atemporal nem importar automaticamente o regime de companhia aberta a toda empresa privada. Se a métrica contratual se refere a essas regras, identificar período, versão e ajustes em anexo; prever tratamento de mudança de padrão e conciliação, com validação contábil, sem redefinir retroativamente o preço por mera troca de nomenclatura ou contrariar norma obrigatória. Não confundir medidas contratuais, divulgação de métricas e demonstrações legais.
Estabelecer início e fim, apuração anual/semestral ou outro período escolhido, janela de medição, data da entrega do demonstrativo, objeção e pagamento; não prazo legal obrigatório de um a três anos ou apuração anual. Fórmula deve fixar limiar, faixa, percentual/valor, piso/teto, degraus versus proporcionalidade, valores negativos, moeda/câmbio permitido e arredondamento; vedar dupla contagem entre períodos e outras parcelas. Anexo com cenários fictícios abaixo/no/acima do limiar e teto deve ser aritmeticamente conferível, sem prometer preço ou resultado futuro.

CONDUTA E MUDANÇAS. Pactuar autonomia gerencial e salvaguardas proporcionais de informação/segregação: contabilidade da unidade, alocação de clientes/receitas/custos, orçamento/investimentos escolhidos, transações intragrupo, reorganização e continuidade. Não presumir obrigação do comprador de maximizar a parcela a qualquer custo ou veto absoluto do vendedor a toda gestão; não permitir desvio malicioso que frustre condição. Definir efeito de venda/controle/reorganização, descontinuação, morte/incapacidade e força maior; aceleração, substituição de métrica, estimativa ou quitação são alternativas a negociar com fórmula, não pagamento integral legal automático por toda venda.
Se fundador permanece como empregado/prestador/administrador, separar funções, poderes, contraprestações e saída; verificar regime trabalhista/societário e fiscal efetivo. Não recomendar indiscriminadamente proibição de demissão ou equivalência de toda dispensa ao earn-out máximo. Compra de participação não permite disfarçar remuneração por trabalho; CLT, arts. 9/457/468, e normas próprias podem incidir conforme fatos, sem enquadramento ou isenção garantidos pela cláusula.

APURAÇÃO, DISPUTA E PAGAMENTO. Comprador/gestor entrega demonstrativo e documentação em prazo definido; vendedor/beneficiário tem acesso proporcional, confidencialidade e oportunidade de objeção fundamentada. Regras de revisão por contador/auditor devem definir independência, nomeação/substituição, escopo técnico, limites, procedimento, prazo, honorários e efeito do laudo, sem chamar todo perito de árbitro. Questões jurídicas, fraude e validade seguem via competente/convenção válida; não suprimir controle por texto genérico ou impor arbitragem não consentida. Custos não precisam ser sempre iguais: pactuar critério proporcional e verificável. Pagar parcela incontroversa, disciplinar mora, compensação/retenção e controvérsia sem confisco automático.
Garantias de preço (escrow/retenção/fiança bancária/pessoal/garantia real) exigem devedor, valor, prazo, cobertura e forma; nem todo contrato com acionistas dá fiança válida nem toda conta é patrimônio imune a credor. Avaliar solvência e custo, anuências e limites, liberação e disputa, com garantias próprias em anexo. Tratamento contábil/tributário depende de operação, beneficiário, data e natureza real; não resultado líquido ou dedutibilidade assegurados. Evitar desconto duplicado de passivo como ajuste, perda e redução de meta.

SAÍDA. (1) CLÁUSULA DE EARN-OUT com referências aos anexos, escolhas e métricas. (2) MODELO DESCRITIVO DE DEMONSTRAÇÃO com campos de fonte, ajuste, justificativa, cálculo, teto/piso, parcela paga/pendente e contestação. (3) ANÁLISE DE RISCOS específicos e cenários de conduta/mudança, com revisão contábil/fiscal e dados faltantes. Não inventar ranking de causas de litígio ou afirmar auditoria realizada, meta atingida, garantia constituída ou pagamento devido sem prova.
Contexto do contrato: [DESCREVA O TIPO DE OPERAÇÃO, AS PARTES, O SETOR, O PREÇO BASE, O VALOR MÁXIMO DO EARN-OUT, AS MÉTRICAS RELEVANTES DO NEGÓCIO E O HISTÓRICO DE RESULTADOS DO ALVO]

## Dicas

• Preço contingente não se confunde com ajuste de preço ou pagamento pelo trabalho do fundador; qualifique fatos e regime fiscal/trabalhista.
• Defina perímetro, ajustes, reconhecimento, dados e fórmula com contador; métrica privada não dispensa escrituração/divulgação corretas.
• A CVM 156 tem transição já publicada para as Resoluções 237/238 e exercícios iniciados a partir de 1º de janeiro de 2027; fixe período e método sem aplicar automaticamente regra de companhia aberta a toda empresa.
• Saída do gestor ou venda do negócio precisa de consequência escolhida e calculável, sem aceleração máxima automática em toda hipótese.
• Auditor técnico e árbitro têm poderes diferentes; preserve acesso, objeção, parcela incontroversa e garantias efetivamente constituídas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
