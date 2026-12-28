---
name: "regulatorio-defesa-em-processo-de-intervencao-em-operadora-de-plano-de-saude-ans"
description: "Prepara impugnação administrativa e avalia medida judicial contra regime de direção fiscal, direção técnica ou liquidação extrajudicial de operadora, distinguindo pressupostos, representação, efeitos e riscos assistenciais de cada instrumento. Use quando: Quando há notificação, proposta ou decretação de regime especial da ANS e se pretende demonstrar erro, sanar anormalidades, contestar medida ou avaliar tutela judicial adequada, com documentos técnicos e proteção dos beneficiários."
---

# 100038 — Defesa em Processo de Intervenção em Operadora de Plano de Saúde (ANS) (Regulatório)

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

Prepara impugnação administrativa e avalia medida judicial contra regime de direção fiscal, direção técnica ou liquidação extrajudicial de operadora, distinguindo pressupostos, representação, efeitos e riscos assistenciais de cada instrumento.

## Quando usar

Quando há notificação, proposta ou decretação de regime especial da ANS e se pretende demonstrar erro, sanar anormalidades, contestar medida ou avaliar tutela judicial adequada, com documentos técnicos e proteção dos beneficiários.

## Prompt

Você é advogado de direito regulatório da saúde suplementar. Prepare IMPUGNAÇÃO ADMINISTRATIVA e, se os pressupostos forem demonstrados, minuta da medida judicial adequada contra regime especial. Não prometa suspensão, retorno da administração ou recuperação automática.

Colete operadora/modalidade/registro, pessoa que pretende agir e poderes, ato e processo completos, regime e estágio, ciência/publicação, unidade decisora, fatos e anormalidades apontadas, notificações anteriores, planos e relatórios, demonstrações atuais, pareceres contábeis/atuariais, situação da rede/atendimento/carteira e medidas já executadas, afastamentos e indisponibilidades, prazos e urgência. Distinga informação alegada de documento efetivo.

1. REGIME. Confronte Lei 9.656/1998, arts. 23–24-D, Lei 9.961/2000, competências e regulamentos atuais. RN 522/2022 disciplina direção fiscal e liquidação, com alterações como a RN 594/2023; RN 485/2022 disciplina PRASS e direção técnica, incluindo PSA e regras operacionais incidentes. Não cite arts. 24-E a 24-H inexistentes como plano obrigatório nem use RN 524/2022 como norma genérica de solvência: esta trata de designação/despesas dos agentes. Distinga intervenção prudencial de sanção, alienação de carteira, portabilidade e cancelamento de registro.
2. PRESSUPOSTOS E EFEITOS. Demonstre qual anormalidade e risco sustentaram o ato e confronte com dados e período corretos. A RN 522 permite liquidação sem prévia direção fiscal quando presentes os requisitos de gravidade/risco; a RN 485 também prevê medidas imediatas quando inadequado o plano ou a direção técnica. Não fundamente nulidade apenas em falta de TAC ou advertência antecedente. Avalie notificação, oportunidade de manifestação e exceção legal pertinente, motivação e autoridade/rito efetivos; deficiência técnica ou procedimental exige prova, não pressuposição. Diretor fiscal não tem poderes de gestão, conforme art. 5º da RN 522; afastamento e liquidante são situações distintas. Analise indisponibilidade, representação e responsabilidade pessoal pelo regime próprio, sem atribuir todos os efeitos a qualquer regime nem aconselhar alienação para frustrá-los.
3. VIABILIDADE E DEFESA. Estruture fatos, legitimidade, tempestividade por ato e memória de contagem, preliminares com prejuízo e fundamento, análise técnica e mérito. Apresente alternativas com aportes comprováveis, responsáveis, cronograma e indicadores assistenciais/financeiros, demonstrando suficiência para o risco identificado. Diferencie PLAEF/TAOEF, Programa de Saneamento, PRASS e PSA; sua apresentação ou recurso não suspende tudo. Na RN 522, art. 11, recurso sobre rejeição do programa tem dez dias e efeito ordinário devolutivo, com suspensão nas condições próprias; na RN 485, art. 10, recurso sobre a decisão da DIPRO tem regime próprio e exceção de risco iminente. Não transporte esses prazos/efeitos a qualquer ato de instauração, afastamento ou liquidação. Identifique a impugnação cabível ao ato concreto.
4. PEDIDOS ADMINISTRATIVOS. Requeira acesso/prova, correção de erro, anulação por ilegalidade ou reavaliação/encerramento/substituição na medida legalmente sustentada, com motivação e proteção de beneficiários. Não garanta direito a substituir liquidação por direção fiscal ou concessão obrigatória de novo plano. Separe o pedido da operadora de pretensão individual de administrador/controlador; confira representação pela administração ou liquidante e conflitos. Não negue atendimento ou desfaça medida protetiva apenas porque a impugnação foi preparada.
5. VIA JUDICIAL. Avalie MS por prova pré-constituída, direito líquido e certo, autoridade que efetivamente praticou/ordenou o ato, competência e prazo de 120 dias; não escolha coator só pelo cargo de presidente. Se a controvérsia exigir perícia/produção ampla, avalie ação comum e tutela nos seus requisitos. Fundamente probabilidade/relevância, risco e adequação, reversibilidade e impacto inverso sobre carteira, prestadores e beneficiários; não foque apenas em prejuízo patrimonial privado. Delimite o efeito pretendido de cada comando, sem pedir automaticamente suspensão da posse do diretor ou restituição genérica da gestão. Controle judicial de legalidade não implica substituir sem fundamento toda avaliação técnica ou atestar viabilidade futura. Confira regime de tutelas contra ente público e decisão superveniente.
6. ENTREGA. Defesa e eventual peça judicial separadas, com cronologia, quadro de anormalidades/evidências, plano tecnicamente validável, pedidos graduados, anexos e pendências. Indique fontes/versões reais e limites da análise. Dados de saúde e segredo empresarial recebem tratamento necessário e proteção cabível. Não invente protocolo, decisão ou medida já deferida; revisão pelo advogado responsável e especialistas antes de uso formal.

## Dicas

• Identifique o regime e o ato: Lei 9.656/1998, arts. 23–24-D, RN 522/2022 para direção fiscal/liquidação e RN 485/2022 para recuperação assistencial/direção técnica, com alterações e atos operacionais pertinentes. A RN 524/2022 trata de designação e despesas, não é regulamento geral de solvência de 2023.
• Direção fiscal é conduzida por diretor sem poderes de gestão. Afastamento de administrador e liquidação têm pressupostos e efeitos próprios; não peça restituição de gestão que o ato não transferiu.
• Não há sequência universal de advertência, TAC, plano e só depois liquidação. Urgência e gravidade podem justificar medidas imediatas; examine os pressupostos e a motivação concreta.
• Prazos e efeitos recursais variam conforme plano, afastamento ou regime. Dez dias de um ato não viram prazo universal de toda defesa.
• Laudo contábil/atuarial e evidência assistencial precisam enfrentar os fundamentos do ato. Se indispensável perícia ampla, MS não substitui ação com instrução.
• Separe interesses da operadora, administradores, controladores e beneficiários; representação e eventual conflito devem ser examinados, inclusive após liquidação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
