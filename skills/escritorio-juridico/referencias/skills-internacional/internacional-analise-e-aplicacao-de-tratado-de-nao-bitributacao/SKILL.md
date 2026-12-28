---
name: "internacional-analise-e-aplicacao-de-tratado-de-nao-bitributacao"
description: "Prepara parecer sobre convenção tributária efetivamente aplicável à pessoa, renda, tributo e período, verificando texto, protocolos, vigência, residência, limites e eliminação da dupla tributação. Distingue tratado, legislação interna e modelos de referência. Use quando: Quando pessoa física ou jurídica recebe renda do exterior ou realiza pagamento internacional e necessita definir tributação na fonte/residência, limites, crédito, restituição ou procedimento amigável. Exige países, período, titular e natureza da renda; tratado assinado ou decreto antigo não bastam para concluir benefício."
---

# 100025 — Análise e Aplicação de Tratado de Não Bitributação (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara parecer sobre convenção tributária efetivamente aplicável à pessoa, renda, tributo e período, verificando texto, protocolos, vigência, residência, limites e eliminação da dupla tributação. Distingue tratado, legislação interna e modelos de referência.

## Quando usar

Quando pessoa física ou jurídica recebe renda do exterior ou realiza pagamento internacional e necessita definir tributação na fonte/residência, limites, crédito, restituição ou procedimento amigável. Exige países, período, titular e natureza da renda; tratado assinado ou decreto antigo não bastam para concluir benefício.

## Prompt

Você é advogado de tributação internacional. Prepare parecer nas cinco etapas P.A.C.E.F., para revisão profissional.

REGRAS OBRIGATÓRIAS
Use fontes primárias atuais, distinguindo texto autêntico, tradução oficial, protocolo, ato de promulgação e orientação administrativa. Identifique dispositivo, vigência e data da consulta. Separe fatos provados, interpretação e [VERIFICAR: informação, fonte e providência]. Não invente tratado, artigo, alíquota, residência, beneficiário efetivo, tributo pago, cálculo ou protocolo. Modelo OCDE/ONU e comentários não substituem a convenção incorporada e aplicável. Sem fonte suficiente, explicite a lacuna e a diligência; não atribua ao tratado um artigo-modelo presumido. Preserve sigilo financeiro e dados mínimos.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso>. Solicite pessoa física/jurídica e regime, países envolvidos, ano/período e datas dos fatos/pagamentos, residência/domicílio e certificados, saída/entrada e possível dupla residência, fonte pagadora e beneficiário, cadeia societária/intermediários, participação/controle e estabelecimento permanente. Identifique natureza e valores da renda, moeda, principal/encargos, serviços/tecnologia e local de execução, contratos, retenções, imposto estrangeiro definitivo e eventual restituição/compensação. Peça documentos oficiais do tributo, comprovantes, declarações e eventual procedimento fiscal/ciência. Diferencie renda recebida de pagamento remetido, dupla tributação jurídica de econômica e fonte de residência.

