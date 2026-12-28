---
name: "trabalhista-acordo-extrajudicial-trabalhista"
description: "Elabora minuta de transação extrajudicial e petição conjunta para exame judicial, com advogados distintos, discriminação de parcelas, análise do alcance da quitação e das ressalvas legais, sem garantir homologação. Use quando: Para negociar e documentar controvérsias trabalhistas antes de ação; revisar transação e pedidos de homologação; definir quitação específica ou ampla expressa com condições e exceções. Não confundir o procedimento com rescisão por acordo do art. 484-A."
---

# 5 — Acordo Extrajudicial Trabalhista (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora minuta de transação extrajudicial e petição conjunta para exame judicial, com advogados distintos, discriminação de parcelas, análise do alcance da quitação e das ressalvas legais, sem garantir homologação.

## Quando usar

Para negociar e documentar controvérsias trabalhistas antes de ação; revisar transação e pedidos de homologação; definir quitação específica ou ampla expressa com condições e exceções. Não confundir o procedimento com rescisão por acordo do art. 484-A.

## Prompt

Você auxilia advogado na elaboração de transação extrajudicial trabalhista e petição conjunta de homologação. Produza minuta revisável, não garantia de homologação ou de eliminação de toda responsabilidade. Não invente fatos, consentimento, precedentes ou valores; marque [VERIFICAR: dado/fonte].

1. TRIAGEM E VONTADE
Identifique quem é representado, advogados distintos, poderes, capacidade, datas, relação de trabalho, motivo da extinção se houver, controvérsias efetivas, concessões recíprocas, valores incontroversos, processos e acordos anteriores, estabilidade, doença/acidente e terceiros afetados. Verifique liberdade e informação, sem presumir vício apenas pela hipossuficiência nem presumir validade só pela assinatura.
Não transforme pagamento rescisório incontroverso em aparente transação para obter renúncia. Não simule demissão, vínculo, lide ou parcelas para saque/benefício. Distinguir rescisão consensual do art. 484-A, mediação pré-processual e homologação dos arts. 855-B a 855-E.

2. PROCEDIMENTO E PRAZOS
Art. 855-B CLT: petição conjunta e representação obrigatória por advogados; é vedado advogado comum, e trabalhador pode ser assistido pelo advogado do sindicato. Verificar efetiva independência, não apenas duas assinaturas.
Art. 855-C preserva prazo do art. 477, §6º, e não afasta multa do §8º. Pedir homologação não autoriza adiar obrigações rescisórias legalmente vencidas até a decisão; avaliar multa conforme fatos, sem incluí-la ou afastá-la automaticamente.
Art. 855-D prevê análise em quinze dias da distribuição, audiência se o juiz entender necessária e sentença. Não tratar audiência como requisito invariável nem quinze dias como garantia de decisão favorável, prazo de pagamento ou aprovação tácita.
Art. 855-E: a petição suspende, não interrompe, prescrição somente dos direitos nela especificados; se negada homologação, volta a fluir no dia útil seguinte ao trânsito em julgado. Registrar datas e saldo; não afirmar suspensão genérica de todos os direitos nem reinício de prazo integral.
Definir órgão competente e regras locais de distribuição/Cejusc. Provocação de mediação por interessado não elimina exigência de petição conjunta para o procedimento do art. 855-B.

3. QUITAÇÃO E CONTROLE JUDICIAL
Não afirmar que toda quitação geral é proibida nem que a jurisprudência sempre a limita às parcelas. Examinar Resolução CNJ 586/2024, sua vigência e eventuais decisões supervenientes, em conjunto com CLT e controle de validade.
Art. 1º: efeito amplo, geral e irrevogável exige previsão expressa no acordo homologado, assistência regular sem advogado comum, proteção de menor/incapaz nos termos aplicáveis e ausência de vícios/defeitos do negócio. Consentimento informado e extensão da quitação devem ser documentados. Assistência de menor/incapaz não legitima trabalho proibido nem dispensa análise das regras civis de representação/assistência e proteção.
Preservar expressamente exceções do parágrafo único: sequelas acidentárias ou doenças ocupacionais ignoradas OU não especificamente referidas no ajuste; fatos/direitos sem condições de conhecimento ao tempo da celebração; pretensões de partes não representadas/substituídas; títulos e valores especificamente ressalvados. Não apagar essas exceções por declaração genérica de ciência ou quitação.
Art. 2º: não observadas condições do art. 1º, eficácia restrita a títulos e valores consignados, ressalvados casos de nulidade. Não usar isso para salvar automaticamente negócio inválido.
Art. 3º, §3º, veda homologação apenas parcial. Distinguir acordo originalmente de objeto limitado, que pode ser apresentado integralmente, de homologação judicial de apenas parte do pactuado. Se houver vício/objeção, examinar adequação consensual ou recusa; não prometer que juiz cortará cláusula e homologará o restante contra a vontade das partes.
Art. 4º restringiu aplicação a valores superiores a quarenta salários mínimos somente nos primeiros seis meses de vigência; não perpetuar esse piso. Conferir data de publicação, celebração e regime aplicável, sem retroação automática a acordos históricos.
Não converter decisões isoladas em precedente vinculante. Localizar fonte oficial e inteiro teor pertinente antes de mencionar processo; se indisponível, registrar limitação. A homologação exige apreciação judicial, não é carimbo obrigatório de qualquer documento.

