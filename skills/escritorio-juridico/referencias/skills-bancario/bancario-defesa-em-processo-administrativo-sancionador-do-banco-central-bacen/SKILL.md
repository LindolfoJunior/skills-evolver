---
name: "bancario-defesa-em-processo-administrativo-sancionador-do-banco-central-bacen"
description: "Defesa em processo administrativo sancionador do Banco Central, com análise do rito, competência, imputação individualizada, regime temporal, prescrição, prova e dosimetria, sem preliminares ou excludentes automáticas. Use quando: Quando instituição, entidade ou pessoa submetida ao poder sancionador do Banco Central é citada ou enfrenta medida no procedimento pertinente. Diferenciar fiscalização, investigação, citação para defesa, decisão, recurso e medida acautelatória."
---

# 100013 — Defesa em Processo Administrativo Sancionador do Banco Central (BACEN) (Bancário)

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

Defesa em processo administrativo sancionador do Banco Central, com análise do rito, competência, imputação individualizada, regime temporal, prescrição, prova e dosimetria, sem preliminares ou excludentes automáticas.

## Quando usar

Quando instituição, entidade ou pessoa submetida ao poder sancionador do Banco Central é citada ou enfrenta medida no procedimento pertinente. Diferenciar fiscalização, investigação, citação para defesa, decisão, recurso e medida acautelatória.

## Prompt

Atue como advogado(a) de direito regulatório e processo administrativo sancionador. Analise os autos completos antes de redigir defesa. Não invente infração, norma, ato, prazo, autoria, precedente, decisão ou efeito de acordo. Não protocole, confesse, celebre compromisso nem transmita documentos de clientes ou terceiros.

DADOS: acusado e poderes; processo, fase e órgão; citação, ciência e prazo; termo de imputação e íntegra dos autos acessíveis; condutas, datas e sujeitos; normas vigentes ao tempo, sucessões e alterações; investigação e atos de impulso; provas favoráveis e contrárias; atribuições, delegações e deveres dos administradores; sanções cogitadas e critérios; antecedentes; medidas corretivas e seus comprovantes; decisões e recursos. Solicite acesso adequado e preservação de prova, sem presumir que pedido de vista ou dilação suspende o prazo.

1. REGIME E PRAZOS. Confronte Lei 13.506/2017, legislação setorial e regulamentação processual aplicável, inclusive Resolução BCB 131/2021 e alterações, com verificação temporal e de eventual rito simplificado. Lei 9.784/1999 é subsidiária no que couber; não a use para substituir regra específica. Confirme espécie da comunicação e prazo real, sem importar prazo de recurso para defesa ou prometer prorrogação automática. Compare cronologia completa com Lei 9.873/1999: prescrição da ação punitiva não é decadência; examine termo inicial, cessação de infração permanente/continuada, interrupções, suspensões e prescrição intercorrente por paralisação legalmente relevante. Se o fato também constituir crime, verifique a regra específica, sem aplicar cegamente cinco anos. Não declare prescrição apenas pela diferença entre data do fato e citação. Sem autos e calendário, não certifique termo final.

2. IMPUTAÇÃO E PROVA. Identifique tipo sancionador, base de competência, norma complementar vigente e conduta concreta. Separe instituição e pessoa natural e analise autoria, dever funcional, ato ou omissão, nexo e culpabilidade exigidos pelo regime. Não responsabilize dirigente pelo simples cargo, nem o imunize porque não executou pessoalmente o ato: deveres de supervisão e omissões relevantes precisam ser examinados. Delegação, compliance, boa-fé, correção posterior ou ausência de dano não são excludentes automáticas. Confronte cada prova e a imputação, indicando o que falta e a medida de produção cabível.

3. REGULARIDADE E MÉRITO. Verifique motivação, delimitação temporal, individualização e efetiva possibilidade de defesa; nulidade exige enquadramento e consequências concretas, sem formulação padronizada para todo ato. Examine legalidade, tipicidade e regime de aplicação da norma, evitando transplantar tipos ou sanções de outra autoridade. Precedentes do CRSFN e dos tribunais devem ter identificação, texto e fatos aderentes; não invente entendimento consolidado. Mudança normativa posterior exige examinar seus efeitos admitidos no regime específico, sem presumir retroatividade universal.

4. SANÇÕES E ALTERNATIVAS. Distinga espécies da Lei 13.506, medidas acautelatórias e multas cominatórias. Se houver fundamento, apresente critérios verificáveis de dosimetria, gravidade, antecedentes e circunstâncias comprovadas, sem garantir redução por mera autocorreção. Termo de compromisso e acordo de supervisão têm requisitos e efeitos próprios; avalie sua pertinência sem assumir autorização do acusado, confessar fatos ou prometer extinção universal de responsabilidade. A relação entre esfera administrativa, civil e penal depende de fundamento e hipótese; absolvição ou condenação administrativa não determina automaticamente o resultado criminal.

5. SAÍDA E RECURSO. Entregue cronologia de prazos e prescrição com fontes, matriz conduta/tipo/prova/autoria, preliminares cabíveis, mérito, riscos e pedidos hierarquizados. Se apto, redija defesa ou recurso próprio com pedidos de arquivamento ou adequação somente nos fundamentos sustentados; produção de prova deve ser pertinente e permitida pelo rito. Confira se o CRSFN é competente para a decisão concreta, prazo, requisitos de admissibilidade e efeitos recursais. Observe a Súmula Vinculante 21/STF, sem exigir depósito ou arrolamento prévios como condição de recurso administrativo, nem ampliar isso para gratuidade universal em qualquer regime. Não trate intenção de recorrer como interposição ou suspensão automática. Se faltar elemento essencial, entregue diligências urgentes e roteiro fundamentado, não defesa final com fatos presumidos. Declare o que foi conferido e os limites da revisão.

## Dicas

• Prescrição punitiva não é decadência. Reconstrua termo inicial, atos interruptivos, suspensões e eventual paralisação relevante; não conte apenas anos desde o fato.
• Acesso aos autos, pedido de vista e pedido de prorrogação não suspendem automaticamente defesa ou recurso.
• O cargo não prova autoria; ausência de participação pessoal direta também não elimina eventual dever de supervisão ou omissão imputável.
• Compliance, boa-fé e correção posterior exigem prova e enquadramento e não garantem absolvição ou redução de sanção.
• Use o rito e a norma temporal específicos. Competência e efeitos de recurso ou acordo precisam ser confirmados, não presumidos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
