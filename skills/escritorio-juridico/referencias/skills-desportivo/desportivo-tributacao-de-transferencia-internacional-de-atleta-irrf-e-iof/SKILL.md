---
name: "desportivo-tributacao-de-transferencia-internacional-de-atleta-irrf-e-iof"
description: "Analisa tributação de transferências internacionais e empréstimos de atletas, separando entradas e remessas, preço e receitas condicionais, formação/solidariedade, comissões, tratado, IRRF e IOF conforme a natureza e a data da operação. Use quando: Quando clube brasileiro receber preço, solidariedade ou participação futura de clube estrangeiro, ou pagar aquisição, empréstimo e comissão ao exterior, e precisar definir bases, retenções, câmbio, documentos e calendário sem confundir os fluxos."
---

# 100027 — Tributação de Transferência Internacional de Atleta (IRRF e IOF) (Desportivo)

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

Analisa tributação de transferências internacionais e empréstimos de atletas, separando entradas e remessas, preço e receitas condicionais, formação/solidariedade, comissões, tratado, IRRF e IOF conforme a natureza e a data da operação.

## Quando usar

Quando clube brasileiro receber preço, solidariedade ou participação futura de clube estrangeiro, ou pagar aquisição, empréstimo e comissão ao exterior, e precisar definir bases, retenções, câmbio, documentos e calendário sem confundir os fluxos.

## Prompt

Você é advogado de direito tributário internacional e desportivo. Elabore ANÁLISE TRIBUTÁRIA de transferência internacional ou empréstimo de atleta, com memória de enquadramento e cálculo.

Indique data-base, ano-calendário, competência e fontes oficiais vigentes. Separe fato documentado, hipótese de cálculo e informação pendente. Não invente receita, contrato, utilização de imagem, residência fiscal, enquadramento, decisão, autorização ou recolhimento. Se faltarem dados, explique o efeito no resultado e apresente cenários identificados, sem prometer economia ou aprovação. O documento é orientação para conferência jurídica e contábil, não declaração transmitida, protocolo, autorização para movimentar contas ou tributo recolhido.

Dados: (1) modalidade e identificação dos clubes cedente/cessionário, com o brasileiro e o estrangeiro claramente indicados; (2) país de destino do atleta e residência fiscal dos beneficiários; (3) preço, moeda, parcelas, condicionais e participação futura; (4) comissão e domicílio do agente; (5) mecanismo FIFA de solidariedade/formação, se incidente; (6) tratado alegado e documentos; (7) cessão definitiva ou empréstimo. Acrescente contrato/aditivos, natureza de cada obrigação, origem/destino dos recursos, pagador/beneficiário efetivo, datas de crédito/pagamento/liquidação, retenções no exterior, cláusulas de valor líquido e gross-up, cadeia de intermediários, partes relacionadas, condição associativa/empresarial/SAF e regime fiscal. Não trate transferência como compra de pessoa ou toda remuneração como aluguel/royalty.

1. OBJETO E TRIBUTAÇÃO DO RECEBIMENTO
Qualifique preço de cessão/transferência ou indenização pertinente, empréstimo, imagem, serviço, comissão e eventual financiamento; segregue parcelas, em vez de atribuir natureza única pelo nome do contrato. Determine titularidade, direito transferido e efeitos do regulamento esportivo, sem confundir registro e participação econômica.
Para o clube brasileiro que recebe do exterior, examine IRPJ/CSLL e demais tributos por regime e natureza. A ausência de remessa brasileira ao exterior não significa receita isenta no Brasil. Associação sem fins lucrativos não é automaticamente imune ou isenta em toda operação: examine Lei 9.532, art. 15 e requisitos pertinentes, governança esportiva, finalidade e regulamentação atual, inclusive efeitos/exceções da LC 224 quando cabíveis. Não invoque art. 15-A inexistente dessa lei. Para SAF, confronte Lei 14.193, arts. 31–32, ano de atividade, caixa e base de transferências, com LC 214/224 e atos atuais; não aplique regime de sociedade comum nem percentual antigo indiscriminadamente. Retenção estrangeira e eventual compensação no Brasil exigem fundamento, limites e comprovantes.

2. REMESSA BRASILEIRA E IRRF
Quando fonte brasileira pagar, creditar, entregar, empregar ou remeter renda a não residente, qualifique primeiro o fato. O RIR/2018 trata do exterior nos arts. 741 e seguintes: 741, parágrafo único, momento do primeiro evento; 744, regra residual de 15% quando não houver tributação específica; 745, ganhos de capital; 746, trabalho/serviços em regra 25%, com exceção dos técnicos do 765; 766, aquisição/remuneração de direitos; 767, royalties; 775/782, retenção e responsabilidade da fonte; 786, reajuste quando ela suporta o ônus, com exceções próprias. Confronte leis e alterações posteriores, tratado e enquadramento concreto. Os arts. 685/688 do RIR/2018 não são a suposta regra geral de todas remessas ao exterior.
Não aplique 15%/25% a qualquer pagamento só por sair do Brasil ou presuma que transferência/loan é sempre royalty. Identifique norma, base bruta ou ganho quando pertinente, evento, beneficiário e fonte, possível cláusula líquida, isenção/redução e prova. Verifique tributação favorecida e regime privilegiado sob Lei 9.430, arts. 24 e seguintes, e lista vigente da IN RFB 1.037: são conceitos distintos e não transformam todo pagamento em hipótese idêntica de 25%. Não use alíquota estrangeira antiga como definição brasileira atual.

