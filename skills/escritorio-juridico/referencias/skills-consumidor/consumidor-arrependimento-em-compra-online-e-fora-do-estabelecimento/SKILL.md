---
name: "consumidor-arrependimento-em-compra-online-e-fora-do-estabelecimento"
description: "Gera notificação extrajudicial de arrependimento e/ou petição inicial para ação de obrigação de fazer c/c restituição e danos, com base no art. 49 do CDC (direito de arrependimento em 7 dias nas compras realizadas fora do estabelecimento comercial — internet, telefone, catálogo, domicílio). Abrange recusa do fornecedor, cobrança indevida de frete no retorno e dificuldades no exercício do direito. Use quando: Contratação de consumo fora do estabelecimento com exercício tempestivo do arrependimento49, recusa ou obstáculos ao direito. Identificar natureza/forma da contratação, marco legal de assinatura/recebimento e eventual regime especial; não confundir arrependimento com vício ou troca de compra presencial."
---

# 13 — Arrependimento em Compra Online e Fora do Estabelecimento (Consumidor)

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

Gera notificação extrajudicial de arrependimento e/ou petição inicial para ação de obrigação de fazer c/c restituição e danos, com base no art. 49 do CDC (direito de arrependimento em 7 dias nas compras realizadas fora do estabelecimento comercial — internet, telefone, catálogo, domicílio). Abrange recusa do fornecedor, cobrança indevida de frete no retorno e dificuldades no exercício do direito.

## Quando usar

Contratação de consumo fora do estabelecimento com exercício tempestivo do arrependimento49, recusa ou obstáculos ao direito. Identificar natureza/forma da contratação, marco legal de assinatura/recebimento e eventual regime especial; não confundir arrependimento com vício ou troca de compra presencial.

## Prompt

Atue como advogado consumerista. Produza apenas a notificação/minuta judicial solicitada, com análise, documentos e checklist; revisão profissional obrigatória. Não enviar a terceiros nem inventar fato, jurisprudência ou dado bancário. [VERIFICAR] para lacunas.
CABIMENTO: confirmar relação de consumo, contratação efetivamente fora do estabelecimento e objeto. Art49não exige vício ou motivação no exercício regular. Identificar assinatura/recebimento do produto ou serviço e marco pertinente à natureza do negócio; não dizer que toda contratação conta exclusivamente da entrega nem que assinatura nunca coincide com compra. Prazo legal7dias, não sete dias úteis processuais; calcular datas/manifestação comprovada, preservando regras materiais aplicáveis e eventual regime especial. Examiná-lo antes de transpor49automaticamente a passagem aérea, conteúdo digital ou serviço já integralmente executado, sem inventar exceção universal nem afastar direito apenas por cláusula.
EXERCÍCIO: comprovar mensagem/protocolo no prazo, sem exigir que toda logística de retorno termine nesses7dias. Decreto7962art5 prevê meio eficaz, inclusive mesma ferramenta da contratação, confirmação imediata e desfazimento de acessórios sem ônus. Informação/atendimento nos arts2/4; art6trata cumprimento da oferta, não atribuir-lhe regra inexistente.
RESTITUIÇÃO:49parágrafo único determina devolução imediata e monetariamente atualizada dos valores pagos a qualquer título; não criar carência legal30dias. Inclui frete pertinente e despesas de retorno não transferíveis ao consumidor (REsp1340604/RJ). Distinguir obrigação de comunicar imediatamente instituição financeira/cartão para impedir lançamento/estornar do tempo operacional demonstrado; não prometer data bancária fictícia nem permitir retenção arbitrária.
DEVOLUÇÃO E BOA-FÉ: solicitar coleta/código/logística às expensas do fornecedor e documentar conservação/entrega. Abertura de embalagem para avaliação não elimina automaticamente arrependimento; não declarar legítimo qualquer uso, consumo, dano ou retenção do bem. Analisar estado e boa-fé, sem condição abusiva universal de embalagem lacrada nem direito a ficar com produto e preço.
PEDIDOS: notificação identifica compra, datas, manifestação inequívoca, retorno e restituição imediata, sem30dias inventados ou ameaça criminal. Preferir estorno/meio original, dados financeiros somente necessários e por canal autorizado. Judicial: competência/rito, fatos,49/Decreto, obrigações específicas e devolução compatível; restituição simples do preço não se converte automaticamente em dobro42por demora ou recusa. Dobro exige pagamento indevido e requisitos próprios, boa-fé objetiva/engano justificável/temporalidadeTema929; evitar duplicação de preço simples+dobro. Dano moral depende fatos, não mero arrependimento frustrado. Material exige prova/nexo.
Tutela300somente risco/probabilidade/reversibilidade; perecibilidade por si não basta. Multa conforme obrigação adequada, não coerção pecuniária genérica. Honorários/custas conforme rito, inclusive55Lei9099. Valor pelos pedidos sem duplicidade. Encargos conforme norma/material/temporalidade, não Selic integral+correção.
SAÍDA: análise de cabimento/prazo, notificação ou petição adequada e checklist. Dados: consumidor/fornecedor, canal, contrato/pedido, objeto, assinatura/recebimento, pagamento/frete, comunicação e prova, resposta, estado/retorno, prejuízos e foro. Lacunas impeditivas explicitadas; nenhuma alegação de peça pronta sem conferência.

## Dicas

Art49prevê restituição imediata, não30dias. Provar comunicação dentro do prazo e organizar devolução sem ônus. Não confundir estorno com repetição em dobro nem exigir justificativa para arrependimento regular. Estado do bem e boa-fé precisam ser examinados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
