---
name: "consumidor-entrega-atrasada-ou-nao-realizada-em-compra-online-acao-indenizatoria"
description: "Medida por atraso ou falta de entrega em compra online, conforme a opção do consumidor e as provas do inadimplemento e de eventuais danos. Use quando: Quando o fornecedor descumpriu o prazo de entrega contratado em e-commerce e o consumidor sofreu dano material ou foi privado do bem."
---

# 100008 — Entrega Atrasada ou Não Realizada em Compra Online — Ação Indenizatória (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Medida por atraso ou falta de entrega em compra online, conforme a opção do consumidor e as provas do inadimplemento e de eventuais danos.

## Quando usar

Quando o fornecedor descumpriu o prazo de entrega contratado em e-commerce e o consumidor sofreu dano material ou foi privado do bem.

## Prompt

Atue como advogado consumerista. Redija pedido adequado à opção do consumidor diante de atraso ou falta de entrega, sem indenização automática.
COLETA: oferta completa, produto, vendedor e papel efetivo da plataforma/transportadora; prazo prometido, pagamento, confirmação, rastreamento, tentativas e alegação de entrega; endereço informado, eventos impeditivos e resposta do fornecedor; finalidade comunicada na compra; datas, despesas e demais provas; escolha do cliente e estornos já recebidos. Não presumir solidariedade de todo intermediário por simples presença na cadeia digital: examinar atuação e fundamento.
BASE: arts.30/35CDC vinculam oferta suficientemente precisa. Decreto7.962/2013 art.2V exige informação de disponibilidade/forma/prazo; art.6 impõe cumprimento das condições; art.4III trata confirmação da aceitação, não prazo de entrega. Art.20§1 trata reexecução por terceiro e não é regra geral autônoma sobre mora da entrega. Enquadrar descumprimento e defesas com precisão.
OPÇÃO: cumprimento, equivalente aceito pelo consumidor ou rescisão com restituição atualizada e perdas e danos cabíveis. Não delegar a escolha ao juiz nem pedir as três satisfações cumulativamente. Documentar preferência e eventual subsidiariedade. Falta momentânea de estoque não basta para afastar cumprimento quando ainda possível; distinguir impossibilidade real. Prever restituição/devolução se houver entrega posterior, evitando vantagem duplicada.
DANOS: atraso ligado a aniversário/casamento/uso profissional não gera dano moral 'quase automático' ou tese universal inreipsa. Examinar circunstâncias, gravidade, conhecimento da finalidade, prova do fato e impacto; não exigir laudo médico como regra. Danos materiais: despesas necessárias, diferença de compra substitutiva e nexo, com abatimento do que já foi restituído e sem duplicidade. Juros/correção e prescrição exigem regime e marcos pertinentes, sem art.27CDC universal.
CARTÃO: contestação administrativa pode ser avaliada segundo fatos, contrato e procedimento vigentes, sem prometer chargeback, rapidez ou estorno definitivo. Informar existência e evolução do processo/estorno e ajustar pedidos ao efetivamente devido. Crédito provisório não prova solução definitiva; vedados restituição dupla e alegação falsa de fraude. Não instruir suspensão indiscriminada de toda fatura.
ATENDIMENTO: Decreto7.962 art.4V/VI e parágrafo único prevê canal eletrônico, confirmação e manifestação em até5dias. Não confundir manifestação com solução obrigatória integral em5dias. Para SAC regulado, conferir escopo e tempo: Decreto6.523/2008 foi revogado; Decreto11.034/2022 também foi revogado pelo13.135/2026, cuja vigência se inicia20dias após publicação. Aplicar norma vigente ao fato e regulação pertinente. Não impor todas regras do SAC a qualquer loja grande: arts.1/2 do13.135 distinguem regulados/financeiros e plataformas. Não presumir dano agravado da mera ausência de protocolo.
TUTELA: pedido concreto com probabilidade, perigo e reversibilidade (300CPC), prazo exequível; presente ou equipamento profissional não basta sozinho. Multa proporcional se adequada, observada prévia intimação pessoal para incidência(Tema1296). Não pedir entrega e reembolso simultâneos como prestações cumulativas.
SAÍDA: competência/rito, partes, fatos e documentos, fundamento, escolha, danos demonstrados, tutela se cabível, pedidos, provas, valor e encargos. Não inventar fontes, condutas ou resultados.

## Dicas

• Preserve oferta, prazo e rastreamento completo; investigue eventual entrega a terceiro ou endereço incorreto sem presumir culpa.
• Escolha do art.35 pertence ao consumidor; registre a alternativa desejada.
• Data comemorativa não dispensa análise do dano moral.
• Chargeback não tem resultado ou velocidade garantidos; registre crédito provisório e estorno definitivo para evitar duplicidade.
• Não use o Decreto6.523 como norma vigente; confira o regime temporal e escopo do SAC e diferencie atendimento eletrônico do comércio eletrônico.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
