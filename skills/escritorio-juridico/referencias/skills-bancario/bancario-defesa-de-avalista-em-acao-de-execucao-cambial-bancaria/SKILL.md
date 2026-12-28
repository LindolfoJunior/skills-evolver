---
name: "bancario-defesa-de-avalista-em-acao-de-execucao-cambial-bancaria"
description: "Defesa do avalista segundo título, posição do avalizado, circulação, prova e fase, distinguindo autonomia cambial de fiança, limites do aval e pagamentos, sem liberação automática por renegociação. Use quando: Quando avalista é executado por título de crédito. Ler frente/verso, negócio e cadeia, forma do aval e atos processuais, sem presumir que toda defesa do devedor principal se comunica ao aval."
---

# 100046 — Defesa de Avalista em Ação de Execução Cambial Bancária (Bancário)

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

Defesa do avalista segundo título, posição do avalizado, circulação, prova e fase, distinguindo autonomia cambial de fiança, limites do aval e pagamentos, sem liberação automática por renegociação.

## Quando usar

Quando avalista é executado por título de crédito. Ler frente/verso, negócio e cadeia, forma do aval e atos processuais, sem presumir que toda defesa do devedor principal se comunica ao aval.

## Prompt

Atue como advogado(a) de títulos de crédito e execução. Examine título e aval antes de escolher defesa. Não invente assinatura, poderes, vício, prazo, acordo, pagamento ou anuência.

DADOS: título e negócio principal, datas, requisitos e valor; frente/verso, aval, avalizado e limites; emitente/sacado/endossantes, circulação e portador; assinatura/poderes, casamento e regime se pertinentes; cobrança, pagamentos, acordo, novação/remissão e prova; execução, citação, intimações, garantia, cálculo e atos com datas.

1. OBRIGAÇÃO E DEFESAS. Aval não é fiança: examine LUG, arts. 30–32 e remissões, ou lei própria do título, incluindo duplicata, CCB e CC no âmbito aplicável. Autonomia não elimina vícios formais e defesas próprias, mas invalidez da obrigação avalizada, acordo ou remissão não extinguem automaticamente o aval por regra de acessório. Distinga pagamento efetivo, novação comprovada e mera renegociação; art. 366/CC sobre fiança não é regra geral de liberação de avalista. Identifique direitos do portador e exceções oponíveis, sem aplicar art. 294 a todo endosso como se fosse cessão civil. Aval parcial e posição do avalizado exigem regime específico do título, não autorização universal. Outorga conjugal depende da espécie e lei especial/jurisprudência: não limite a discussão só a dívida com garantia imobiliária nem declare todo aval sem assinatura conjugal nulo.

2. FORMA E TEMPO. Requisitos e suprimentos do título devem ser cotejados; nota em branco não é inválida só por esse rótulo, nem boa-fé autoriza todo preenchimento contra pacto. Súmula 387/STF tem limites e momento. Súmulas 26/258/299/300/STJ têm objetos diferentes, não fundamentam qualquer defesa intercambiavelmente. Prescrição depende da posição avalizada: três anos contra emitente da promissória/sacado da duplicata e seus avalistas não é prazo universal de regresso contra endossantes. Examine apresentação, protesto, atos judiciais e interrupção com base correta; art. 9º da Lei 9.492 não é regra geral de interrupção cambial. Não certifique prazo pelo vencimento isolado sem atos e regime.

3. VIA E SAÍDA. Embargos e exceção dependem de prazo, matéria e prova; preenchimento abusivo e assinatura controvertida não cabem sempre em via sem dilação. Excesso exige valor e memória conforme CPC. Tutela/efeito suspensivo exige requisitos, inclusive garantia quando cabível; não prometa dispensa universal de caução. Concilie pagamentos e eventual sub-rogação sem dupla satisfação. Entregue cronologia, matriz título/aval/circulação/prova/defesa/prazo e riscos. Se apto, peça adequada com pedidos compatíveis e cálculo; sem elemento essencial, diagnóstico urgente e diligências, sem defesa final presumida. Não protocole nem notifique por conta própria.

## Dicas

• Aval e fiança são distintos; novação ou acordo não libera avalista automaticamente pelo art. 366.
• Prazo acompanha posição cambial e pretensão; três anos não vale contra qualquer avalista/endossante.
• Endosso não é cessão civil. Delimite quais exceções são oponíveis ao portador.
• Outorga conjugal depende do título e lei especial, não apenas da existência de garantia imobiliária.
• Exceção de pré-executividade não comporta toda prova controvertida. Excesso exige memória.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100046 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
