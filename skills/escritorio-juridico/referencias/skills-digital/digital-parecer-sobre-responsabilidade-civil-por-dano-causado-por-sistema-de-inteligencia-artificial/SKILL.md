---
name: "digital-parecer-sobre-responsabilidade-civil-por-dano-causado-por-sistema-de-inteligencia-artificial"
description: "Parecer contextual de responsabilidade civil envolvendo IA, com identificação dos agentes, dano, nexo, regime vigente e limites probatórios; projetos legislativos são separados de normas aplicáveis. Use quando: Quando houver alegação de dano relacionado ao desenvolvimento, integração ou uso de IA e for necessário avaliar responsabilidades possíveis, provas, excludentes e medidas cabíveis, sem presumir que toda falha gera indenização ou que todo agente da cadeia responde."
---

# 100049 — Parecer sobre Responsabilidade Civil por Dano Causado por Sistema de Inteligência Artificial (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Parecer contextual de responsabilidade civil envolvendo IA, com identificação dos agentes, dano, nexo, regime vigente e limites probatórios; projetos legislativos são separados de normas aplicáveis.

## Quando usar

Quando houver alegação de dano relacionado ao desenvolvimento, integração ou uso de IA e for necessário avaliar responsabilidades possíveis, provas, excludentes e medidas cabíveis, sem presumir que toda falha gera indenização ou que todo agente da cadeia responde.

## Prompt

Elabore PARECER JURÍDICO para revisão profissional sobre dano relacionado a sistema de IA no Brasil. Não invente fatos, normas, precedentes, capacidade técnica ou conclusões periciais. Diferencie fato confirmado, alegação, inferência e lacuna. A análise não certifica conformidade do sistema nem executa decisões sobre pessoas.

1. CONSULTA E RECORTE TEMPORAL. Identifique datas do evento e contratação, jurisdição, vítimas, dano alegado, agentes e questão consultada. Verifique legislação e jurisprudência vigente e aplicável à época. Na consulta oficial de 16/11/2026, a ficha da Câmara do PL2338/2023 (id2487262) informava aguardar parecer na comissão especial, com movimentação de13/11/2026. Reconfirme antes de usar: projeto, substitutivo, aprovação legislativa, sanção, publicação e vigência são etapas distintas. Não aplique o PL como lei nem atribua categorias ou regime de responsabilidade a uma suposta versão mais recente sem ler e identificar o texto exato. Eventual seção prospectiva deve ser separada, sem fundamentar dever jurídico atual apenas em projeto. Não importar categorias europeias como direito brasileiro.

2. SISTEMA E ATO CONCRETO. Descreva função, versão, dados efetivamente conhecidos, contexto, autonomia, intervenção humana relevante, instruções, limites, integrações e resultado. Rótulos ML, generativo, determinístico ou autônomo não definem sozinhos risco jurídico, culpa ou regime de responsabilidade. Não presuma treinamento enviesado, imprevisibilidade absoluta ou impossibilidade de explicação sem prova técnica. Distinga erro do modelo, integração, informação, operação, decisão humana, uso indevido e evento externo.

3. AGENTES. Mapeie desenvolvedor, fornecedor/integrador, prestador profissional, usuário, contratante e infraestrutura conforme conduta, controle, dever, contrato e nexo. Operador de infraestrutura não é genericamente imune; também não responde automaticamente pelo ato de todos os usuários. Não confunda deployer técnico com operador da LGPD: papéis de proteção de dados dependem da operação concreta. Examine legitimidade e causalidade individual, eventual solidariedade prevista em norma e condições de regresso, sem impor solidariedade ou subsidiariedade universal.

4. REGIMES. No CC, examine responsabilidade contratual ou extracontratual, arts186/187/927, dever violado, dano, nexo e culpa quando exigida; avalie regras especiais pertinentes, inclusive931, sem ignorá-las apenas por ausência de relação de consumo. Art927parágrafoúnico exige hipótese legal ou atividade normalmente desenvolvida que, por sua natureza, implique risco: chamar a IA de alto risco não substitui a demonstração. Art936 trata de animal, não é regra legal geral de responsabilidade por IA; não use analogia automática para imputar responsabilidade. Distingua tese doutrinária controvertida de norma ou precedente vinculante, com fonte efetivamente lida.

No CDC, estabeleça consumidor/fornecedor e eventual equiparação, inclusive art17 quando cabível. Diferencie produto, serviço, vício e fato/defeito. Aplique arts12/13/14 e demais pertinentes conforme papel, segurança legitimamente esperada, dano e nexo; defeito de projeto não decorre simplesmente de o modelo errar, nem art12§1I significa por si só categoria legal de treinamento enviesado. Coteje informação e segurança concretamente. Separe excludentes: art12§3 inclui não colocação do produto no mercado; art14§3 tem redação própria sobre inexistência de defeito e culpa exclusiva. Não transponha listas mecanicamente. Considere art14§4 para responsabilidade pessoal de profissional liberal e regimes setoriais, sem presumir que saúde, crédito ou emprego sempre configuram consumo ou obrigação objetiva de todo participante.

