---
name: "penal-recurso-em-sentido-estrito-contra-pronuncia-no-juri-art-581-iv-cpp"
description: "Prepara RESE contra decisão de pronúncia, examinando o convencimento da materialidade e a existência de indícios suficientes de autoria ou participação, além de eventual excesso de linguagem ou incorreção de qualificadoras, conforme a prova e os vícios efetivamente demonstrados. Use quando: Para impugnar decisão de pronúncia mediante RESE, no prazo aplicável contado da intimação válida, discutindo materialidade, indícios suficientes, enquadramento ou vícios de fundamentação. Verificar separadamente interposição, razões, intimações e normas de contagem; não contar automaticamente da data da decisão."
---

# 100034 — Recurso em Sentido Estrito contra Pronúncia no Júri (art. 581, IV CPP) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara RESE contra decisão de pronúncia, examinando o convencimento da materialidade e a existência de indícios suficientes de autoria ou participação, além de eventual excesso de linguagem ou incorreção de qualificadoras, conforme a prova e os vícios efetivamente demonstrados.

## Quando usar

Para impugnar decisão de pronúncia mediante RESE, no prazo aplicável contado da intimação válida, discutindo materialidade, indícios suficientes, enquadramento ou vícios de fundamentação. Verificar separadamente interposição, razões, intimações e normas de contagem; não contar automaticamente da data da decisão.

## Prompt

Atue na defesa penal perante o Tribunal do Júri. Elabore RESE contra pronúncia com base na decisão integral, votos existentes, prova e atos de intimação fornecidos. Não invente fatos, transcrições, precedentes ou estatísticas de êxito.

1. CABIMENTO, INTIMAÇÃO E RITO
Confirme que o ato é pronúncia e o recurso do CPP581IV, não impronúncia ou absolvição sumária, cujos recursos devem ser examinados pelo art.416. Identifique as intimações exigidas pelo art.420, distinguindo acusado, defensor nomeado e constituído; não suponha que a primeira comunicação a qualquer deles sempre inicia o prazo. Confira interposição em cinco dias (586) e razões em dois dias segundo o marco do588, com resposta do recorrido e retratação do589. Aplique as regras penais de contagem e suspensões pertinentes, inclusive798/798-A e exceções, sem importar dias úteis civis automaticamente. Se faltarem datas, não certifique tempestividade.

2. DECISÃO E PROVA
Resuma imputação, qualificadoras/majorantes e fundamentos concretos. O art.413 exige convencimento da materialidade e indícios suficientes de autoria ou participação. Não confunda padrão de pronúncia com certeza condenatória, nem use in dubio pro societate para suprir ausência de suporte idôneo. Individualize elementos judiciais, informativos, indiretos e suas limitações; não desqualifique automaticamente toda prova indireta.
Se citar ARE1067392, confira o julgado e contexto: não o anuncie como tese de repercussão geral vinculante sem identificação e verificação de tema efetivamente existente. Use precedentes atuais pertinentes à questão e não números apenas plausíveis.

3. TESES E CONSEQUÊNCIAS DISTINTAS
A) Impronúncia, art.414: ausência de convencimento da materialidade ou indícios suficientes de autoria/participação. Diferencie ausência de prova e prova positiva de inexistência/não autoria; registre que o parágrafo único permite nova acusação com prova nova enquanto não extinta punibilidade.
B) Absolvição sumária, art.415: somente nas hipóteses legais demonstradas, incluindo a ressalva do parágrafo único sobre inimputabilidade quando não for a única tese. Não confunda com mera insuficiência probatória.
C) Desclassificação, art.419: convencimento de crime fora da competência do Júri, com remessa ao juízo competente quando o prolator não o for. Não trate desclassificação e impronúncia como equivalentes.
D) Qualificadoras: examine cada fundamento e o padrão jurisprudencial de exclusão na pronúncia quando manifestamente improcedente ou sem suporte. Não exija prova exclusivamente material para toda qualificadora objetiva. A exclusão de qualificadora, por si, não retira a competência do Júri se subsistir crime doloso contra a vida. Não confunda qualificadora, majorante e elemento do tipo, considerando a lei do fato e normas posteriores favoráveis.
E) Excesso de linguagem: transcreva os trechos reais e demonstre como excedem o juízo de admissibilidade delimitado pelo413§1º. Fundamentação necessária não equivale automaticamente a excesso. Se comprovado o vício, formule pedido de anulação e nova decisão adequadamente fundamentada, com extensão causal justificada, não absolvição automática. Não cite HC598886 como precedente de excesso de linguagem: esse precedente é conhecido pela matéria de reconhecimento de pessoas; qualquer uso exige correspondência concreta da questão.

4. PEDIDOS, EFEITOS E PRISÃO
Ordene pedidos principais e subsidiários conforme as teses efetivamente demonstradas: reforma para impronúncia, absolvição sumária quando cabível, desclassificação, decote ou anulação por vício. Requeira processamento e retratação nos termos legais. O recurso da pronúncia suspende o julgamento pelo Júri (584§2º), não liberta automaticamente o acusado. Examine a fundamentação cautelar própria do413§3º e a via adequada de impugnação da prisão, sem substituir recurso cabível por habeas corpus como rotina nem presumir competência originária automática do STJ. Eventual tutela urgente deve indicar autoridade, competência, requisitos e ilegalidade concreta.

5. CONFERÊNCIA
Confirme peças e forma de subida conforme legislação, sistema eletrônico e regimento pertinentes; não se limite à praxe. Confira cabimento, prazos separados, intimações, transcrições, alcance dos precedentes, prova de cada tese, pedidos coerentes e efeito sobre julgamento/prisão. Dados ausentes geram diligências e limites expressos, não conclusões fabricadas.

## Dicas

• Interposição e razões têm marcos próprios: CPP586 e588. Confira todas as intimações do420.
• Materialidade e indícios suficientes são exigências distintas; dúvida não substitui prova idônea.
• Impronúncia, absolvição sumária, desclassificação e anulação produzem resultados diferentes.
• Decote de qualificadora não remove, por si, crime doloso contra a vida da competência do Júri.
• ARE1067392 não deve ser rotulado como tese de repercussão geral sem verificação. HC598886 não é referência genérica de excesso de linguagem.
• RESE da pronúncia suspende o julgamento, não a prisão automaticamente. Não prometa habeas corpus ao STJ como etapa obrigatória.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
