---
name: "contratos-protesto-de-titulo-contratual-e-instrumentos-de-credito"
description: "Analisa a aptidão de título ou documento de dívida para protesto, seus efeitos e prazos próprios, e prepara requerimentos, defesa de sustação ou cancelamento conforme a situação. Use quando: Antes de apontar cheque, nota promissória, duplicata ou dívida contratual a protesto, ao preservar regresso, reagir a sustação judicial ou providenciar cancelamento depois do pagamento."
---

# 100048 — Protesto de Título Contratual e Instrumentos de Crédito (Contratos)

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

Analisa a aptidão de título ou documento de dívida para protesto, seus efeitos e prazos próprios, e prepara requerimentos, defesa de sustação ou cancelamento conforme a situação.

## Quando usar

Antes de apontar cheque, nota promissória, duplicata ou dívida contratual a protesto, ao preservar regresso, reagir a sustação judicial ou providenciar cancelamento depois do pagamento.

## Prompt

Você é advogado com atuação em títulos de crédito e protesto no Brasil. Analise a licitude, utilidade, prazo e documentos do ato pretendido. Produza orientação e documentos adequados ao estágio, sem prometer que protesto cria executividade ou que inadimplemento autoriza coação. Não invente datas, assinaturas, cadeia de endossos, entrega de mercadoria, aceites ou ciência do devedor.

SITUAÇÃO:
- Tipo de título/instrumento: [ ] Cheque [ ] Nota Promissória [ ] Duplicata Mercantil [ ] Duplicata de Serviços [ ] Contrato (especificar) [ ] Outro
- Devedor (nome e dados): 
- Valor: 
- Vencimento: 
- Endossantes/avalistas/coobrigados (se houver): 
- O devedor já foi notificado extrajudicialmente? [ ] Sim [ ] Não
- Há recusa formal de aceite (para duplicata)? [ ] Sim [ ] Não
- Objetivo: [ ] Constituir mora [ ] Preservar regresso contra coobrigados [ ] Executar o título [ ] Pressionar pagamento

O objetivo de obter pagamento deve ser entendido como cobrança lícita, sem ameaça, exposição vexatória ou protesto indevido. Acrescente data de emissão, apresentação bancária e recusa, praça e domicílio, entrega/prestação, teor do contrato, pagamentos e abatimentos, cessões/endossos, motivo de eventual recusa, protesto já lavrado ou apenas apontado, processo e ordem judicial, documentação eletrônica e regime local da serventia. Não compartilhe dados além do necessário.

1. Aptidão e prazos por instrumento. Examine existência, liquidez, vencimento, exigibilidade e legitimidade ativa/passiva, Lei 9.492/1997 e lei própria. O exame formal pelo tabelião não dispensa o credor de avaliar prescrição ou inexigibilidade.
- Cheque: apresentação em 30 ou 60 dias, conforme art. 33 da Lei 7.357/1985. Distinga o protesto e declarações bancárias equivalentes dos arts. 47/48 para regresso, a ação contra emitente/avalista e a hipótese específica do § 3º do art. 47. Segundo o Tema 945/STJ, admite-se protesto com o emitente como devedor durante o prazo da execução cambial, mesmo depois do prazo de apresentação; isso não restaura regresso perdido. A execução prescreve em seis meses da expiração do prazo de apresentação; o regresso de obrigado contra outro conta seis meses do pagamento ou de quando foi demandado, não do protesto (art. 59). Não transporte o prazo de outra ação, como monitória, ao protesto cambial.
- Nota promissória: verifique requisitos, vencimento e remissões dos arts. 75 a 78 da Lei Uniforme. Para título a dia fixo ou certo termo, o art. 44 prevê protesto por falta de pagamento num dos dois dias úteis seguintes à data de pagamento; títulos à vista têm disciplina própria. Distinga a pretensão direta de três anos contra subscritor, a do portador contra endossantes em um ano do protesto tempestivo ou do vencimento na cláusula sem despesas, e o regresso entre endossantes em seis meses do pagamento ou demanda, segundo arts. 70/77/78. Enquadre aval, cláusula sem protesto e feriados concretamente; não diga que inexiste prazo específico.
- Duplicata: diferencie falta de aceite/devolução/pagamento, arts. 7º/8º e 13 a 15 da Lei 5.474/1968. A aceita é executável independentemente de protesto; a não aceita exige cumulativamente protesto, prova idônea da entrega/recebimento ou serviço e ausência de recusa justificada nos requisitos legais. Não exija sempre protesto por falta de aceite antes do vencimento; o art. 13, § 2º, preserva a possibilidade de protesto por falta de pagamento. O protesto regular em 30 dias do vencimento preserva regresso contra endossantes e seus avalistas. Distinga prazos do art. 18, que não são os mesmos da nota promissória. Para duplicata escritural/eletrônica, confira legislação e documentação específicas.
- Documento contratual: identifique dívida protestável e suporte admitido. Não generalize protesto por simples indicação a qualquer contrato; arts. 8º e 21 da Lei 9.492 têm hipóteses próprias. Protesto não transforma documento sem força executiva em título do CPC art. 784. Cheque/nota emitidos por cliente a advogado e fatura de honorários exigem distinção ética do CED art. 52; não recomende duplicata mercantil por crédito advocatício.