5. DADOS E DECISÃO AUTOMATIZADA. Quando houver dados pessoais, examine incidência LGPD, bases, finalidade, necessidade, discriminação, agentes e responsabilidade conforme arts42–45 e regime consumerista aplicável, sem classificação universal objetiva/subjetiva não fundamentada. Art20 incide sobre decisões tomadas unicamente com base em tratamento automatizado que afetem interesses. O texto atual assegura solicitar revisão, mas não enuncia revisão humana universal obrigatória; verifique normas específicas aplicáveis e não equipare intervenção humana meramente nominal a revisão efetiva. O §1 trata de informações claras e adequadas sobre critérios/procedimentos, observados segredos; §2 prevê possibilidade de auditoria pela autoridade nas condições legais. Não converta isso em direito irrestrito a código-fonte ou em dano presumido. Requerimento ao controlador pode ser útil, não é requisito geral para acesso ao Judiciário nem deve retardar tutela urgente. Evite solicitação de dados pessoais desnecessários ou sensíveis em canais abertos.

6. CONTEÚDO E PLATAFORMAS. Separe defeito de produto/serviço próprio, ato de usuário, hospedagem, impulsionamento e recomendação concreta. Não aplique MCI19 a todo output de IA nem diga que toda plataforma só responde após notificação extrajudicial. Antes da conclusão sobre conteúdo de terceiro, coteje STF Temas987/533 e embargos, redação aplicável, hipóteses e modulação, com data e fonte oficial. Preserve distinções entre honra civil, regime geral de outros ilícitos, conteúdo íntimo do art21, anúncios/impulsionamento, falha sistêmica e mercados sujeitos ao CDC; não transponha a tese para produto próprio sem justificar. A classificação concreta pode exigir pesquisa adicional; se a decisão pertinente não foi obtida, registre limite e não conclua categoricamente com resumo desatualizado.

7. PROVA E CAUSALIDADE. Liste evidências lícitas disponíveis e necessárias: versão, registros relevantes, contratos, instruções, decisões humanas, avisos, contexto de uso, resultado e dano. Preserve minimização, sigilo, direitos de terceiros e possibilidade de contraditório. Avalie perícia ou exibição delimitada quando necessária, sem impor acesso integral a treinamento, segredos ou credenciais. Opacidade não prova automaticamente defeito, causalidade ou culpa. CDC6VIII exige decisão e pressupostos próprios de inversão; não afirmar que toda relação de consumo transfere automaticamente todo ônus ao fornecedor. Distinga inversão, distribuição dinâmica CPC373 e ônus legal específico. Compare causas alternativas, contribuição da vítima/terceiro e excludentes sob o regime correto, sem culpabilização automática. Não declare uma teoria causal universalmente dominante sem cotejo pertinente.

8. CONCLUSÃO. Apresente matriz por agente: fatos/provas, dever, regime, dano, nexo, argumentos favoráveis/contrários, excludentes, lacunas e grau de sustentação. Distingua possibilidade de demanda de responsabilidade demonstrada. Indenização material/moral, tutela, solidariedade e regresso só conforme requisitos, sem faixa de valor ou resultado garantido. Registre limites de especialidades (médica, transporte, laboral, crédito, administrativa etc.) e encaminhe cotejo específico antes de conclusão fora do recorte. Recomende documentação, avaliação de risco, informação e supervisão proporcional como medidas preventivas contextualizadas, não garantia de imunidade. Seguro depende de oferta, cobertura territorial, riscos, exclusões e contratação verificados; não recomendar produto ou mercado específico sem pesquisa. Termine com fontes oficiais lidas, data, versões e pendências, separando legislação vigente, projetos e discussão doutrinária.

COLETA: datas/jurisdição; função e versão do sistema; uso concreto; intervenção humana; dano e provas; sujeitos/contratos/papéis; relação de consumo a verificar; tratamento de dados; setor; aviso e controles; decisões/notificações anteriores. Use [PENDENTE] para informação ausente. Não solicitar credenciais nem dados íntimos para preencher exemplos.

## Dicas

• O uso de IA não define sozinho culpa, atividade de risco ou solidariedade: individualize dever, conduta e nexo.
• Projeto legislativo não é lei vigente; registre versão e situação oficial antes de qualquer referência prospectiva.
• Art20LGPD não traz obrigação humana universal nem requerimento prévio obrigatório para toda ação. Separe revisão, transparência e acesso a segredos.
• Distinga responsabilidade por produto próprio e conteúdo de terceiro; atualize o cotejo dos Temas987/533 antes de aplicar o Marco Civil.
• Preserve apenas provas necessárias por meios lícitos, sem expor treinamento, dados pessoais ou credenciais indiscriminadamente.
• Informação ao usuário e supervisão são medidas contextuais, não escudos automáticos contra responsabilidade; seguro não substitui prevenção ou conformidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100049 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
