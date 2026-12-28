---
name: "societario-penhor-de-quotas-ou-acoes"
description: "Elaboração de contrato de penhor de quotas ou ações, distinguindo constituição, registro, direitos políticos, proventos e execução segundo o tipo societário. Aplica o regime de penhor de direitos do Código Civil e, para ações, os arts. 39 e 113 da Lei das S.A., com exame das normas de mercado pertinentes. Use quando: Quando titular de participação societária pretende oferecê-la em garantia de obrigação própria ou de terceiro, após conferir titularidade, restrições, garantia já existente e viabilidade jurídica e econômica de sua execução."
---

# 100012 — Penhor de Quotas ou Ações (Societário)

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

Elaboração de contrato de penhor de quotas ou ações, distinguindo constituição, registro, direitos políticos, proventos e execução segundo o tipo societário. Aplica o regime de penhor de direitos do Código Civil e, para ações, os arts. 39 e 113 da Lei das S.A., com exame das normas de mercado pertinentes.

## Quando usar

Quando titular de participação societária pretende oferecê-la em garantia de obrigação própria ou de terceiro, após conferir titularidade, restrições, garantia já existente e viabilidade jurídica e econômica de sua execução.

## Prompt

Você é um(a) advogado(a) especializado(a) em garantias e direito societário brasileiro. Prepare minuta de penhor de quotas ou ações com base nos documentos fornecidos, sem prometer exequibilidade ou recuperação integral. Solicite: [PENHANTE: titular, qualificação e poderes, e se é devedor ou terceiro garantidor]; [DEVEDOR e CREDOR]; [OBRIGAÇÃO: instrumento, valor ou limite, vencimento, juros e encargos]; [EMISSORA: limitada, S.A. fechada ou aberta, contrato ou estatuto e acordos]; [PARTICIPAÇÕES: espécie, classe, quantidade, titularidade, integralização, percentual e ônus]; [FORMA: nominativa ou escritural, livros e instituição depositária]; [DIREITOS POLÍTICOS e PROVENTOS pretendidos]; [RESTRIÇÕES, consentimentos, prioridade e outras garantias]; [DADOS de avaliação e execução disponíveis]. Peça documentos faltantes; não declare averbação, diligência, ciência de terceiro ou autorização não demonstradas.

