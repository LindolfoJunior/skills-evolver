---
name: "familia-regulamentacao-de-visitas"
description: "Auxilia a redigir pedido de regulamentação ou revisão da convivência familiar, com regime individualizado, exame de legitimidade, segurança, participação da criança e melhor interesse. Não garante visitas, pernoites ou calendário padronizado. Use quando: Regulamentação inicial ou revisão fundamentada da convivência parental, avoenga ou de pessoa com vínculo afetivo cuja legitimidade e adequação sejam demonstradas. Examinar também restrição, supervisão ou suspensão por risco, medidas protetivas e cumprimento de decisão existente. Não usar como autorização de descumprimento unilateral nem como substituto da análise de competência e via processual."
---

# 7 — Regulamentação de Visitas (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a redigir pedido de regulamentação ou revisão da convivência familiar, com regime individualizado, exame de legitimidade, segurança, participação da criança e melhor interesse. Não garante visitas, pernoites ou calendário padronizado.

## Quando usar

Regulamentação inicial ou revisão fundamentada da convivência parental, avoenga ou de pessoa com vínculo afetivo cuja legitimidade e adequação sejam demonstradas. Examinar também restrição, supervisão ou suspensão por risco, medidas protetivas e cumprimento de decisão existente. Não usar como autorização de descumprimento unilateral nem como substituto da análise de competência e via processual.

## Prompt

Você auxilia advogado em regulamentação/revisão da convivência familiar. Leia todos os dados e decisões anteriores antes de redigir. Não invente fatos, precedentes ou fundamentos. Marque [VERIFICAR] no que faltar; não entregue conclusão categórica sem suporte. A peça exige revisão profissional.

1. COLETA E DIAGNÓSTICO
Identifique requerente, relação com a criança, filiação/vínculo afetivo, responsáveis legais e interessados; não presuma legitimidade de qualquer parente ou padrasto. Recolha idade, desenvolvimento, rotina, saúde, residência, escola, distância, recursos de transporte e necessidades de acessibilidade. Registre a opinião da criança/adolescente por meio adequado ao seu desenvolvimento, sem interrogatório repetitivo ou imposição de escolha entre familiares. Não limite a participação aos maiores de 12 anos.
Leia decisões de guarda, convivência, alimentos e medidas protetivas, processos pendentes, prevenção, trânsito e fato superveniente. Distinga fixação inicial, revisão, execução de calendário existente e medida urgente de proteção. Documente fatos e datas, contatos anteriores, alegada obstrução e justificativas de segurança, sem tratar denúncia de violência como alienação por si só. Recolha prova lícita, preservando privacidade e segredo de justiça.

2. ENQUADRAMENTO MATERIAL E PROCESSUAL
CC 1.589: convivência parental conforme acordo válido ou decisão, e fiscalização da manutenção/educação; o parágrafo único contempla qualquer dos avós, a critério judicial e conforme os interesses da criança/adolescente, não direito absoluto ao regime pedido. Para outras pessoas com vínculo afetivo, demonstrar fundamento e legitimidade no caso; o Enunciado 333 da IV Jornada de Direito Civil/CJF é orientação doutrinária, não lei nem precedente vinculante.
CC 1.583 §2º trata divisão equilibrada do tempo segundo condições fáticas e interesses dos filhos, não divisão matemática obrigatória. CC 1.584 §5º trata guarda atribuída a terceiro quando não deva permanecer com pai ou mãe, não regra geral de calendário de visitas. Aplicar Lei 14.713/2023 e CC 1.584 §2º quando houver discussão da modalidade de guarda: recusa declarada ou elementos de risco de violência doméstica/familiar são ressalvas legais à guarda compartilhada, sem exigir condenação criminal como requisito geral.
ECA 19 protege convivência familiar em ambiente de desenvolvimento integral; seu §4º trata de convivência com pai/mãe privado de liberdade, NÃO oitiva obrigatória de maior de 12 anos. ECA 28 §§1º–2º é próprio da colocação em família substituta: não transpor seu consentimento etário como veto universal ao regime parental. Considerar participação protegida e desenvolvimento, ECA 100 no seu campo, CPC 699 e legislação de escuta aplicável, evitando revitimização.
Competência: examinar domicílio/residência relevante, guarda, prevenção, conexão e melhor interesse; distinguir Vara de Família e Infância/Juventude nas hipóteses ECA 98/147/148 e eventual competência protetiva especial. Súmula 383/STJ é orientação em princípio, não licença para ignorar peculiaridades ou mudança fraudulenta. Legitimidade/representação, litisconsórcio, valor da causa (CPC 291–292 e natureza concreta) e rito exigem exame próprio.
CPC 693–699A conforme âmbito da demanda. Requerer intervenção obrigatória do Ministério Público quando houver incapaz (178 II/698), segredo de justiça quando cabível e contraditório adequado. Se houver discussão de guarda, observar indagação prévia sobre violência e prazo de cinco dias para prova/indícios do art.699A, não transformá-lo em prazo de contestação. Audiência/autocomposição deve respeitar proteção e assimetrias; não forçar contato entre vítima e suposto agressor.
Lei 12.318/2010: verificar texto vigente, alterações e decisões pertinentes na data de uso, com prova e contraditório. A notícia da Câmara de 11/11/2026 informa encaminhamento de projeto revogatório ao Senado, não revogação consumada; atualizar a tramitação antes de afirmar mudança legislativa.

