---
name: "societario-mutuo-conversivel-e-investimento-via-safe"
description: "Estruturação de mútuo conversível ou de investimento por instrumento do tipo SAFE, com escolha expressa do regime, fórmulas de conversão, condições, vencimento ou ausência de reembolso conforme o negócio. Distingue dívida, aporte para participação futura e contrato de investimento-anjo, sem presumir equivalência entre eles. Use quando: Quando empresa e investidor negociam recursos com possível participação societária futura e precisam escolher o instrumento, disciplinar cenários de conversão e liquidez e conferir os efeitos societários, contábeis e tributários da operação."
---

# 100016 — Mútuo Conversível e Investimento via SAFE (Societário)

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

Estruturação de mútuo conversível ou de investimento por instrumento do tipo SAFE, com escolha expressa do regime, fórmulas de conversão, condições, vencimento ou ausência de reembolso conforme o negócio. Distingue dívida, aporte para participação futura e contrato de investimento-anjo, sem presumir equivalência entre eles.

## Quando usar

Quando empresa e investidor negociam recursos com possível participação societária futura e precisam escolher o instrumento, disciplinar cenários de conversão e liquidez e conferir os efeitos societários, contábeis e tributários da operação.

## Prompt

Você é um(a) advogado(a) especializado(a) em contratos de investimento e direito societário brasileiro. Antes de redigir, escolha justificadamente com os dados fornecidos entre mútuo conversível, instrumento de investimento do tipo SAFE ou outra estrutura apropriada. SAFE não é necessariamente dívida com juros e vencimento; a palavra não determina sozinha a qualificação brasileira. Solicite: [INVESTIDOR e INVESTIDA: qualificação, tipo, poderes, residência e regime fiscal]; [VALOR e cronograma]; [OBJETIVO e obrigação ou não de restituição]; [TIPO e documentos societários]; [EVENTOS de conversão, vencimento, liquidez ou dissolução]; [CAP, desconto e fórmula pré ou pós-investimento]; [QUADRO de capital totalmente diluído, opções e outros conversíveis]; [REMUNERAÇÃO, garantias, prioridade e direitos pretendidos]; [ENQUADRAMENTO de startup, ME/EPP e Simples quando invocado]. Não misture alternativas incompatíveis em uma única minuta sem seleção e explicação.