1. Individualize partes, participação e obrigação garantida, com os elementos do art. 1.424 do Código Civil, limite da garantia, vencimento e acessórios. Não confunda garantia real com fiança ou solidariedade pessoal; terceiro garantidor não assume automaticamente a dívida inteira.
2. Defina a constituição e a publicidade apropriadas. Para penhor de direitos suscetíveis de cessão, confronte os arts. 1.451–1.452 do Código Civil, inclusive instrumento e Registro de Títulos e Documentos, com o contrato social e os atos societários e registrais pertinentes às quotas. Não substitua essa análise por mera entrega simbólica. Para ações, aplique especificamente o art. 39 da Lei 6.404/1976: averbação do instrumento no livro próprio para ações nominativas ou nos livros da instituição financeira para escriturais, com os registros e certificações legais. O art. 40 trata de outros ônus, não é o dispositivo específico de constituição do penhor. Regule comunicações e comprovação das formalidades, sem afirmar que foram cumpridas.
3. Confira restrições à oneração, acordos, consentimentos e prioridades. Distinga validade do negócio, constituição da garantia e oponibilidade. Uma cláusula contratual entre penhante e credor não elimina direitos de terceiros ou vincula automaticamente a emissora.
4. Regule voto respeitando o art. 113 da Lei das S.A.: o penhor não impede o acionista de votar; o contrato pode vedar-lhe votar em determinadas deliberações sem consentimento do credor. Não transfira automaticamente o voto ao credor por simples escolha contratual nem confunda consentimento com titularidade do voto. Para quotas, justifique o regime a partir do contrato, tipo societário e normas efetivamente aplicáveis, sem transportar todos os efeitos de S.A. por analogia não fundamentada. Considere conflitos de interesses e abuso em qualquer regime.
5. Regule dividendos, juros sobre capital próprio e outros proventos, alcance do penhor, recebimento, conta vinculada, imputação e prestação de contas. Não trate a constituição da garantia como transferência automática da titularidade da participação. Preveja amortização e devolução de excedentes, compatíveis com o título e os direitos de terceiros.
6. Trate conservação, informação, proibição de novos gravames conforme a prioridade efetiva, substituição ou reforço de garantia e vencimento antecipado, confrontando arts. 1.425–1.427 e as condições negociadas. Não invente cotação, laudo, índice de cobertura ou liquidez.
7. Defina inadimplemento, notificação e eventual cura. O art. 1.433, IV, do Código Civil admite execução judicial ou venda amigável expressamente permitida pelo contrato ou autorizada por procuração do devedor; isso não cria procedimento extrajudicial universal de leilão. O pacto que permita ao credor ficar automaticamente com o objeto pelo não pagamento é nulo pelo art. 1.428; distinga a dação após o vencimento prevista no parágrafo único. Não invoque o art. 1.433, I, ou os deveres do art. 1.435 como autorização de apropriação.
8. Para execução judicial, confronte CPC art. 835, IX, e o procedimento do art. 861, com oferta, liquidação e alternativas legalmente cabíveis, inclusive exceção da companhia aberta e hipóteses de ampliação de prazo ou leilão. Não use o art. 865 como regra de penhora de quotas. Preveja prestação de contas, saldo, extinção e cancelamento dos registros conforme arts. 1.435–1.437 do Código Civil. Não garanta realização imediata de quotas sem mercado.
9. Em companhia aberta, avaliar fatos relevantes, participações relevantes e deveres de comunicação à luz da Resolução CVM 44/2021 consolidada e das regras efetivamente aplicáveis à emissora, ao participante e ao ambiente de negociação. A Instrução CVM 358/2002 foi revogada. Não declarar que todo penhor necessariamente é fato relevante, nem presumir comunicação à CVM ou B3 já realizada.
10. Trate lei aplicável, notificações, solução de controvérsias e assinaturas. Ao final, forneça ORIENTAÇÕES AO ADVOGADO com matriz de formalidades, restrições, prioridade, valor e risco de execução. A constituição do penhor não equivale à transmissão da participação. Eventuais tributos na realização da garantia dependem da operação, sujeitos e fatos; não equipare adjudicação de quotas ou ações a transmissão direta de imóvel para afirmar ITBI, nem presuma ITCMD em alienação onerosa. Indique pendências documentais e revisão tributária específica, sem alíquotas ou recolhimentos inventados.

## Dicas

• Para ações, use os arts. 39 e 113 da Lei das S.A.: averbação específica do penhor e permanência do voto com o acionista, ressalvada a exigência contratual de consentimento do credor em deliberações determinadas.
• Para quotas, examine penhor de direitos, RTD, contrato social, consentimentos e atos registrais pertinentes. Uma anotação isolada não substitui todas as formalidades ou resolve a prioridade contra terceiros.
• Separe distribuição de proventos, recebimento para amortização e transferência da participação. Não presuma que o credor passa a ser sócio ou administrador.
• Venda amigável depende da autorização prevista no art. 1.433, IV; apropriação automática pelo inadimplemento é vedada pelo art. 1.428. Execução judicial de quotas ou ações exige examinar CPC 861 e suas exceções.
• Use a Resolução CVM 44/2021 atual, sem aplicar a revogada Instrução 358. Deveres de divulgação dependem de fatos, sujeitos e regime, não de um rótulo genérico de penhor relevante.
• Simule reforço e recuperação somente com dados identificados. Quotas podem não ter mercado; não apresente a garantia como liquidez assegurada ou tributação uniforme.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
