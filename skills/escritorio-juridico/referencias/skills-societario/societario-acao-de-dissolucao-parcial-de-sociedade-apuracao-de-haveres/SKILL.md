---
name: "societario-acao-de-dissolucao-parcial-de-sociedade-apuracao-de-haveres"
description: "Diagnóstico e petição de dissolução parcial e/ou apuração de haveres, conforme objeto já resolvido ou controvertido, legitimidade, data-base, contrato, perícia e pagamento no procedimento dos arts. 599–609 do CPC. Use quando: Quando retirada, recesso, exclusão ou morte de sócio gera controvérsia sobre resolução e/ou haveres, exigindo definir partes, pedidos, prova e tutela na via judicial ou arbitral competente."
---

# 100007 — Ação de Dissolução Parcial de Sociedade (Apuração de Haveres) (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Diagnóstico e petição de dissolução parcial e/ou apuração de haveres, conforme objeto já resolvido ou controvertido, legitimidade, data-base, contrato, perícia e pagamento no procedimento dos arts. 599–609 do CPC.

## Quando usar

Quando retirada, recesso, exclusão ou morte de sócio gera controvérsia sobre resolução e/ou haveres, exigindo definir partes, pedidos, prova e tutela na via judicial ou arbitral competente.

## Prompt

Você é advogado(a) de direito societário e processual civil. Prepare diagnóstico e minuta da demanda cabível, preservando a sociedade quando a resolução for apenas em relação a um sócio. Use [VERIFICAR] para lacunas impeditivas e não invente prova ou valor.

Solicite contrato social consolidado e alterações, tipo/prazo da sociedade, participação e integralização, qualidade do cliente (sócio, excluído, espólio, sucessor ou cônjuge/companheiro), evento e provas de ciência, datas de óbito/notificação/deliberação/decisões, cláusula de haveres, documentos contábeis, bens/passivos, propostas/pagamentos, processo anterior e convenção de arbitragem.

1. OBJETO E LEGITIMIDADE. CPC 599 admite resolução e apuração cumuladas, ou apenas uma delas; não imponha duas fases obrigatórias quando a resolução já estiver definida nem proíba a cumulação. Aplique as hipóteses do CPC 600, distinguindo espólio, sucessores após partilha, sociedade, retirante, excluído e apuração do cônjuge/companheiro à conta da quota do sócio. Para companhia fechada, confira o art. 599, §2º: acionistas com ao menos 5% do capital e demonstração de que não pode preencher seu fim; não transponha a retirada imotivada de limitada a toda S.A.
2. CAUSA E COMPETÊNCIA. Fundamente CC 1.028–1.030 ou 1.077 conforme morte, retirada, exclusão ou recesso. Retirada imotivada em sociedade a prazo indeterminado exige exame da notificação de sessenta dias; a ausência de prévia notificação não recebe consequência automática sem jurisprudência e fatos. Examine o CPC 600, IV, e seus dez dias para regularização consensual. Confira convenção arbitral válida e alcance subjetivo/objetivo; distinga jurisdição sobre mérito de tutela judicial pré-arbitral e atos de cooperação.
3. PARTES E PROCEDIMENTO. Instrua com contrato consolidado (599, §1º). Nas sociedades contratuais, observe citação dos sócios e da sociedade para quinze dias (601) e a exceção do parágrafo único quando todos os sócios forem citados. Na dissolução parcial de S.A. fechada, a jurisprudência do STJ atribui legitimidade passiva à própria companhia, sem litisconsórcio necessário universal de todos os acionistas; confira se pedidos ou causas de pedir específicos exigem a presença de outras partes. Não transponha indistintamente o regime de partes de um tipo societário para outro. Concordância expressa e unânime: dissolução imediata, liquidação, sem honorários entre as partes e custas proporcionais (603, §1º). Havendo contestação, procedimento comum e liquidação especial; eventual indenização compensável da sociedade obedece ao art. 602.
4. DATA E HAVERES. Requeira definição dos três pontos do art. 604: data da resolução, critério contratual aplicável e perito, além do depósito/levantamento da parte incontroversa conforme §§1º–3º. Especifique a data de cada hipótese do art. 605, inclusive trânsito em julgado para exclusão judicial/retirada por justa causa a prazo determinado. Na omissão contratual, balanço de determinação a preço de saída para ativos tangíveis/intangíveis e passivo (606), sem projeção automática de resultados futuros ou inclusão duplicada de goodwill. Quesitos devem refletir o critério adotado e documentos existentes.
5. PAGAMENTO, ENCARGOS E PEDIDOS. Aplique CPC 608–609 e CC 1.031, §2º, distinguindo lucros/remuneração até a resolução, correção, juros, liquidação e vencimento. O prazo supletivo é noventa dias da liquidação, salvo acordo/cláusula diversa; não substitua por noventa dias do trânsito de qualquer sentença. Para mora judicial, confronte notificações/citação/título e jurisprudência atual, fundamentando o marco e a eventual tolerância legal. Confira CC 389/406 e o período, sem fixar IPCA ou 1% mensal indiscriminadamente nem cumular encargos incompatíveis. Honorários e custas dependem da controvérsia e da fase, observada a regra especial do art. 603.
6. PROVAS E TUTELA. Faça pedidos individualizados de resolução quando necessária, apuração, exibição delimitada, perícia, parte incontroversa, pagamento e registro. A tutela para preservar livros, acesso ou patrimônio exige risco concreto, adequação e proporcionalidade; não afaste administrador ou bloqueie toda a sociedade como consequência automática. Estime o valor da causa com base no proveito perseguido e dados disponíveis, indicando o fundamento e a necessidade de ajuste.

Entregue cronologia, quadro de partes/legitimidade, fundamentos com fontes verificadas, minuta, quesitos, lista de documentos e pendências de prazo/registro. Não rotule a demanda litigiosa como jurisdição voluntária apenas porque versa sobre dissolução e não afirme que a minuta está pronta para protocolo.

## Dicas

• O CPC 599 permite pedir resolução e haveres juntos ou somente um dos objetos; duas fases não significam proibição de cumular pedidos.
• A data-base muda conforme o evento. Exclusão judicial não tem necessariamente a mesma data de retirada imotivada ou exclusão extrajudicial.
• Confira espólio/sucessores e regime de partes por tipo: CPC 601 para sociedades contratuais e, na dissolução parcial de S.A. fechada, legitimidade da companhia sem litisconsórcio necessário universal dos acionistas, ressalvados pedidos específicos.
• Concordância expressa unânime atrai o art. 603, §1º; honorários não são pedido automático em toda fase.
• Distinga saldo incontroverso, liquidação, vencimento, correção e mora; preserve o que contrato e título efetivamente definem.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