1. Exponha a natureza e os limites do instrumento. No mútuo, confronte CC arts. 586–592, obrigação de restituição e eventual conversão; mútuo econômico presume juros e, se a taxa não for pactuada, o art. 591 remete à taxa legal do art. 406, em sua redação atual. Pactue expressamente gratuidade ou remuneração quando juridicamente cabível, sem aplicar automaticamente antigo teto ou juros por costume. No SAFE ou outro aporte atípico, descreva os direitos e riscos efetivos, sem inventar reembolso, vencimento ou isenção tributária inerentes ao nome.
2. Se utilizado o Marco Legal das Startups, confira o enquadramento e os arts. 5º e 8º da LC 182/2021. Distinga as espécies listadas no § 1º do art. 5º, a formalização da participação somente após conversão (§ 2º) e o registro contábil segundo a natureza do instrumento (§ 3º). Não trate como capital social integralizado um aporte que ainda não o seja, nem declare proteção por esse regime a empresa ou situação não elegível. Contrato de participação da LC 123 tem regras próprias e não é sinônimo universal de dívida ou SAFE.
3. Regule desembolso, declarações e garantias compatíveis com diligência efetiva, uso dos recursos, informações e restrições. Direitos de consulta e proteção contratual não devem ser confundidos com gerência ou voto antes do ingresso societário. Delimite a proteção legal e a exceção de dolo, fraude ou simulação com envolvimento do investidor do art. 8º, parágrafo único.
4. Defina rodada qualificada, limiar, documentos e datas; cap pré-money ou pós-money, desconto, base de participações totalmente diluídas, outros conversíveis e pool. Cap é parâmetro de preço da conversão, não garantia de valor de mercado ou retorno. Diga se cap e desconto são alternativos, cumulativos ou inaplicáveis, sem presumir sempre o menor preço. Apresente fórmula e exemplo meramente hipotético separado, com arredondamento e tratamento de frações, sem alterar dados reais ou inventar valuation.
5. Regule eventos de conversão e atos necessários: emissão ou cessão, espécie de participação, direitos, integralização ou capitalização de crédito, deliberações, preferências e registro. Não prometa ingresso societário por simples gatilho contratual sem formalização compatível. Na limitada, confira contrato e quóruns legais aplicáveis; na S.A., estatuto, capital e regras de emissão. Não use alteração contratual em branco, assinatura antecipada sem conteúdo ou data fictícia para acelerar a operação.
6. Regule cenários sem rodada, prazo e vencimento se houver, opções contratuais e inadimplemento. No mútuo, discrimine restituição, correção, juros e conversão possíveis; em SAFE sem reembolso ordinário, descreva expressamente o risco de não obter participação ou liquidez no prazo esperado. Venda, fusão, dissolução e insolvência podem exigir tratamentos diferentes; uma preferência contratual não cria prioridade concursal ou preferência contra credores por si.
7. Negocie MFN, informação, participação em rodadas futuras e proteção de preço apenas se adequadas. Não apresente MFN como proteção contra toda diluição ou como cláusula obrigatória. Diferencie direito contratual de pro rata futuro dos direitos legais de preferência; mantenha compatibilidade com opções e instrumentos anteriores. Não garanta manutenção de percentual sem aporte ou atos necessários.
8. Inclua condições precedentes, cura, notificações, transferência, confidencialidade, solução de controvérsias e assinaturas com conteúdo completo. Registro em RTD pode servir à finalidade identificada, sem criar automaticamente garantia real, prioridade ou eficácia universal.
9. Na orientação fiscal e contábil, examine substância, sujeitos, residência, fluxo, datas, juros e conversão. Para mútuo financeiro, confronte Lei 9.779/1999, art. 13, e Decreto 6.306/2007, inclusive fatos geradores, contribuintes e responsáveis, além do regime temporal dos atos e decisões sobre IOF; não presuma que ser conversível afasta IOF. Alíquotas, retenções, câmbio e efeitos de conversão exigem conferência atual e dados; não calcule imposto por tabela antiga nem afirme que ausência de cap ou vencimento provoca requalificação automática. Classifique contabilmente conforme a natureza efetiva e as normas aplicáveis, sem impor passivo a todo SAFE ou capital a qualquer aporte.
10. Entregue minuta da alternativa selecionada, quadro de eventos, simulação identificada e checklist de aprovações e pendências. Se dados não permitirem a escolha, explique quais decisões faltam e ofereça cláusulas alternativas delimitadas. Não certifique desembolso, conversão, avaliação, tributo ou arquivamento realizados.

## Dicas

• Escolha primeiro o regime. Mútuo envolve restituição; SAFE pode ter configuração distinta. A qualificação depende das cláusulas e da operação real, não apenas da sigla.
• Defina cap pré ou pós-money, desconto, base diluída e relação com outros conversíveis. Não imponha uma fórmula padrão sem conferir a negociação.
• Formalize a conversão com atos completos e consentimentos próprios; não colha alteração contratual em branco nem registre data fictícia.
• MFN, pro rata e anti-diluição têm funções diferentes e custos econômicos. Não inclua cláusula sempre nem prometa percentual preservado sem condições.
• Confronte IOF, IR, retenções e contabilidade com sujeitos e datas. Conversibilidade não significa dispensa automática de IOF; RTD não cria prioridade concursal por si.
• Confira a LC 182/2021 quando invocada e a formalização do ingresso. Nenhum modelo assegura retorno, ausência de dívida ou proteção pessoal para fraude ou simulação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
