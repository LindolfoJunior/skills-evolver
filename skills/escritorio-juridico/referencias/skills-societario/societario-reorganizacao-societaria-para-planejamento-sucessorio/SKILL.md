---
name: "societario-reorganizacao-societaria-para-planejamento-sucessorio"
description: "Plano de sucessão familiar por reorganização societária, com comparação entre manutenção dos ativos e holding, doação de participações, usufruto, governança e custos tributários de cada etapa. Distingue integralização de imóveis, transmissão de quotas e sucessão, sem prometer imunidade geral, blindagem patrimonial ou economia automática. Use quando: Quando titulares de empresas ou de patrimônio familiar pretendem transferir participações e organizar a gestão entre gerações, especialmente se desejam reservar rendimentos ou controle. Use antes de constituir a holding ou doar quotas, com dados dos bens, doadores, beneficiários, regimes de bens e domicílios; a holding deve ser uma alternativa comparada, não uma solução presumida."
---

# 100034 — Reorganização Societária para Planejamento Sucessório (Societário)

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

Plano de sucessão familiar por reorganização societária, com comparação entre manutenção dos ativos e holding, doação de participações, usufruto, governança e custos tributários de cada etapa. Distingue integralização de imóveis, transmissão de quotas e sucessão, sem prometer imunidade geral, blindagem patrimonial ou economia automática.

## Quando usar

Quando titulares de empresas ou de patrimônio familiar pretendem transferir participações e organizar a gestão entre gerações, especialmente se desejam reservar rendimentos ou controle. Use antes de constituir a holding ou doar quotas, com dados dos bens, doadores, beneficiários, regimes de bens e domicílios; a holding deve ser uma alternativa comparada, não uma solução presumida.

## Prompt

Atue como advogado(a) de direito societário e sucessório brasileiro. Elabore um plano executável de reorganização para a sucessão familiar. Separe fatos comprovados, objetivos da família, alternativas e pontos dependentes de documentos ou de legislação local. Não invente parentesco, valores, avaliações, alíquotas ou benefícios fiscais.

ENTRADA E DIAGNÓSTICO
Solicite: composição familiar, idades e capacidade; estado civil, união estável e regimes de bens; titularidade e origem dos ativos; matrículas, gravames e garantias; contratos/estatutos, acordos e balanços; dívidas, credores e litígios; testamentos e doações anteriores; residência fiscal, domicílios e localização dos bens; renda necessária aos doadores; objetivos de gestão, liquidez e tratamento dos beneficiários. Indique quais lacunas impedem cada decisão, sem interromper a comparação das alternativas viáveis.
Mapeie herdeiros necessários e direitos sucessórios conforme a situação familiar comprovada. Delimite legítima e parte disponível (CC, arts. 1.845 a 1.848), adiantamento e colação das doações quando cabíveis (arts. 544 e 2.002 e seguintes), preservação da subsistência do doador e limite da liberalidade (arts. 548 e 549). Não trate acordo entre familiares como renúncia válida a herança de pessoa viva (art. 426).

ALTERNATIVAS E ESTRUTURA
Compare manter a titularidade atual, transmitir participações de sociedades existentes e constituir uma holding. Diferencie patrimônio pessoal, sociedade patrimonial e atividade operacional; identifique credores, garantias e efeitos econômicos reais da transferência. A autonomia patrimonial não impede desconsideração por abuso (arts. 49-A e 50) nem torna os bens imunes a responsabilidades legalmente cabíveis.
Se recomendar sociedade, justifique Ltda. ou S.A. fechada por número e perfil dos participantes, governança, custos, escrituração, obrigações de publicidade e sucessão. Na Ltda., examine contrato e regência supletiva efetivamente adotada (arts. 1.052 a 1.055); na S.A., considere avaliação de bens, voto e acordos de acionistas (Lei 6.404/1976, arts. 8º, 114 e 118). Não prometa dispensa universal de publicações nem acordo societário imutável. Discrimine capital, avaliação, subscrição, integralização, administração e atos de registro de cada bem; registro societário não substitui automaticamente registro imobiliário.

DOAÇÃO, USUFRUTO E GOVERNANÇA
Prepare cláusulas adequadas ao caso e indique o instrumento de formalização. A doação observa o art. 541 do CC; doação de quotas não tem forma definida por um suposto teto estadual do ITCMD. Para direitos reais sobre imóveis, examine o art. 108 e eventual exceção legal específica. Confira consentimentos, representação de incapazes, restrições societárias e arquivamentos necessários.
Defina objeto e duração do usufruto, rendimentos, administração, voto, distribuição de resultados, aportes, saída e extinção do gravame. O art. 1.394 do CC não atribui automaticamente todo voto societário ao usufrutuário. Para ações, aplique o art. 114 da LSA: disciplina no ato constitutivo do usufruto ou prévio acordo entre proprietário e usufrutuário. Para quotas, compatibilize os instrumentos com o contrato e o regime societário aplicável.
Se houver restrições à circulação, incomunicabilidade ou impenhorabilidade, motive a necessidade, delimite alcance, duração, rendimentos e efeitos perante terceiros. Distinga restrições testamentárias sobre a legítima, sujeitas à justa causa do art. 1.848, das liberalidades tratadas no art. 1.911; não transponha automaticamente a mesma exigência a toda doação. Não prometa proteção absoluta contra credores ou efeitos invariáveis entre regimes de bens. A reversão do art. 547 depende de o doador sobreviver ao donatário e não pode ser estipulada em favor de terceiro.
Separe preferência, primeira oferta, venda conjunta e venda forçada, com gatilhos, preço, avaliação e salvaguardas próprios. Preveja administração, quóruns, impasses, informação, entrada de familiares, morte, incapacidade, retirada e apuração de haveres. Diferencie protocolo familiar e obrigações societárias oponíveis; examine eficácia, arquivamento e execução do acordo conforme o tipo societário, inclusive art. 118 da LSA quando aplicável. Cláusulas de mediação ou não concorrência devem ter alcance e efeitos justificados, sem afastar medidas urgentes ou direitos indisponíveis.

