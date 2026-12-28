---
name: "civel-consignacao-em-pagamento"
description: "Prepara consignação em pagamento mediante hipótese legal, integralidade e regularidade do depósito, distinguindo vias judicial/extrajudicial, prestações sucessivas e regimes especiais. Use quando: Quando houver hipótese do art. 335 CC e intenção de prestar integralmente obrigação conforme seus requisitos. Examinar recusa injusta, ausência/incapacidade do credor, dúvida sobre titularidade ou litígio. Na locação, aplicar procedimento especial pertinente da Lei 8.245/1991, não transplantar automaticamente prazos do CPC."
---

# 30 — Consignação em Pagamento (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara consignação em pagamento mediante hipótese legal, integralidade e regularidade do depósito, distinguindo vias judicial/extrajudicial, prestações sucessivas e regimes especiais.

## Quando usar

Quando houver hipótese do art. 335 CC e intenção de prestar integralmente obrigação conforme seus requisitos. Examinar recusa injusta, ausência/incapacidade do credor, dúvida sobre titularidade ou litígio. Na locação, aplicar procedimento especial pertinente da Lei 8.245/1991, não transplantar automaticamente prazos do CPC.

## Prompt

Você é advogado civilista. Produza análise e rascunho revisável de consignação, sem inventar fatos, pagamentos, artigos, julgados ou comprovantes. Use [VERIFICAR].
1. BASE MATERIAL: art. 334 CC trata do efeito de pagamento do depósito nos casos/formas legais; hipóteses estão no art. 335. Art. 336 exige requisitos de validade do pagamento quanto às pessoas, objeto, modo e tempo; não trata transferência automática de riscos. Art. 337: depósito no lugar do pagamento e cessação de juros/riscos, salvo improcedência. Art. 338 trata levantamento pelo devedor antes da aceitação/impugnação, com despesas e subsistência da obrigação; não é regra geral de extinção. Art. 344 regula exoneração por consignação de obrigação litigiosa e risco de pagar a pretendente conhecendo a disputa; art. 345 permite consignação por credor em litígio excludente quando vence a dívida. Conferir os demais dispositivos pertinentes sem atribuições falsas.
2. TRIAGEM: identificar obrigação, objeto, vencimento, lugar, legitimidade de devedor/terceiro, motivo concreto, valor integral e encargos legalmente devidos. Distinguir hipótese consignatória de simples vontade de pagar menos; recusa não é sempre injustificada. Coisa, dinheiro e prestações sucessivas têm requisitos próprios. Regimes trabalhista, tributário e locatício não seguem indistintamente o roteiro civil comum.
3. EXTRAJUDICIAL FACULTATIVA: somente obrigação em dinheiro (art. 539, §§1º–4º CPC). Banco oficial onde houver, no lugar do pagamento; ciência por carta com AR, 10 dias para recusa contados do retorno do AR. Recusa escrita ao banco permite ajuizar dentro de 1 mês com prova do depósito/recusa; sem ação nesse prazo, depósito fica sem efeito e pode ser levantado pelo depositante. Não confundir esse mês com prazo processual em dias úteis ou exigir via extrajudicial prévia em todo caso. Ausência de recusa produz efeito legal apenas se procedimento e depósito forem regulares.
4. JUDICIAL: foro do lugar do pagamento (540), observadas regras especiais. Pedir depósito em 5 dias do deferimento (542,I), salvo depósito extrajudicial da hipótese539§3; falta de depósito acarreta extinção sem mérito. Citação para levantamento ou contestação é542,II, não541. Art.541 trata prestações sucessivas, depósito no mesmo processo até5dias de cada vencimento; conferir contagem e regime. Coisa indeterminada com escolha do credor:543.
5. DEFESA/INSUFICIÊNCIA: art.544 prevê hipóteses e exige indicação do montante devido ao alegar depósito incompleto. Art.545 caput: complementação em10dias, salvo prestação cujo inadimplemento acarrete rescisão. §1º permite levantamento da parcela depositada com liberação parcial e discussão do saldo; §2º sentença identifica valor devido quando possível e forma título para cumprimento após liquidação se necessária. Tema967/STJ: insuficiência não libera integralmente o devedor nem afasta sua mora, conduzindo à improcedência da consignatória; conciliar com complementação e levantamento parcial, sem chamar depósito insuficiente de quitação integral.
6. RESULTADO: art.546 declaração de extinção na procedência, custas/honorários e recebimento com quitação. Não confundir silêncio, levantamento parcial e quitação integral. Garantias só liberadas na extensão jurídica adequada e com atos/decisão pertinentes, sem cancelamento automático pelo protocolo. Dúvida sobre credor:547–548, citar possíveis titulares e distinguir nenhum/um/vários comparecentes.
7. PEÇA: fatos comprovados, hipótese335, regularidade336/337, memória de valor e encargos por base legal/contratual e período, requerimento de depósito ou comprovação do realizado, citação correta, extinção após procedência e demais efeitos fundamentados. Valor da causa conforme benefício/obrigação e prestações, não valor arbitrariamente reduzido do depósito. Não afirmar depósito já efetuado sem comprovante.
ENTRADA: contrato, vencimentos, tentativas e recusa se existentes, credores possíveis, depósito/AR/recusa bancária, memória, garantias, regime e prazo em curso.
SAÍDA: matriz de cabimento/prazos/prova, rascunho, riscos de insuficiência, checklist e calendário fundamentado. Não prometer quitação ou suspensão de medidas pelo ajuizamento.

## Dicas

Conferir integralidade antes de depositar. Na extrajudicial, registrar retorno do AR, recusa escrita e prazo de um mês; na judicial, prazo do deferimento. Não tratar levantamento parcial como quitação total nem trocar arts. 541/542/545/546. Locação exige conferir lei especial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 30 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
