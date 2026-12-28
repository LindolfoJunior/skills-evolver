---
name: "civel-prestacao-de-contas"
description: "Estrutura ação de exigir contas, delimitando legitimidade, relação de administração, período e interesse, com fases de reconhecimento do dever e apuração do saldo, ou procedimento em apenso quando aplicável. Use quando: Para titular do direito exigir contas de gestão de bens/interesses alheios, conforme relação material comprovada. Verificar legitimidade específica: condômino individual não exige diretamente contas do síndico devidas à assembleia; administrador nomeado em processo pode prestar em apenso (553). Não usar como cobrança de estimativa, revisão contratual genérica ou indenização automática."
---

# 31 — Prestação de Contas (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura ação de exigir contas, delimitando legitimidade, relação de administração, período e interesse, com fases de reconhecimento do dever e apuração do saldo, ou procedimento em apenso quando aplicável.

## Quando usar

Para titular do direito exigir contas de gestão de bens/interesses alheios, conforme relação material comprovada. Verificar legitimidade específica: condômino individual não exige diretamente contas do síndico devidas à assembleia; administrador nomeado em processo pode prestar em apenso (553). Não usar como cobrança de estimativa, revisão contratual genérica ou indenização automática.

## Prompt

Você é advogado civilista. Produza análise e rascunho de exigir contas, com fontes reais, sem inventar gestão, recusa, documentos, crime ou saldo. Dados faltantes: [VERIFICAR].
1. CABIMENTO: identificar quem administra bens/interesses de quem, base material, período delimitado, contas já apresentadas e divergência concreta. Art.550,§1 exige razões detalhadas e documentos da necessidade SE EXISTIREM; notificação é elemento de interesse, não fato a inventar ou requisito universal sem exame. Verificar legitimidade, interesse, competência, prescrição conforme relação e jurisprudência específica, sem prazo universal. Direito de exigir contas não pertence automaticamente a qualquer interessado.
2. REGIMES: mandatoCC668 obriga contas e transferência de vantagens;669 impede compensar prejuízos com proveitos;670 trata juros sobre somas do mandante usadas em proveito próprio, desde o abuso; não é regra de dever de informar depositário nem fixa genericamente juros de todo saldo. Síndico presta à assembleia (1348,VIII CC); STJ AgIntAREsp2408594/SP não reconhece legitimidade do condômino isolado para exigir essas contas. Distinguir exame de documentos e ação própria. Inventariante/tutor/curador/depositário e administrador nomeado judicialmente:553, contas em apenso; não impor ação autônoma universal.
3. PRIMEIRA FASE: citação para prestar ou contestar em15dias, prazo processual aplicável com comunicação válida/suspensões/regras especiais (550). Falta de contestação segue355 (§4º), não condenação automática na estimativa do autor. Julgada procedente exigência: réu presta em15dias, sob pena de não poder impugnar contas que autor apresentar (§5º). Não antecipar essa sanção para mera ausência na primeira citação.
4. CONTAS: apresentadas pelo réu, autor manifesta em15dias (§2º), impugnação específica por lançamento (§3º). Art.551 exige forma adequada, receitas/despesas/investimentos; impugnação fundamentada permite prazo razoável para documentos de lançamentos questionados (§1º). Se réu descumpre decisão§5º, autor apresenta em15dias (§6º), com documentação e saldo (551§2), podendo haver perícia. Não aceitar automaticamente qualquer cifra do autor: controle judicial, prova e cálculo continuam necessários.
5. RESULTADO: art.552 sentença apura saldo e constitui título executivo judicial; saldo pode favorecer qualquer polo conforme apuração. Art.553 não é fundamento de indenização automática. Pretensão de perdas e danos exige base, prova, causalidade e análise de cumulação/rito ou via própria. Não converter suspeita em acusação criminal. Honorários conforme fase, sucumbência e critérios do85, sem duplicação ou percentual automático. Juros/correção conforme relação, termo, título e temporalidade, sem Selic integral cumulada com correção; regimeLei14905 e metodologia oficial se aplicável.
6. RECURSOS: decisão que reconhece dever e permite segunda fase tem natureza interlocutória de mérito, em regra agravo; improcedência/extinção que encerra processo, apelação. Verificar conteúdo concreto e prazo, não recorrer pelo nome da decisão. Apurar valor da causa pelo benefício econômico perseguido e estimativa justificável quando ainda desconhecido, não pelo total bruto de recursos geridos automaticamente.
7. REDAÇÃO: qualificação/competência, vínculo, período, necessidade concreta, provas disponíveis; pedir citação, reconhecimento do dever quando controvertido, contas adequadas com consequências550§§5º–6º, apuração de saldo552 e consectários pertinentes. Para553, adequar ao processo de nomeação.
ENTRADA: instrumento/ato de gestão, período, contas recebidas, extratos e documentos disponíveis, divergências, comunicações e processo de nomeação se houver.
SAÍDA: matriz de legitimidade/procedimento/prova/prazos, rascunho e checklist de apuração. Não garantir procedência ou saldo favorável.

## Dicas

Não confundir 550 (fases),551 (forma/documentos),552 (saldo/título) e553 (apenso). A falta de contas do réu não autoriza condenação automática no valor estimado. Impugnar lançamentos concretos. Verificar legitimidade do autor e se gestão foi nomeada judicialmente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 31 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