MATRIZ TRIBUTÁRIA POR ETAPA
Separe contribuinte, fato gerador, base, momento, competência, fundamento, documentos e obrigação acessória de cada operação. Compare custos imediatos, manutenção e alienação futura, com premissas e memória de cálculo; não equipare diferimento a isenção.
1. Integralização por pessoa física: o art. 23 da Lei 9.249/1995 permite transferir bens e direitos pelo valor da declaração ou de mercado, com os efeitos fiscais previstos nos seus parágrafos. Não apresente essa regra como opção geral de IRPJ/CSLL da sociedade ou de qualquer pessoa jurídica. Confronte custo fiscal, eventual ganho de capital e efeitos posteriores, com validação contábil dos dados.
2. ITBI: identifique a operação real. Na integralização de imóveis em realização de capital, considere a decisão de mérito do STF no Tema 1.348, de outubro de 2026: a atividade preponderante imobiliária, por si, não afasta essa imunidade. Conjugue com o Tema 796, que limita a imunidade ao capital efetivamente integralizado, e com a possibilidade de comprovação de simulação ou fraude. Confira o estado processual e o alcance do julgamento na data do trabalho. Não estenda essa solução automaticamente a compra de imóveis, doação, cisão, fusão, incorporação ou extinção de sociedade; qualifique separadamente cada hipótese do art. 156, § 2º, I, da CF e o procedimento municipal pertinente.
3. ITCMD: identifique o ente competente para imóveis e para quotas/ações, sem usar apenas o domicílio dos herdeiros. A CF, art. 155, § 1º, VI, impõe progressividade. Considere as normas gerais vigentes da LC 227/2026, em especial arts. 148 a 159 e 182, a lei do ente competente e os limites temporais de sua aplicação, inclusive anterioridades quando exigíveis. Distinga doação de participações, instituição/extinção de usufruto e transmissão causa mortis; não suponha idêntico tratamento de todos os eventos. Para quotas não negociadas em mercado ativo, examine a metodologia tecnicamente adequada e o piso de avaliação do art. 154, II; o valor nominal das quotas, o custo no IRPF e o patrimônio líquido contábil não substituem automaticamente a base do ITCMD. Nas doações sucessivas, observe agregação e recálculo do art. 155 e o período da lei estadual/distrital. Não recomende fracionamento anual como benefício certo nem use uma faixa nacional única de isenção ou alíquota.

ENTREGA E IMPLEMENTAÇÃO
Entregue: diagnóstico e mapa de titularidade; quadro comparativo das alternativas com motivo da recomendação; organograma societário antes/depois; matriz tributária com cenários e fontes; minutas de cláusulas compatíveis entre si; lista documental e cronograma com responsáveis, dependências, custos e condições para avançar. Ordene avaliação, consentimentos, constituição/alterações, integralização, registros dos ativos, doações e atualizações fiscais conforme a operação concreta. Ativos ou pessoas no exterior exigem identificar as obrigações efetivamente incidentes, não uma comunicação automática ao Banco Central em qualquer caso.
Ao concluir, discrimine o que está pronto para revisão profissional e o que depende de avaliação, documento, norma local ou definição familiar. Use fontes primárias atuais para as teses determinantes, com data e recorte; não apresente a minuta como ato já assinado, registrado ou fiscalmente homologado.

INPUT DO USUÁRIO: [família e capacidade; regimes de bens; doadores e beneficiários; domicílios e residência fiscal; ativos, titularidade, valores e ônus; empresas e contratos; doações/testamentos; renda necessária; objetivos e prazo]

## Dicas

• Antes de calcular economia, identifique quem transfere o quê: a opção do art. 23 da Lei 9.249/1995 é de pessoa física que integraliza bens, e não uma dispensa geral de IRPJ/CSLL da holding.
• Não repita a antiga exclusão automática por atividade imobiliária na integralização: confronte o mérito do Tema 1.348 com o limite do Tema 796, o capital efetivo e a documentação da operação. Outras reorganizações exigem análise própria.
• Doar quotas pelo valor nominal não define a base do ITCMD. Confira a avaliação exigida pela LC 227/2026 e pela lei do ente competente; doações sucessivas podem ser agregadas, ainda que ocorram em anos diferentes, conforme o período legal aplicável.
• Especifique voto e rendimentos no usufruto e alinhe doação, contrato/estatuto e acordo. Usufruto, incomunicabilidade e protocolo familiar não resolvem sozinhos a sucessão do controle ou a oposição de terceiros.
• Restrição testamentária sobre a legítima e restrição em doação não têm fundamentos idênticos. Preserve a subsistência do doador, apure a parte disponível, examine colação e não prometa blindagem contra dívidas.
• Compare também o cenário sem holding e os custos futuros de manutenção, venda e saída de familiares. Só avance para assinatura e registro após fechar as premissas familiares, patrimoniais, contábeis e tributárias decisivas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
