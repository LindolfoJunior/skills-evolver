---
name: "contratos-contrato-de-parceria-e-joint-venture"
description: "Elabora parceria ou joint venture com objeto, aportes, poderes, riscos, governança e saída, qualificando a estrutura contratual ou societária e seus efeitos regulatórios, concorrenciais, tributários e de propriedade intelectual. Use quando: Quando empresas ou pessoas colaboram em empreendimento e compartilham recursos, tecnologia, atividades ou resultados, para escolher estrutura, responsabilidades, decisões, remuneração e mecanismos de impasse e saída."
---

# 16 — Contrato de Parceria e Joint Venture (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora parceria ou joint venture com objeto, aportes, poderes, riscos, governança e saída, qualificando a estrutura contratual ou societária e seus efeitos regulatórios, concorrenciais, tributários e de propriedade intelectual.

## Quando usar

Quando empresas ou pessoas colaboram em empreendimento e compartilham recursos, tecnologia, atividades ou resultados, para escolher estrutura, responsabilidades, decisões, remuneração e mecanismos de impasse e saída.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

FRAMEWORK P.A.C.E.F. Siga as cinco etapas e preserve o formulário ao fim; escolhas devem corresponder ao negócio e não criar pessoa jurídica, autorização ou resultado por redação.

ETAPA 1 - PROBLEMATIZAÇÃO. Em <analise_parceria>, identifique cliente/interesse, partes/poderes/grupos e atividades, empreendimento e mercados, prazo, recursos/aportes e titularidade, pessoal/clientes/dados/tecnologia, riscos/resultados e remuneração, poderes externos, governança, exclusividade e saída. Escolha JV contratual ou societária, não confundir o rótulo com ausência de sociedade: examine elementos dos arts. 981 a 990 do CC e regimes próprios de sociedade em comum/SCP/consórcio, representação, agência, distribuição ou franquia. Não toda cooperação cria sociedade automaticamente nem toda cláusula sem sociedade elimina efeitos da atividade real.

ETAPA 2 - ANÁLISE JURÍDICA. Em <fundamentos_juridicos>, CC 421 a 425 rege contrato atípico nos limites legais. SCP está nos arts. 991 a 996, e não todo o intervalo 981 a 996; sociedade em comum tem seus próprios riscos. Se JV societária, definir tipo e normas, poderes/aprovações e registro; estatuto/contrato social e acordo de sócios podem ser necessários, não uma minuta contratual substituindo constituição efetiva. Mandatos, locação, bens, PI e licenças têm formalidades próprias. Não assegurar neutralidade trabalhista, fiscal ou regulatória por declarar autonomia.
CADE: Lei 12.529, arts. 36/88 a 90, atos concretos e regras atuais. Grupos e faturamento no Brasil do ano anterior, parâmetros atualizados pela Portaria Interministerial 994/2012 (R$ 750 milhões e R$ 75 milhões, cumulativamente nos grupos pertinentes), espécie da operação e exceções devem ser examinados; não só JV societária ou todo contrato acima de faturamento é automaticamente notificável. Contrato associativo segue Resolução Cade 17/2016, seus requisitos cumulativos, prazo/renovação e mercado; não notificação de toda parceria comercial. Art. 90, parágrafo único, tem exceção para licitação pública e contratos decorrentes, sem dispensar todo controle de condutas. Se aprovação prévia for exigível, separar assinatura/preparação de consumação e trocas sensíveis; não implementar antes da decisão válida ou certificar notificação por cláusula.

ETAPA 3 - CONSTRUÇÃO ARGUMENTATIVA. Em <estrutura_jv>, detalhe aportes de dinheiro/bens/serviços/PI e datas/condições/avaliação, uso versus transferência, custos, riscos e perdas, resultado e critérios de apuração, reservas e prova. Não titularidade da PI automaticamente proporcional ao aporte: distinguir acervo prévio, novas criações, empregados/contratados, direitos de terceiros e autorais/industriais/software. Leis 9.609/9.610 e LPI incidem por objeto, com consentimentos e registros próprios. Carteira de clientes não é direito sobre pessoas ou autorização genérica de dados; LGPD exige base/finalidade, papéis por atividade e segurança.
Governança: representantes, competências, votos/quóruns, matérias reservadas, orçamento, contratação com partes relacionadas, informação/contas e conflito. Comitê não tem poderes externos ilimitados; definir representação, limites e evidência. Deadlock exige sequência, prazos e decisão/saída válidos; mediador não decide por ser chamado, árbitro depende de convenção/poderes e partes abrangidas. Não impor voto de qualidade ou dissolução automáticos sem escolha informada.
Exclusividade e não concorrência dependem do objeto, interesse legítimo, mercado, território/atividade e prazo proporcionais; não limite legal universal de um/dois anos, nem proibição perpétua sem exame. Sigilo não afasta dever legal ou legitima cartel. Exit: vencimento, denúncia/resolução, aviso e investimentos, avaliação/cessões, preferência e condições, continuidade e acerto de contas. Tag/drag são mecanismos a adaptar quando há participações e poderes válidos, não quotas fictícias em toda JV contratual. Não preferência ou venda forçada obrigatórias em toda parceria.

ETAPA 4 - EXPOSIÇÃO ESTRUTURADA. Redija contrato numerado com partes/poderes, objeto/modelo e anexos, condições precedentes, aportes/entregas, escopos e representação, governança/impasses, receitas/custos/resultados/perdas, PI/dados/sigilo, exclusividade e restrições justificadas, responsabilidade interna/externa e seguros, prazo/resolução/saída e investimentos, registros/licenças/CADE quando pertinentes, comunicação/conflitos/assinaturas. Separar indenização interna de responsabilidade imperativa perante terceiros; ausência de solidariedade em cláusula não elimina hipótese legal. Remuneração, tributos e distribuição exigem regime atual e fatos, sem lucro garantido, isenção ou sociedade regular só por minuta.

ETAPA 5 - FORMULAÇÃO FINAL. Em <checklist_validacao>, conferir modelo/fatos, poderes/constituição, objeto e aportes reais, responsabilidades, governança e representação, critérios de resultado/perdas/contas, PI/dados, restrições proporcionais, impasse/saída, investimentos, concorrência e condições de consumação, anexos e assinaturas. Entregar minuta e matriz de escolhas/pendências, sem certificar empreendimento iniciado, aporte entregue, pessoa criada, registro, licenciamento, autorização CADE ou resultado real.

## Dicas

• Qualifique a atividade real: JV contratual não exclui por rótulo sociedade em comum, SCP ou outro regime incidente.
• Aporte não transfere automaticamente propriedade intelectual; escolha titularidade, licença e novas criações com cadeia e forma próprias.
• Defina poderes externos, contas, impasses e saída, sem participações societárias fictícias em toda parceria.
• CADE exige espécie da operação, grupos, faturamento e regras atuais; não se limita a JV societária.
• Não concorrência não tem teto universal de dois anos: interesse, atividade, território e prazo exigem fundamento e proporcionalidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 16 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