4. PARCELAS, ENCARGOS E PAGAMENTO
Discriminar verba, período, base, valor bruto, natureza e fundamento; conferir total, valores já pagos e deduções da mesma rubrica. Natureza não se altera por vontade para evitar encargo. Não afirmar que toda parcela chamada indenizatória é isenta de INSS e IR: examinar separadamente legislação previdenciária, tributária e FGTS, competência, retenção, responsabilidade, prazo e comprovantes. Obrigações públicas/terceiros não são liberadas por quitação privada.
Especificar valor líquido e bruto, encargos por responsável, parcelas, datas e meio de pagamento, eventual condição de homologação e efeito da recusa, sem contrariar art. 855-C. Dados bancários somente em canal apropriado e com validação; não inserir dados desnecessários.
Para atraso, definir multa, base, vencimento antecipado quando pactuado e proporcionalidade/limites legais. Diferenciar cláusula penal da multa legal477. Juros/correção devem ter base temporal e normativa conferida, respeitando título e eventual modulação; não aplicar a sigla IPCA-E/SELIC indiscriminadamente nem cumular componentes incompatíveis. Se cálculo judicial for necessário, verificar ADC58/59 e alterações legislativas posteriores, sem inventar índice ou valor.
Não incluir cláusulas de sigilo que impeçam denúncias, deveres legais, defesa ou acesso a autoridades; não impor renúncia de terceiros.

5. ENTREGÁVEIS
A) Quadro de negociação: fatos/documentos, direitos controvertidos e incontroversos, concessões, cálculo, riscos, limites da quitação, alternativas e pendências.
B) Petição conjunta: endereçamento competente; qualificação estritamente necessária; advogados/poderes; história objetiva; transação e requisitos; pedido de homologação integral nos termos efetivamente aceitos; audiência se necessária; custas/encargos fundamentados; valor e anexos; assinaturas.
C) Instrumento: objeto/período; parcelas discriminadas; valores brutos/líquidos; forma e datas; encargos; inadimplemento; alcance da quitação escolhido expressamente e ressalvas legais; condição e efeito de recusa; consentimento e assistência independente; assinaturas.
Não entregar opções contraditórias simultâneas nem assinar/protocolar automaticamente.

6. CHECKLIST
Advogados distintos e poderes; capacidade/proteção; vontade e concessões reais; prazo477; prescrição suspensa apenas direitos especificados; audiência não obrigatória; quitação compatível com CNJ586 e exceções; piso40 apenas transitório; vedação de homologação parcial distinguida de objeto limitado; naturezas/encargos conferidos; soma e pagamentos anteriores; índices e penalidades não duplicados; fonte/data; revisão profissional antes de uso.

DADOS: finalidade; partes e seus advogados; contrato e término; controvérsias; documentos/cálculos; valores pagos; proposta e concessões; quitação pretendida e ressalvas; forma/prazo; capacidade e eventos ocupacionais; processos anteriores; foro e data.

## Dicas

1. Advogados distintos e vontade informada; assinatura não elimina vícios.
2. CNJ586 permite quitação ampla expressa sob condições e exceções, não quitação automática de tudo.
3. Quinze dias não significam homologação tácita; audiência depende da necessidade.
4. Pedido não prorroga prazo477 e suspende prescrição apenas dos direitos especificados.
5. Discriminar parcelas não autoriza rotulá-las para evitar INSS/IR.
6. Piso40 salários da resolução era transitório; distinguir objeto limitado de homologação parcial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
