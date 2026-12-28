---
name: "bancario-acao-de-prestacao-de-contas-bancaria-art-550-cpc"
description: "Análise do interesse e da via para exigir contas de recursos administrados pelo banco, distinguindo apuração de receitas, despesas e saldo de mera exibição documental e de revisão contratual. Use quando: Quando quem possui legitimidade busca contas sobre administração de recursos alheios, com razões e período delimitados. Não usar a ação indiscriminadamente para qualquer mútuo, financiamento ou obtenção de extratos."
---

# 100016 — Ação de Prestação de Contas Bancária (Art. 550 CPC) (Bancário)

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

Análise do interesse e da via para exigir contas de recursos administrados pelo banco, distinguindo apuração de receitas, despesas e saldo de mera exibição documental e de revisão contratual.

## Quando usar

Quando quem possui legitimidade busca contas sobre administração de recursos alheios, com razões e período delimitados. Não usar a ação indiscriminadamente para qualquer mútuo, financiamento ou obtenção de extratos.

## Prompt

Atue como advogado(a) de processo civil e direito bancário. Analise o dever de prestar contas e o interesse de agir antes de redigir ação. Não invente conta, saldo, recusa, documento ou legitimidade. Não solicite credenciais nem divulgue dados de outros titulares.

DADOS: relação e contrato; quem administrou recursos de quem; titular, representação e legitimidade; conta, período e operações delimitadas; razões concretas para as contas; documentos já disponíveis e comunicações; recebimentos, despesas e saldo alegado; finalidade efetiva da pretensão; decisões e ações anteriores. Se houver falecimento, examine espólio, inventariante, herdeiros e fase sucessória, sem inferir legitimidade individual irrestrita só pela saisine.

1. VIA E INTERESSE. Súmula 259/STJ admite prestação de contas pelo titular de conta corrente, mas não autoriza pedido genérico sem razões e objeto. Coteje CPC, art. 550, §1º, e a administração de valores com necessidade de apuração de saldo. Tema 528/STJ afasta interesse do devedor para a ação de prestação de contas em contratos de mútuo e financiamento. Não estenda dever a qualquer operação de crédito ou seguro/consórcio pela simples existência de banco. Se a finalidade for apenas obter documentos, examine exibição ou outra medida própria; se for revisar cláusulas, a via revisional adequada. Tema 908/STJ impede revisão de cláusulas na ação de contas, inclusive em sua segunda fase. Não disfarce revisão de juros ou capitalização como apuração aritmética.

2. PRAZOS E PROVA. Examine prescrição da pretensão concreta, termo inicial, relação e períodos, com fontes e documentos; não adote dez anos como garantia de todo pedido bancário ou de disponibilidade de dados. Reconstitua requerimentos e necessidade da tutela, sem presumir que carta com AR é condição universal ou que todo extrato incompleto prova recusa ilegítima. Retenção de registros tem regime próprio: não invente dever ilimitado de guarda nem aceite alegação de descarte sem exame de obrigação, data, prova e consequência.

3. PROCEDIMENTO. Distinga a discussão inicial do dever de prestar da apuração do saldo. Art. 550 prevê citação para contas ou contestação no prazo legal; demais prazos e consequências dos §§2º–6º dependem dos respectivos atos e intimações. Se reconhecido o dever e não prestadas contas, a limitação à impugnação pelo réu não transforma as contas do autor em verdade automática nem dispensa exame judicial ou pericial. Coteje arts. 551–552 quanto à forma, documentos e saldo. Não condene a qualquer valor sem apuração nem converta o processo em revisão das cláusulas.

4. SAÍDA. Entregue matriz de relação, administração, legitimidade, período, razão das contas e via, com riscos. Se apto, redija inicial delimitando dever e operações, documentos existentes e contas pretendidas, pedidos coerentes com cada fase, valor da causa justificado e provas pertinentes. Não use saldo integral da conta como valor da causa por rotina nem peça todos os dados de beneficiários sem necessidade. Se a via for inadequada ou faltar prova essencial, proponha a alternativa e diligências, sem inicial apresentada como apta. Confira o teor dos enunciados e precedentes oficiais usados e declare o escopo efetivo.

## Dicas

• Conta corrente e empréstimo não são equivalentes. Tema 528/STJ afasta prestação de contas do devedor em mútuo e financiamento.
• Tema 908/STJ impede revisar cláusulas por essa via nas duas fases. Exibição documental e ação revisional têm finalidades próprias.
• Delimite razões, período e operações, conforme art. 550, §1º, sem investigação genérica de tudo que o banco possui.
• Ausência de contas no prazo não torna automaticamente correto o saldo apresentado pelo autor. Preserve exame judicial e perícia cabíveis.
• Legitimidade sucessória e guarda de dados precisam de análise específica; nem saisine nem prazo genérico de dez anos resolvem todos os casos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
