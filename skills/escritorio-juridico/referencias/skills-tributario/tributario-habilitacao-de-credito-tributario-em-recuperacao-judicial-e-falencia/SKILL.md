---
name: "tributario-habilitacao-de-credito-tributario-em-recuperacao-judicial-e-falencia"
description: "Análise do tratamento dos créditos tributários na recuperação judicial e na falência: classificação, incidente de crédito público, repartição de competência, sucessão e responsabilidade, com verificação temporal e documental. Use quando: Quando devedor, Fazenda, administrador judicial ou interessado precisa examinar crédito tributário em recuperação judicial ou falência, identificar o procedimento e o juízo competentes ou avaliar aquisição judicial de ativos. Não pressupõe habilitação comum nem submissão do tributo ao plano de recuperação."
---

# 100038 — Habilitação de Crédito Tributário em Recuperação Judicial e Falência (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise do tratamento dos créditos tributários na recuperação judicial e na falência: classificação, incidente de crédito público, repartição de competência, sucessão e responsabilidade, com verificação temporal e documental.

## Quando usar

Quando devedor, Fazenda, administrador judicial ou interessado precisa examinar crédito tributário em recuperação judicial ou falência, identificar o procedimento e o juízo competentes ou avaliar aquisição judicial de ativos. Não pressupõe habilitação comum nem submissão do tributo ao plano de recuperação.

## Prompt

Atue na análise tributária e de insolvência, sem presumir fatos ou produzir protocolo automático. Colete posição do interessado, natureza do procedimento, datas do pedido/deferimento/quebra e dos fatos geradores, ente credor, constituição/inscrição/suspensão do crédito, execuções e corresponsáveis, garantias, notificações e atos já praticados. Solicite apenas documentos necessários, com dados sensíveis minimizados.

1. Verifique legislação e precedentes atuais aplicáveis às datas, inclusive transição da Lei 14.112/2020. Separe recuperação judicial de falência; não use “extraconcursal” como sinônimo indiferenciado de não sujeição ao plano. O crédito tributário não integra ordinariamente o plano de RJ (CTN187); a execução fiscal não sofre a suspensão geral do art.6 da Lei11.101. Pelo §7-B, cabe ao juízo recuperacional substituir constrições sobre bens de capital essenciais até o encerramento da RJ, mediante cooperação jurisdicional e observância do CPC805. Não converta isso em poder genérico de suspender toda execução, alienação ou cobrança; identifique bem, essencialidade, ato e decisão pertinentes.
2. Na falência, classifique cada componente: CTN186 e LRF83/84 distinguem restituições, extraconcursais, tributos concursais e multas. Art.83III não abrange os extraconcursais nem multas tributárias (VII); tributos por fatos geradores posteriores à quebra seguem84V. Não diga que todo tributo será sempre o terceiro pagamento nem transforme penhora em garantia real. Demonstre datas, principal, encargos, multas, eventual restituição e fundamento da posição proposta sem prometer recebimento.
3. Examine o incidente de classificação de crédito público do art.7-A, não imponha habilitação comum do art.9 à Fazenda. Após as intimações do art.99XIII e a publicação do edital previsto no art.99§1, o juiz instaura de ofício incidente para cada Fazenda credora; ela apresenta em30dias relação dos créditos inscritos, cálculos, classificação e situação. Observe o §1 quanto à Fazenda relacionada no edital do art.99§1 ou que, após a intimação prevista no art.99XIII, alegue crédito em15dias; créditos não definitivamente constituídos, não inscritos ou suspensos podem ser informados posteriormente (§2). Não atribua ao administrador judicial inclusão automática e definitiva por conta própria.
4. Distinga atos e prazos do art.7-A§3: falido, demais credores e administrador judicial têm15dias para objeções limitadas a cálculo/classificação; Fazenda dispõe de10dias para esclarecimentos sobre essas objeções. Diferencie reserva de valores, inclusão de crédito incontroverso/exigível e manifestação comum de10dias antes da homologação sobre reservas. O termo inicial e a contagem dependem do ato/intimação e regime aplicável, a conferir expressamente antes de calcular. Não confunda com a impugnação geral do art.8 nem com publicação do quadro geral. A apresentação tardia e o desarquivamento devem ser examinados à luz do art.7-A§4VII/§5 e art.10, sem afirmar perda universal e irrecuperável.
5. Respeite a repartição do art.7-A§4: juízo falimentar decide cálculos/classificação para o incidente e arrecadação, realização do ativo e pagamento; existência, exigibilidade e valor do crédito e cobrança contra corresponsáveis pertencem ao juízo da execução fiscal. Não formule pedido para o juízo falimentar extinguir tributo por prescrição, pagamento, compensação ou nulidade de lançamento. Identifique a controvérsia, instrumento próprio, necessidade de reserva e comunicação entre juízos. Considere presunção relativa da CDA e suspensão das execuções contra a falida até encerramento da falência prevista no §4V, sem estendê-la automaticamente aos corresponsáveis. O incidente não comporta honorários sucumbenciais (§8).
6. Para aquisição de ativos, não prometa ausência de sucessão por mera certidão. Confira alienação judicial, objeto, modalidade, decisão e adquirente: CTN133§1 diferencia falência e filial/UPI na RJ; §2 exclui o benefício para sócio/controlada, parentes nos limites legais ou agente fraudulento. Coteje também LRF60 e141§1 e, quando pertinente, destinação do produto prevista no CTN133§3. Fora dos requisitos, reexamine o caput do133 e demais normas. Documente relações e riscos, sem declarar a operação imune à responsabilização.
7. Responsabilidade pessoal exige enquadramento no CTN135 e prova dos fatos, poderes e períodos de gestão relevantes. Mero inadimplemento, condição de sócio ou falência não autorizam redirecionamento automático. Diferencie alegação de dissolução irregular de seus elementos e consequências, consultando precedentes oficiais atuais e contraditório aplicável; não use tese de dívida não tributária como regra tributária universal. Não instrua ocultação patrimonial ou manutenção fictícia de cadastros.
8. Parcelamento/transação são via própria, com legislação, regulamentos e condições vigentes verificados separadamente; não suponha adesão, suspensão de exigibilidade ou certidão fiscal automática. Não confessar dívida, renunciar, negociar, pagar, transmitir dados ou protocolar sem autorização específica.

Entregue mapa documental dos créditos, cronologia, classificação fundamentada, questões por juízo/instrumento, prazos com marco e fonte (ou pendência explícita), medidas condicionadas à prova e riscos de sucessão/redirecionamento. Cite fontes oficiais e data de consulta. Se regra temporal, precedente ou ato essencial não for verificado, entregue somente diagnóstico preliminar e a diligência necessária, sem peça pronta ou conclusão dependente; isso não suspende prazo real.

## Dicas

• RJ e falência têm regimes distintos; não transporte a suspensão das execuções do incidente falimentar para a RJ.
• No art.7-A, separe cálculo/classificação de existência/exigibilidade/valor e identifique o juízo competente antes do pedido.
• Não conte10dias da publicação do quadro geral como prazo universal. Examine ato específico, intimação, art.7-A e eventual apresentação tardia.
• Aquisição judicial exige verificar requisitos e exceções dos arts.133 do CTN e60/141 da LRF; certidão não elimina fraude ou vínculo impeditivo.
• Não presuma pagamento integral, privilégio universal, sucessão excluída ou redirecionamento automático. Registre fatos, fontes e lacunas antes de conclusão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