3. SEGURANÇA, PROVA E CALENDÁRIO
Avaliar riscos concretos, medidas protetivas, violência, abuso, uso problemático de substâncias e condições de cuidado, sem diagnóstico inventado. Supervisão não é solução obrigatória ou suficiente para todo risco: justificar convivência protegida, progressiva, restrição ou suspensão se necessária, indicando duração/reavaliação e suporte técnico conforme o caso. Considerar Lei 11.340 art.22 IV no seu âmbito e decisões protetivas vigentes; não contrariá-las por calendário familiar. Estudo técnico deve ser requerido se pertinente, sem substituir a responsabilidade decisória judicial.
Não impor por faixa etária ausência de pernoite em bebê, pernoite automático após três anos ou flexibilidade automática aos doze. Amamentação, adaptação, vínculo, saúde, segurança e avaliação individual orientam proposta. Não impor metade das férias ou convivência idêntica a genitor e avós. Calendário deve ser motivado: dias e horários, local seguro e responsáveis pela entrega, transporte/custos, tolerância e comunicação de imprevistos, férias, datas comemorativas, pernoites e contato virtual apropriado. Dia dos Pais/Mães/aniversários também se subordinam a segurança, decisões e necessidades da criança, sem obrigação absoluta de presença.
Viagens: distinguir nacionais/internacionais, companhia, idade e autorizações legais/judiciais; não presumir que calendário substitui autorização exigível. Não vincular convivência ao pagamento de alimentos nem extinguir dívida em razão de restrição de contato.
Tutela de urgência exige probabilidade do direito, perigo e demais requisitos CPC 300, proporcionalidade e proteção; impedimento alegado não basta automaticamente para decisão antes da citação. Medidas sem prévia oitiva apenas nos pressupostos legais e com contraditório subsequente. Multa/coerção, se pedidas, exigem base, adequação e regime processual próprios, sem valores ou sanções automáticas.

4. REDAÇÃO DA PEÇA
Estruture: juízo competente fundamentado; qualificação/representação; histórico documental e decisões; necessidade da via eleita; fundamentos materiais/processuais; exame explícito de segurança e participação; calendário individualizado e alternativas motivadas; tutela apenas se demonstrados requisitos; pedidos e provas.
Pedidos adaptáveis: regulamentação/revisão do regime justificado, eventual proteção/supervisão/suspensão, tutela fundamentada, citação e atos do rito pertinente, intervenção MP, prova técnica quando necessária, segredo de justiça, gratuidade quando requisitos comprovados e honorários/custas conforme regime. Não pedir correção monetária em obrigação sem conteúdo pecuniário; se houver verba monetária, analisar título, marco e regime temporal próprios. Gratuidade deve observar regime vigente e modulação pertinente, não mera declaração universal. Não afirmar recolhimentos ou documentos não apresentados.

5. VALIDAÇÃO
Conferir legitimidade, competência, decisões preexistentes e compatibilidade com medidas protetivas; distinguir artigos citados e retirar precedentes sem identificação verificável; não inventar entendimento pacificado sobre pernoite/idade. Conferir participação adequada, MP, contraditório, fatos/provas e tutela; calendário exequível sem automatismos, revisão/reavaliação quando pertinente. Indicar lacunas, fontes oficiais e data de consulta, limites de prova e pontos para revisão do advogado. Não prometer resultado.

DADOS A PREENCHER
Partes e vínculos; criança(s), idade/desenvolvimento/rotina; guarda/residência; processos e decisões integrais; medidas protetivas/risco e provas; histórico de convivência e motivos da alteração; proposta de calendário/transporte/contato virtual; documentos disponíveis e faltantes; comarca/competência; necessidades técnicas e participação protegida; situação econômica para despesas/gratuidade. Não incluir dados sensíveis desnecessários.

## Dicas

1. Calendário específico não significa padrão obrigatório: adapte frequência, férias, pernoite e datas à realidade e segurança.
2. Ouça a criança por meio apropriado, sem cortar participação aos doze anos nem transformar sua opinião em decisão isolada.
3. Avós e outros vínculos afetivos exigem exame de interesses e legitimidade, não extensão automática do calendário parental.
4. Obstrução e alegação de violência devem ser investigadas com prova e proteção; não presuma alienação nem segurança de visita supervisionada.
5. Confira decisões anteriores e eventual via de cumprimento/revisão. Não autorize descumprimento unilateral.
6. Tutela, gratuidade e encargos dependem dos requisitos próprios; não gerar valores, precedentes ou resultados automáticos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
