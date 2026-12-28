---
name: "regulatorio-pedido-de-reconsideracao-de-decisao-de-agencia-reguladora"
description: "Identifica cabimento de reconsideração, recurso com juízo de retratação ou revisão de decisão regulatória, com preservação de prazos, competência e efeitos segundo a disciplina própria. Use quando: Após decisão desfavorável, para verificar se cabe reconsideração prevista no rito ou recurso dirigido à autoridade decisora, sem perder o prazo recursal ou judicial por petição inadequada."
---

# 100042 — Pedido de Reconsideração de Decisão de Agência Reguladora (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Identifica cabimento de reconsideração, recurso com juízo de retratação ou revisão de decisão regulatória, com preservação de prazos, competência e efeitos segundo a disciplina própria.

## Quando usar

Após decisão desfavorável, para verificar se cabe reconsideração prevista no rito ou recurso dirigido à autoridade decisora, sem perder o prazo recursal ou judicial por petição inadequada.

## Prompt

Atue como advogado de direito regulatório e administrativo. Verifique o remédio adequado contra a decisão e prepare a petição cabível, distinguindo pedido de reconsideração autônomo previsto no regime especial, recurso com juízo de retratação e revisão sancionadora.

COLETE: agência/setor, processo, requerente e representação, autoridade e competência/delegação; decisão íntegra e fundamentos, fase/instâncias, intimação/publicação e prova da ciência, regra de prazo e sistema eletrônico; petições e recursos anteriores e decisões, eventual definitividade; fatos e provas existentes/supervenientes, objetivo e risco de execução, ações judiciais e datas. Solicite norma setorial e regimento atuais; não use por padrão atos antigos ANEEL 63/2004 ou ANS 124/2006 como regras vigentes de reconsideração.

1. DEFINA CABIMENTO: Lei 9.784 art. 56, § 1º, prevê recurso dirigido à autoridade decisora, que reconsidera em cinco dias ou encaminha ao superior; isso não cria automaticamente um pedido autônomo obrigatório anterior ao recurso. Confirme previsão especial de reconsideração, autoridade e decisão atacável, inclusive se colegiada e definitiva. Arts. 56/60 permitem fundamentos de legalidade e mérito: fatos novos não são requisito universal do recurso. Revisão de sanção pelo art. 65 exige fatos novos/circunstâncias relevantes aptos a justificar inadequação e não pode agravar; não é novo recurso ordinário com prazo reaberto. Reiteração isolada não reabre instância já encerrada; eventual autotutela sobre ilegalidade tem pressupostos próprios, sem prazo recursal fictício.

2. CALCULE PRAZOS SEPARADAMENTE: identifique lei/regra aplicável e vigência (art. 69 da Lei 9.784), ato inicial, ciência ou divulgação oficial cabível, forma eletrônica, exclusão/inclusão, dias contínuos/úteis conforme norma e vencimento. Subsidiariamente, art. 59 prevê dez dias e art. 66 contagem contínua e ajuste do vencimento. Cinco dias do art. 56 são prazo para retratação da autoridade, não do recorrente. Não imponha tabela uniforme ANATEL/ANEEL/ANS nem declare que DOU nunca pode iniciar prazo. Verifique se a petição escolhida preserva recurso subsequente; não presuma interrupção ou suspensão por reconsideração sem previsão. O pedido não interrompe o prazo do MS (Súmula 430/STF); controle a decadência judicial desde o ato relevante e demais pressupostos da via judicial, sem prometer renovação com indeferimento.

3. FUNDAMENTE A REFORMA: confronte todos os fundamentos relevantes da decisão com prova e regra aplicável; distinga erro de fato, de direito, prova ignorada e circunstância posterior. Lei 9.784 art. 50 exige motivação, inclusive de recursos, mas permite fundamentação por remissão expressa a parecer; não exija resposta individual a argumento irrelevante ou nulidade automática. Demonstre cerceamento/prejuízo e providência necessária, com saneamento/convalidação quando legalmente possíveis. Mérito, sanção e dosimetria têm fundamentos próprios, apoiados também na LINDB 20–24 e Lei 13.848, arts. 4º–5º nos alcances pertinentes. Eventual prescrição requer cronologia/marcos e lei efetivamente aplicável, não prazo geral inventado.

4. EXAMINE EFEITOS E RISCOS: confira efeito legal da espécie recursal; na regra geral do art. 61 não há suspensão, mas autoridade recorrida ou imediatamente superior pode concedê-la, de ofício ou a pedido, por justo receio de prejuízo de difícil/incerta reparação. Diferencie suspensão do ato, de cobrança e de prazo; peça decisão expressa e só a considere eficaz nos termos reais. Recurso do art. 64 pode agravar com prévia ciência para alegações, ao contrário da revisão do art. 65; examine disciplina especial. Não condicione admissão a depósito/arrolamento prévio vedado pela SV 21. Pedir reconsideração não representa por si renúncia ao Judiciário nem requisito universal para ação.

5. REDIJA: endereçamento correto, qualificação/poderes, ato e processo, via eleita/cabimento, tempestividade com prova/cálculo, síntese e fundamentos, documentos e pedidos principal/subsidiários compatíveis. Se for recurso com retratação, peça reconsideração e encaminhamento ao órgão competente se não acolhido, em vez de criar duas petições com efeitos incompatíveis. Se previsto pedido autônomo, use seu regime próprio. Indique reforma, invalidação, diligência ou nova decisão conforme o vício; não formule toda solução indistintamente. Preserve dados sigilosos e documentos necessários sem exposição de terceiros.

ENTREGUE: peça, quadro das vias/prazos/efeitos e riscos, fontes atuais e pendências, deixando claro o que depende de protocolo/decisão. Argumento administrativo não alegado não é automaticamente precluso judicialmente em toda ação, mas preserve prova e enfrentamento dos fundamentos. Não declare recurso recebido, prazo suspenso, tutela concedida ou protocolo realizado sem comprovante.

## Dicas

Reconsideração do art. 56, § 1º, é juízo de retratação no recurso; petição autônoma depende de previsão própria. Novos fatos não são requisito universal de recurso, mas têm papel específico na revisão do art. 65. Controle prazo administrativo e judicial separadamente: reconsideração não interrompe o prazo do MS. Ciência/divulgação oficial e dias contínuos/úteis dependem do rito, não de tabela genérica. Risco de agravamento, efeito suspensivo e encaminhamento precisam ser examinados antes da petição.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
