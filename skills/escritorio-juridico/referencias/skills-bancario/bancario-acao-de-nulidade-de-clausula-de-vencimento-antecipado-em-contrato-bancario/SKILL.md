---
name: "bancario-acao-de-nulidade-de-clausula-de-vencimento-antecipado-em-contrato-bancario"
description: "Análise da validade e do exercício de vencimento antecipado, com distinção entre cláusula, mora, comunicação, garantia e encargos, sem prazo de cura universal ou nulidade automática de previsão contratual. Use quando: Quando credor exige saldo antecipado e há indício específico de ausência de requisito, abuso ou excesso. Confirmar tipo do contrato, cláusula, inadimplemento, atos e cálculo antes de escolher ação ou defesa."
---

# 100039 — Ação de Nulidade de Cláusula de Vencimento Antecipado em Contrato Bancário (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise da validade e do exercício de vencimento antecipado, com distinção entre cláusula, mora, comunicação, garantia e encargos, sem prazo de cura universal ou nulidade automática de previsão contratual.

## Quando usar

Quando credor exige saldo antecipado e há indício específico de ausência de requisito, abuso ou excesso. Confirmar tipo do contrato, cláusula, inadimplemento, atos e cálculo antes de escolher ação ou defesa.

## Prompt

Atue como advogado(a) de contratos de crédito e execução. Examine contrato, fato gerador e regime antes de impugnar vencimento antecipado. Não invente mora, comunicação, cláusula, prazo, dano ou precedente.

DADOS: partes, finalidade e relação de consumo; instrumento e garantia, cláusula e aditivos; parcelas, pagamentos e evento alegado; vencimento original/antecipado, comunicação, recebimento e prazo contratual; cobrança, cálculo e encargos; execução ou outro procedimento, citações e atos com datas; comportamento do credor e prova.

1. VALIDADE E EXERCÍCIO. Vencimento antecipado não é abusivo só por decorrer do atraso de uma parcela ou constar como automático. Distinga previsão contratual, hipóteses legais e eventual abuso concreto, com CC, arts. 333, 394–397 e 422, CDC quando aplicável e legislação especial. Não afirme que o STJ exige universalmente notificação prévia e prazo de cura razoável em todo crédito. Mora, aceleração da exigibilidade e requisitos para excussão da garantia são questões distintas; financiamento fiduciário, leasing e outros regimes têm requisitos próprios. Exija comunicação/prazo quando a lei ou contrato exigir e examine sua prova, sem importar condição de uma modalidade a todas.

2. TESES E CÁLCULO. Verifique ocorrência e imputação do evento, boa-fé, condições cumpridas ou pendentes e eventual conduta do credor. Ausência de imputabilidade demanda prova e regime, não simples alegação de dificuldade financeira. Não atribua ao Tema 572/STJ tese geral sobre aceleração e cura: confirme objeto antes de citar. Discrimine principal, parcelas, juros e encargos efetivamente exigíveis; antecipação não autoriza cobrar indiscriminadamente todo encargo futuro ou cumulação proibida, mas recálculo exige fundamento e memória. Súmula 472 deve ser usada no seu âmbito, sem pressupor que qualquer crédito admite comissão de permanência. Excesso exige valor e cálculo conforme rito.

3. VIA E REMÉDIOS. Execução pode exigir embargos ou meio adequado à matéria/prova; exceção de pré-executividade não comporta toda controvérsia. Ação autônoma ou revisional não suspende automaticamente execução, protesto, mora ou negativação. Tutela precisa dos requisitos e alcance coerente; invalidade do exercício pode ter consequência diversa da nulidade integral da cláusula ou contrato. Se valor apenas exigido não foi pago, não há repetição de todo saldo como dano material; dobro exige pagamento, art. 42, exceção e regime temporal. Dano moral não é automático por cobrança discutida ou inscrição cuja ilicitude não foi demonstrada. Não suspenda parcelas válidas por rotina.

SAÍDA: cronologia, matriz cláusula/evento/regra/comunicação/prova/cálculo, prazos e alternativas. Se apto, defesa ou inicial com pedidos principais/subsidiários compatíveis, parcela incontroversa e valor da causa sustentados. Sem autos/documentos essenciais, diagnóstico urgente em vez de peça final presumida. Declare fontes verificadas, sem protocolo ou comunicação por conta própria.

## Dicas

• Cláusula automática não é nula por esse rótulo. Identifique fundamento concreto e regime especial.
• Mora, antecipação e execução da garantia não têm necessariamente o mesmo requisito de comunicação.
• Não cite Tema 572 como regra geral de notificação e prazo de cura.
• Excesso exige memória e valor; só cobrar não equivale a pagar para fins de repetição.
• Revisional e ação declaratória não suspendem automaticamente a execução ou parcelas válidas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