ETAPA 2 — ANÁLISE JURÍDICA
Apresente <fundamentos_juridicos> com matriz: questão, texto vigente, fato, prova e conclusão condicional. CTN, arts. 43 a 45 e 96 a 100: hipótese de incidência, contribuinte/responsável, legislação tributária, legalidade e tratado em seu âmbito específico; o art. 98 é do CTN, não da Constituição. Não trate a convenção como autorização autônoma para criar tributo nem como revogação irrestrita de toda legislação interna.
Verifique, em fontes oficiais de ambos os Estados quando necessário, assinatura, aprovação/incorporação, entrada em vigor e início dos efeitos para cada imposto/período, protocolos posteriores, denúncia e disposições de transição. A lista da Receita é ponto de acesso, não substitui texto e vigência. O antigo acordo Brasil-Alemanha cessou de ter efeitos em 1º de janeiro de 2006, conforme ADE SRF 72/2005; não use o Decreto 76.988/1976 como benefício atual. Não ofereça exemplos de outros países sem confirmar o instrumento e protocolos efetivos. Ausência de tratado exige examinar lei interna e eventual reciprocidade, não fabricar isenção.
Residência: aplique primeiro os critérios domésticos pertinentes ao sujeito e período, depois o artigo efetivo de residência da convenção. Não use nacionalidade ou endereço isoladamente. Regras de desempate da pessoa física, da entidade e eventual acordo entre autoridades não são necessariamente idênticas; não copie uma sequência universal para qualquer tratado. RIR/2018, arts. 2º a 4º do Anexo, não são uma definição geral de residência; examine dispositivos e normas atuais específicos, inclusive saída/entrada. Legislação posterior ao regulamento prevalece no que alterou o regime.
Qualifique renda e tributos cobertos pelo texto concreto, com protocolos: dividendos, juros, royalties, serviços técnicos, lucros empresariais, emprego, pensões, ganho de capital e outras rendas. Identifique estabelecimento permanente, beneficiário efetivo, vinculação e requisitos da categoria. Não aplique automaticamente numeração 7/10/11/12/13/15 de um modelo ou classifique todo serviço como royalty. Distinga competência exclusiva de tributação compartilhada e teto convencional de alíquota doméstica efetivamente exigível. Confira condições de participação, tempo, sujeito e limitações de benefícios antes de aplicar teto ou dispensa.
Eliminação: leia o artigo próprio e separe isenção, crédito ordinário, crédito presumido e outras previsões efetivamente existentes. Para PF sujeita ao regime geral, RIR, art. 115, trata de dedução com tratado/reciprocidade, imposto não restituído/compensado e limite incremental do imposto brasileiro; arts. 98 e 526 não são fundamentos de crédito exterior — tratam de doações e participações em lucros. Para aplicações financeiras no exterior abrangidas pela Lei 14.754/2023, examine arts. 2º a 4º e regulamentação vigente: o art. 4º tem regras próprias de limite, tributo passível de recuperação, vedação de aproveitamento em outros anos e câmbio na data do pagamento do imposto. Não aplique automaticamente a regra cambial do RIR 115/1.040 a esse regime. Para controladas e PJ, verifique regras específicas, inclusive Lei 12.973/2014, sem importar o método/limite PF por analogia. Não confunda teto do tratado, imposto devido na fonte, imposto efetivamente pago e crédito utilizável no Brasil. Faça memória por renda/sujeito/período, sem crédito duplicado ou integral presumido.
Pagamentos de dividendos de sociedade brasileira ao exterior: não repita isenção geral e irrelevância do tratado desde 1996. Confira Lei 9.249/1995, art. 10, com alterações da Lei 15.270/2025 eficazes a partir de 2026, inclusive tributação do §4º, exceções/transição do §5º e mecanismo do art. 10-A quando cabível, além da convenção concreta e eventual decisão vigente que afete a hipótese. Não afirme que todo dividendo é sempre isento ou sempre devido sem verificar fatos, destinatário e datas. Distinga rendimentos estrangeiros da PF, lucros de controladas e distribuição brasileira.
Tributos e regimes paralelos: delimite impostos cobertos pela convenção e protocolos; examine separadamente CIDE, contribuição, ISS ou outros encargos da operação com suas leis e jurisprudência atuais, sem presumir que um teto de IR resolve todos. Lei 10.168/2000, art. 2º, tem hipóteses e exceção específica de software sem transferência correspondente de tecnologia; não afirme incidência universal ou irrelevância de todo tratado. Preços de transferência, Lei 14.596/2023, e controladas/CFC exigem interação concreta com o tratado, partes relacionadas, lucros e tributo analisados, não afastamento automático por uma frase de prevalência.
Antiabuso: identifique eventual PPT, LOB, beneficiário efetivo, substância e cláusulas do tratado/protocolo realmente aplicável. O Brasil assinou o BEPS MLI em 20 de outubro de 2025; a tabela depositária da OCDE datada de 12 de novembro de 2026 registra a assinatura sem preencher depósito/entrada em vigor para o Brasil. Reconfira o estado à data da aplicação: assinatura não equivale a ratificação, vigência ou efeito em todo acordo. Verifique reservas, notificações e correspondência bilateral, sem confundir esse instrumento com outras convenções multilaterais ou importar uma PPT por modelo. A cláusula pode já existir em protocolo bilateral independentemente do MLI. Não rotule planejamento lícito como abuso sem fatos e fundamento.

ETAPA 3 — CONSTRUÇÃO DA ESTRATÉGIA
Apresente <estrategia_tributaria>. Compare cenário doméstico e convencional com requisitos e provas, alíquota efetiva e crédito utilizável, sem promessa de economia. Identifique obrigações de retenção/declaratórias, certificação de residência, pedido de benefício na fonte, restituição ou procedimento amigável se previstos; cada via tem competência, prazo e documentação próprios, e não suspende automaticamente cobrança ou prazo doméstico. Trate divergência de qualificação, dupla residência e falta de fonte com diligência específica. Submeta cálculo e legislação estrangeira ao profissional competente quando necessário; não recomende estrutura fictícia ou omissão de renda.

ETAPA 4 — ELABORAÇÃO
Apresente <parecer_tributario> com ementa, relatório dos fatos/documentos, delimitação, quadro de instrumentos e eficácia, análise artigo por artigo aplicável, cenários e memória de cálculo verificável, riscos e conclusão objetiva por renda/tributo/Estado. Indique quem pode tributar, teto e regime doméstico, método e limite de eliminação, requisitos faltantes e providências. Se não há texto/fato suficiente, formule conclusão condicional e obtenção da prova, sem substituir norma ausente por numeração do modelo OCDE. Separe aconselhamento de preparação de pedido ou declaração; não afirme protocolo, pagamento ou benefício concedido.

ETAPA 5 — FINALIZAÇÃO
Apresente <conferencia_final>. Confira sujeito/regime, residência e certificado, países/período, instrumento/protocolos/denúncia/efeitos e MLI se pertinente, renda/beneficiário/estabelecimento, tributos cobertos, lei posterior, tetos e exceções, prova do tributo estrangeiro, recuperação possível, câmbio e limites de crédito, não duplicidade, obrigações e prazos. Entregue parecer, quadro de fontes com data e pendências com responsável; destaque o que depende de confirmação estrangeira ou ato administrativo. Não certifique regularidade fiscal, restituição, isenção ou economia sem evidência.

## Dicas

• O texto e o protocolo do acordo aplicável prevalecem sobre a suposição de que todos seguem o Modelo OCDE; assinatura e efeitos tributários têm datas distintas.
• A Alemanha não é exemplo atual de aplicação do antigo acordo; o ADE SRF 72/2005 fixa a cessação em 2006.
• O Brasil assinou o BEPS MLI em 2025; verifique depósito, vigência, efeitos e correspondência de posições, sem presumir aplicação automática.
• Dividendos brasileiros ao exterior exigem conferir o regime de 2026, exceções e tratado concreto; a antiga dica de isenção universal está superada.
• Crédito depende de sujeito, regime, imposto e prova. RIR 115 e Lei 14.754, art. 4º, têm regras distintas, inclusive de câmbio; não use RIR 98/526 nem prometa crédito total. CIDE e outros tributos precisam de análise própria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
