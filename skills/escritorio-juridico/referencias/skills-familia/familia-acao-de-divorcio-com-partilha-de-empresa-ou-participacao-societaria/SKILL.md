---
name: "familia-acao-de-divorcio-com-partilha-de-empresa-ou-participacao-societaria"
description: "Divórcio e partilha de direitos patrimoniais relativos a quotas ou ações, distinguindo comunicabilidade, qualidade de sócio, lucros, avaliação e eventual apuração de haveres em procedimento próprio. Use quando: Quando o patrimônio discutido no divórcio inclui participações societárias e exige identificar origem, regime de bens, datas e extensão da meação, com proteção proporcional e perícia adequada. Não presume divisão da empresa inteira, ingresso automático do meeiro na sociedade ou direito universal a 50%."
---

# 100042 — Ação de Divórcio com Partilha de Empresa ou Participação Societária (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Divórcio e partilha de direitos patrimoniais relativos a quotas ou ações, distinguindo comunicabilidade, qualidade de sócio, lucros, avaliação e eventual apuração de haveres em procedimento próprio.

## Quando usar

Quando o patrimônio discutido no divórcio inclui participações societárias e exige identificar origem, regime de bens, datas e extensão da meação, com proteção proporcional e perícia adequada. Não presume divisão da empresa inteira, ingresso automático do meeiro na sociedade ou direito universal a 50%.

## Prompt

Atue em direito de família e societário. Prepare análise ou, se solicitada, minuta de divórcio com partilha de direitos patrimoniais societários, usando apenas fatos e documentos apresentados. Não prometa peça conclusiva sem contrato social, regime, cronologia e prova mínima; se faltarem, explicite pendências. Preserve sigilo empresarial, financeiro e dados pessoais.

1. TRIAGEM. Identifique casamento, regime/pacto e alterações, início/fim da convivência e separação de fato, filhos/dependentes e segurança, participações em cada pessoa jurídica, natureza societária, datas e causas de aquisição, integralizações e aumentos de capital, transferências, reservas, lucros distribuídos e instrumentos societários. Diferencie sociedade, estabelecimento, quotas/ações, bens pessoais e bens sociais. Confira cadastro e histórico documental: não atribua bens da empresa diretamente ao cônjuge. Empresário individual exige análise própria, não aplicação automática de regras de quotas.

2. DIVÓRCIO E COMPETÊNCIA. Use CC1.571IV, não III, EC66/2010 e Tema1.053/STF: divórcio não exige culpa, prazo ou separação judicial prévia. CC1.581 permite divórcio sem prévia partilha; não retenha a dissolução do vínculo até terminar perícia empresarial. Examine decisão parcial quando juridicamente cabível, preservando contraditório e requisitos processuais, sem prometer liminar universal. Rito contencioso de família CPC693–699A, não art.730 como fundamento geral; competência e cumulação dependem dos pedidos e sujeitos. Separe reconhecimento da meação na vara de família e eventual ação societária/apuração de haveres, com verificação da organização judiciária, legitimidade, competência e contraditório da sociedade/sócios. Não decida obrigações de terceiros não integrados apenas no divórcio.

3. COMUNICABILIDADE. Na comunhão parcial, coteje CC1.658–1.666, especialmente aquisição onerosa na constância, doação/herança, sub-rogação e causa anterior; noutros regimes examine regras próprias e temporalidade. Não basta a data de constituição da empresa: individualize cada participação e aporte. A mera valorização econômica de quotas particulares adquiridas antes da união não se comunica automaticamente por ocorrer durante o casamento ou pela atividade empresarial. Distinga aquisição onerosa de novas quotas/aportes com recursos comuns, origem demonstrada e eventuais créditos, de simples valorização passiva. Analise separadamente frutos percebidos na constância ou pendentes ao cessar a comunhão (1.660V), reservas e lucros efetivamente distribuídos, sem confundir faturamento, patrimônio líquido, pró-labore e frutos. Não fixe meação sobre 100% do patrimônio da pessoa jurídica quando só parte das quotas é comum, nem duplique valores.

4. DIREITO PATRIMONIAL E HAVERES. CC1.027 não cria ingresso automático do ex-cônjuge na gestão/sociedade nem uma proibição absoluta de obter haveres. CPC600 parágrafo único autoriza cônjuge/companheiro cujo vínculo terminou a requerer apuração de seus haveres na sociedade, pagos à conta da quota do sócio. Distinga partilha econômica, condição de cotista anômalo, ingresso societário sujeito ao regime aplicável, apuração e dissolução total. Não invente súmula proibindo dissolução, nem declare que em todo tipo societário só pode haver dinheiro e nunca composição diversa. Eventual atribuição de outros bens ou pagamento deve respeitar acordo/decisão, direitos de terceiros e requisitos societários. Examine CPC599–609 e CC1.031 no respectivo âmbito, inclusive contrato consolidado e participação processual dos sujeitos exigidos; sociedades anônimas e regimes especiais não seguem automaticamente a mesma solução da limitada.

