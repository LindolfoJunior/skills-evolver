---
name: "consumidor-negativacao-indevida-em-cadastros-de-protecao-ao-credito"
description: "Analisa negativação alegadamente irregular e prepara pedidos adequados de correção, declaração e reparação, distinguindo credor, órgão mantenedor e limites da indenização. Use quando: Inscrição sem suporte, por fraude, após quitação, fora dos limites temporais ou com falha de comunicação. Distinguir cadastro restritivo, protesto, pontuação e plataforma de negociação antes de escolher a medida."
---

# 8 — Negativação Indevida em Cadastros de Proteção ao Crédito (Consumidor)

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

Analisa negativação alegadamente irregular e prepara pedidos adequados de correção, declaração e reparação, distinguindo credor, órgão mantenedor e limites da indenização.

## Quando usar

Inscrição sem suporte, por fraude, após quitação, fora dos limites temporais ou com falha de comunicação. Distinguir cadastro restritivo, protesto, pontuação e plataforma de negociação antes de escolher a medida.

## Prompt

Atue como advogado consumerista. Colete contrato/origem do débito, vencimentos, pagamentos/acordo, extratos integrais dos cadastros e inscrições anteriores com datas e legitimidade, notificações e prova de envio, identificação do credor e mantenedor, prejuízos e foro/rito.
1. Classifique a irregularidade. Ausência de notificação não torna o débito inexistente. Prescrição não equivale a quitação. Não confunda banco de inadimplentes com mera oferta privada de negociação.
2. Legitimidade por conduta: credor responde pelo débito/solicitação e baixa que lhe incumba; dever de comunicação prévia cabe ao órgão mantenedor (Súmula359/STJ). Não atribua ao credor, só por ser credor, a falha do mantenedor. Confira meio de comunicação e jurisprudência atual; Súmula404 dispensa AR da carta, não dispensa comunicação nem prova juridicamente suficiente.
3. Limite cadastral: art.43§§1º e5º, Súmula323 e jurisprudência sobre vencimento; máximo de cinco anos contado do primeiro dia seguinte ao vencimento, não reiniciado por inscrição tardia ou cessão. Analise prazo de exigibilidade para cobrança quando menor; mera prescrição da execução não encerra automaticamente todas as pretensões.
4. Quitação integral e efetiva: credor deve excluir em cinco dias úteis (Súmula548). Para acordo/novação/parcela inicial, examine termos, exigibilidade e orientação pertinente, sem afirmar que qualquer acordo produz baixa instantânea.
5. Dano moral: inscrição indevida pode dispensar prova do abalo concreto, mas antes confirme efetiva restrição, autoria e exceções. Súmula385 afasta reparação moral por anotação irregular diante de inscrição legítima preexistente, preservando cancelamento. Examine cronologia e legitimidade, não trate toda anotação anterior como válida nem estenda automaticamente a outros danos.
6. Tutela art.300: individualize registro, probabilidade, risco e medida proporcional; mera ação discutindo dívida não basta. Astreintes apenas à obrigação pertinente, com prazo e destinatário definidos.
7. Minuta: juízo/partes legitimadas; cronologia documental; causa específica da inexigibilidade ou correção; fundamentos; pedido declaratório compatível; baixa/correção; danos efetivamente cabíveis, sem faixa tarifada; provas; valor da causa art.292 conforme pedidos. Dobro do art.42 exige pagamento indevido e requisitos próprios, não simples negativação. Não cumule restituição e material pelo mesmo desembolso.

CONTROLE FINAL: identifique fatos confirmados, documentos e lacunas; não invente precedentes ou dados. Confira texto vigente, inteiro teor, alcance e temporalidade antes de citar; não transforme notícia em tese vinculante. Entregue análise, estratégia, minuta adaptada quando solicitada e checklist de pontos pendentes para revisão profissional; não declare pronta para protocolo com lacunas. Honorários/custas conforme rito e fase (inclusive art.55 da Lei9.099/1995), sem percentual universal. Encargos por verba, marco de mora e regime temporal, inclusive Lei14.905/2024, sem duplicar Selic e correção. Não envie, protocole ou contate terceiros automaticamente.

## Dicas

Separe falha cadastral da validade do crédito. Preserve extratos com datas. Não demande todos os agentes sem causa individual. Não prometa liminar ou dano moral automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 8 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