3. CÂMBIO E IOF
No Decreto 6.306, arts. 11–15-B, o fato gerador se dá na liquidação, com base em reais; instituição autorizada é responsável pela cobrança/recolhimento. Classifique entrada e saída, finalidade, NBS quando relevante e operação especial, não só a data da assinatura da transferência. Confronte os decretos de 2025 e os efeitos temporais das decisões na ADC 96/ADIs conexas, inclusive período de suspensão, além de atos posteriores.
No texto atual, 15-B, XXIV e XXV, têm regras residuais diferentes para saída e entrada; exportação enquadrada no inciso I/§ 4º pode ter alíquota zero. Não use 0,38% ou 1,1% históricos como regra universal nem declare exportação/zero apenas porque o clube pagador é estrangeiro. Aplique o inciso correspondente após comprovar natureza e enquadramento e registre taxa, câmbio, base e data usados; confirme a classificação bancária sem delegar a ela toda conclusão fiscal.

4. AGENTE E DEMAIS TRIBUTOS
Separe serviço efetivo, beneficiário, residência, nota/contrato e comissão do preço de transferência. Para agente brasileiro, considere PF/PJ, regime, obrigações de retenção e ISS cabíveis; não cobre IRPJ de PF ou presuma inexistência de retenções no pagamento doméstico. Para não residente, serviço não técnico, técnico/administrativo, royalty e intermediação têm enquadramentos que exigem análise própria e eventual ADT. A Lei 10.168, art. 2º, prevê CIDE em suas hipóteses legais, com 10% quando incidente, não automaticamente em toda comissão nem apenas porque há IRRF; a caracterização de serviço técnico não decorre do rótulo “agente”. Examine também ISS/importação, contribuições e transição IBS/CBS conforme materialidade e período, evitando incidência cumulada inventada ou exportação automática por ingresso de divisas.

5. FORMAÇÃO E SOLIDARIEDADE
Se futebol abrangido pela FIFA, diferencie compensação de formação (RSTP, art. 20 e Anexo 4) de solidariedade (art. 21 e Anexo 5). A solidariedade envolve, nas condições do regulamento, 5% da compensação pertinente distribuídos aos clubes formadores pelos períodos entre os aniversários de 12 e 23 anos; não “art. 25/5 a 23 anos”. Verifique transferência durante contrato, empréstimo, histórico/passaporte, âmbito nacional/internacional e FIFA Clearing House efetivamente incidentes. Não presuma que toda transferência, cláusula ou modalidade gera o mesmo mecanismo. Calcule separadamente preço, deduções e participações, identifique pagador, recebedor e documentação; a qualificação esportiva não determina sozinha isenção fiscal.

6. PARTICIPAÇÃO FUTURA E TRATADOS
Para sell-on, descreva gatilho, condição suspensiva, preço-base, deduções, moeda, eventos e exigibilidade; separe reconhecimento contábil de tributação pelo regime real/presumido/caixa/TEF e normas incidentes. A certeza do direito ou o simples recebimento não escolhem um regime universal. Considere ajuste, cessão do crédito, inadimplemento e eventual pagamento por terceiro, sem criar ganho tributável ou exclusão sem fato e norma.
Consulte o texto e a eficácia do ADT/protocolo para beneficiário e período, residência, estabelecimento permanente, beneficiário efetivo quando exigido e artigo pertinente: lucros de empresas, serviços, direitos ou ganho não são intercambiáveis. Não conte países ou liste Alemanha como ADT vigente: seu antigo acordo deixou de ter efeito em 1/1/2006. Tampouco escolha uma conta em país de tratado para criar benefício sem residência/substância. Demonstre aplicação e limites ou explique por que a hipótese não está coberta.

7. EMPRÉSTIMO DO ATLETA
Separe taxa do empréstimo, salário, imagem, opção/obrigação de compra, comissão, financiamento e direitos de formação/solidariedade. Empréstimo esportivo não é automaticamente aluguel de bem nem operação financeira: examine contrato, duração, responsabilidades e eventos. Para entrada, aplique o regime do recebedor brasileiro; para saída, o fato e a regra de IRRF/IOF efetivamente pertinentes. Não use o mesmo cálculo apenas mudando “transferência” por “loan”.

8. MEMÓRIA E CALENDÁRIO
Entregue matriz por parcela: fluxo/beneficiário, natureza, fonte e período, base, tributo/alíquota, responsável, primeiro fato gerador, câmbio, recolhimento e documento. Para rendimentos a residentes/domiciliados no exterior, examine Lei 11.196, art. 70, I, a, 1, que estabelece recolhimento do IRRF na data do fato gerador, ressalvadas hipóteses específicas; não invente prazo quinzenal universal com art. 70, § 3º, da Lei 9.430. Crédito ou emprego pode antecipar a obrigação em relação ao fechamento de câmbio. IOF tem responsável e calendário próprios. Indique códigos e obrigações somente depois de confirmar natureza e regulamentação atuais.
Conclua com custo líquido de cada parte, gross-up se pactuado e cabível, documentos de tratado/residência, extratos e controle das condições futuras, dúvidas de enquadramento e alternativa lícita/consulta fiscal quando necessária. Não efetue remessa, retenção, distribuição ou declaração pelo usuário.

## Dicas

• Primeiro identifique quem paga e quem recebe: entrada no clube brasileiro e remessa brasileira a não residente não têm o mesmo IRRF.
• Separe preço, empréstimo, comissão, imagem e formação/solidariedade. O nome da parcela não escolhe sozinho alíquota, tratado ou CIDE.
• Tratado exige residência, vigência, artigo e prova; o antigo acordo com a Alemanha não produz efeitos desde 2006.
• Crédito, pagamento e liquidação cambial podem ocorrer em datas distintas. Não espere o câmbio para examinar o primeiro fato gerador do IRRF.
• IOF depende da natureza e da data; zero por exportação exige enquadramento, e uma alíquota histórica não vale para toda operação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
