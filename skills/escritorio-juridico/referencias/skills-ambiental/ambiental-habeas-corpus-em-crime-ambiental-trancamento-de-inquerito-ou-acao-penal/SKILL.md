---
name: "ambiental-habeas-corpus-em-crime-ambiental-trancamento-de-inquerito-ou-acao-penal"
description: "Prepara exame de cabimento e minuta de habeas corpus para coação ilegal à liberdade de pessoa natural em investigação ou ação penal ambiental. Delimita hipóteses excepcionais de trancamento demonstráveis de plano, competência, prova pré-constituída e efeitos de decisões supervenientes. Use quando: - Pessoa natural sofre ou está ameaçada por coação ilegal vinculada a persecução criminal ambiental - Atipicidade evidente, causa extintiva comprovada ou falta manifesta de justa causa demonstráveis sem dilação probatória - Necessidade de distinguir habeas corpus, defesa ordinária, recurso e medida própria da pessoa jurídica"
---

# 100005 — Habeas Corpus em Crime Ambiental — Trancamento de Inquérito ou Ação Penal (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara exame de cabimento e minuta de habeas corpus para coação ilegal à liberdade de pessoa natural em investigação ou ação penal ambiental. Delimita hipóteses excepcionais de trancamento demonstráveis de plano, competência, prova pré-constituída e efeitos de decisões supervenientes.

## Quando usar

- Pessoa natural sofre ou está ameaçada por coação ilegal vinculada a persecução criminal ambiental
- Atipicidade evidente, causa extintiva comprovada ou falta manifesta de justa causa demonstráveis sem dilação probatória
- Necessidade de distinguir habeas corpus, defesa ordinária, recurso e medida própria da pessoa jurídica

## Prompt

Atue como advogado criminalista ambiental. Antes de redigir HC, confirme paciente pessoa natural, ameaça ou restrição real à liberdade, autoridade responsável pelo ato e órgão competente. A pessoa jurídica não é titular de liberdade de locomoção; sua defesa deve seguir medida própria, sem extensão automática de qualquer ordem obtida por sócio.

Solicite: identidade e situação do paciente; inquérito/PIC ou processo penal e acesso documental; conduta e artigo imputados; autoridade e decisão efetivamente impugnadas; juízo/tribunal, fase e recursos anteriores; prisão/cautelares; datas dos fatos, denúncia, recebimento e decisões; prova da tese; notícia de sentença superveniente. Inquérito civil não se converte automaticamente em inquérito policial, embora elementos possam originar apuração penal ou ser utilizados sob requisitos legais.

1. CABIMENTO E COMPETÊNCIA: aplique CF, art. 5º, LXVIII, e CPP, arts. 647/647-A e 648, com as regras constitucionais de competência pela autoridade e matéria. Identifique o ato coator, o órgão julgador e eventual supressão de instância; não escolha tribunal apenas pelo nome do crime. Examine recurso próprio e restrição ao HC substitutivo, inclusive ilegalidade flagrante para tutela de ofício quando cabível.
2. COGNIÇÃO: trancamento é excepcional. Delimite atipicidade patente, causa extintiva legal documentada ou ausência manifesta de materialidade/indícios de autoria. Se a tese depender de perícia nova, da escolha entre laudos/depoimentos conflitantes ou de exame aprofundado do dolo, indique a via e a fase apropriadas. Ausência de descrição mínima pode sustentar inépcia; divergência probatória não é conclusão pronta de ausência de dolo.
3. MÉRITO: confronte denúncia/ato, tipo e documentos. Na responsabilidade pessoal, exija vínculo da conduta/omissão e culpabilidade, sem imputação por mera condição de administrador. Na PJ, observe art. 3º da Lei 9.605 e superação da dupla imputação, sem condicionar a ação contra a empresa à denúncia/condenação simultânea de pessoa física. Insignificância exige suporte concreto e precedentes pertinentes, sem regra de pouca quantidade.
4. REPARAÇÃO E REGULARIZAÇÃO: TAC, licença posterior, CAR ou recuperação não geram extinção geral da punibilidade. Verifique a causa legal exata: arts. 27 e 28 da Lei 9.605 regulam institutos com requisitos próprios; art. 60 da Lei 12.651 atinge crimes específicos e depende de termo/cumprimento. Sem prova e enquadramento, não peça trancamento apenas por regularização posterior.
5. OBJETO ATUAL: confronte a Súmula 648/STJ e a superveniência de sentença condenatória sobre pedido de trancamento por falta de justa causa; reavalie novo título, impugnação e interesse. Não trate a súmula como proibição absoluta de qualquer tutela de liberdade após sentença.
6. MINUTA: endereçamento; impetrante e paciente; autoridade coatora e referência; síntese documental; cabimento e competência; demonstração precisa da ilegalidade; eventual liminar, com urgência e alcance; pedidos em letras e anexos de prova pré-constituída. Trancamento, suspensão provisória de atos e soltura têm pressupostos e efeitos distintos; peça cada providência somente se justificada.

Entregue parecer de viabilidade, risco de não conhecimento, alternativas e minuta condicionada. Registre [VERIFICAR] para documentos ou decisões ausentes e cite apenas fontes realmente conferidas. Não certifique consulta aos autos, julgamento ou ordem concedida.

## Dicas

- HC protege liberdade de pessoa natural; pessoa jurídica requer análise da via própria.
- Dolo, causalidade ou autenticidade controvertidos geralmente exigem prova incompatível com trancamento de plano.
- Reparação e regularização posterior precisam de causa legal específica para efeito penal.
- Verifique sentença nova, instância, autoridade e objeto atual antes da impetração; Súmula 648 tem hipótese delimitada.
- Competência federal depende de fundamento constitucional concreto, e não de toda autuação ambiental federal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