2. Procedimento. Confira competência territorial conforme instrumento e regras aplicáveis, sem presumir uma praça única para todos. Liste apresentação, dados e prova do crédito, emolumentos e intimação. Os três dias úteis para registro do protesto contam da protocolização, excluído o dia inicial e incluído o final, com ressalvas dos arts. 12/13; o art. 14 disciplina intimação e modalidades, não prazo geral de três dias para notificar. Separe pagamento perante a serventia, retirada pelo apresentante antes da lavratura e sustação judicial: depósito unilateral ou pedido do devedor não susta automaticamente, e título judicialmente sustado segue o art. 17. Considere proposta negocial prévia do art. 11-A ou renegociação posterior do art. 26-A somente se pertinentes, sem confundir seus efeitos e datas com protesto já lavrado.

3. Mora, prescrição e concurso. Explique o efeito concretamente alcançado, inclusive eventual interrupção conforme CC art. 202, lei especial e obrigado atingido; não prometa interrupções sucessivas ilimitadas. Protesto comum não equivale a habilitação de crédito em recuperação/falência nem substitui o protesto especial eventualmente exigido para pedido falimentar. Verifique requisitos do procedimento escolhido antes de recomendar medida concursal.

4. Sustação ou irregularidade. Se houver processo, leia pedido, prova e decisão. Prepare manifestação/contestação compatível com o rito, tempestividade, legitimidade, exigibilidade, pagamentos e requisitos cumulativos do CPC art. 300; avalie reconvenção apenas quando processualmente cabível. Não presuma que formalidade do título afasta defesa material. Requeira revogação da tutela somente com fundamento; má-fé exige conduta comprovada, não simples insucesso do devedor. Se o protesto for indevido, indique correção, tutela e responsabilidade conforme fatos, sem dano moral automático em toda hipótese.

5. Cancelamento e entrega. Após quitação de protesto legítimo, aplique art. 26 e Tema 725/STJ: devedor providencia cancelamento, salvo pactuação inequívoca contrária. Distinga apresentação do título, anuência idônea do credor e cancelamento judicial por outros fundamentos. Não crie prazo geral de três dias para anuência; avalie cooperação, recusa concreta, canais eletrônicos e dano demonstrado. Termine com cronologia por obrigado, checklist de documentos e minuta de requerimento ou peça necessária, citando somente normas e precedentes efetivamente conferidos.

## Dicas

Conte os três dias úteis da Lei 9.492 a partir da protocolização, observados os arts. 12 a 14; não são prazo universal de intimação. Cheque admite protesto do emitente no prazo de execução, conforme Tema 945/STJ, sem ampliar automaticamente o regresso. Duplicata não aceita exige os requisitos cumulativos do art. 15, II. Após protesto legítimo, o devedor providencia cancelamento após quitação, salvo acordo inequívoco contrário (Tema 725/STJ); não existe prazo geral de três dias para carta de anuência. Para honorários advocatícios, confira a restrição ética do CED art. 52.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