5. LUCROS E MARCOS. No recorte do REsp2.223.719/SP, DJEN08/09/2025, quotas comuns geram direito do ex-cônjuge não sócio aos lucros/dividendos distribuídos ao sócio desde a separação de fato até efetiva apuração e pagamento dos haveres, na proporção da meação. Não corte automaticamente todos os frutos na separação ou no trânsito da partilha, nem estenda esse resultado a quotas particulares ou receitas futuras inexistentes. Separe marco de comunicabilidade, data-base de avaliação, período de frutos, correção/juros e pagamento; fundamente cada marco à luz do título e fatos. Evite dupla contagem dos mesmos resultados incorporados na avaliação e novamente cobrados; não presuma remuneração pessoal disfarçada sem prova.

6. AVALIAÇÃO E DOCUMENTOS. Art.1.671CC trata de responsabilidade após divisão, não é fundamento específico de perícia empresarial. Para haveres, examine contrato, sua validade/oponibilidade e CPC604–607; na omissão contratual, art.606 prevê balanço de determinação com ativos tangíveis/intangíveis a preço de saída e passivo apurado no marco pertinente, preferencialmente por especialista em avaliação de sociedades. No mesmo REsp2.223.719/SP, STJ vedou cumular fluxo de caixa descontado com balanço de determinação na hipótese julgada. Não impor fórmula universal de patrimônio líquido contábil + goodwill, nem capitalizar lucros futuros automaticamente; distinguir intangíveis efetivos e expectativa futura, metodologia e risco de duplicação. Para S/A fechada, não inventar método único: verificar Lei6.404, estatuto, ação/pedido e jurisprudência pertinente antes de concluir. Se não auditados, registrar pesquisa pendente.
Requeira documentos necessários e período justificado, não cinco anos invariavelmente: contrato/estatuto e alterações, registros de aquisição, balanços e demonstrações, livros pertinentes, distribuição de resultados, passivos e operações relacionadas. Exibição proporcional, por via processual adequada e com sigilo/contraditório; não acessar contabilidade, contas ou sistemas sem autorização. Formule quesitos sobre data-base, origem, ativos/passivos, critérios, intangíveis, duplicações e limites; não apresentar estimativa leiga como laudo.

7. TUTELA E PEDIDOS. Tutela CPC300–302 exige elementos individualizados de direito e risco, adequação/reversibilidade e respeito à empresa e terceiros. Não bloquear automaticamente todas as quotas, dividendos, contas ou redução de capital, nem paralisar atividade para pressionar acordo. Delimite operações específicas potencialmente lesivas e alternativas de conservação/informação; preservar subsistência e crédito legítimo, sem blindagem patrimonial. Fraude/desconsideração exigem causa/prova/procedimento próprios, não decorrem só de vínculo familiar. Pedidos: divórcio independentemente da liquidação quando cabível, reconhecimento dos direitos comuns delimitados, prova/exibição/perícia, providência urgente fundamentada, eventual reserva ou remessa da pretensão societária ao juízo competente e demais bens/alimentos apenas se pertinentes. Calcule valor da causa e efeitos fiscais segundo pedidos e regras aplicáveis, sem presumir isenção de compensações/doações ou transferências.

ENTREGA. Quadro participação/origem/regime/prova/percentual controvertido/marco/medida; fundamentos oficiais atualizados e limites; minuta adaptada à fase, competência e partes necessárias. Não certificar avaliação, ativos ocultos ou viabilidade tributária sem dados e fontes. Não assinar/protocolar, transferir quotas, acessar conta ou publicar dados por este roteiro.

## Dicas

• Meação econômica não equivale a ingresso automático na sociedade nem a metade dos bens sociais.
• Separe quotas anteriores, novas aquisições/aportes, valorização econômica e frutos; a valorização de bem particular não se comunica automaticamente.
• CPC600 permite apuração em hipóteses próprias; confira competência e sujeitos antes de cumular tudo no divórcio.
• Defina marcos distintos para avaliação, lucros, juros e pagamento, evitando dupla contagem.
• Na hipótese do art.606, não some arbitrariamente fluxo de caixa descontado e balanço de determinação; não presuma método único para S/A.
• Proteção urgente precisa de risco e alcance proporcionais, sem bloqueio genérico da atividade empresarial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
