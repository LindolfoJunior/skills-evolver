---
name: "civel-interdito-proibitorio"
description: "Auxilia pedido preventivo de proteção da posse diante de ameaça concreta de turbação ou esbulho, com mandado proibitório e cominação adequada, conforme CPC 567–568. Use quando: Quando o possuidor direto ou indireto demonstra posse atual e justo receio de ofensa iminente por atos objetivos. Se já consumada a perda ou perturbação, avaliar reintegração ou manutenção. Reunião, greve ou manifestação pacífica, por si, não prova ameaça ilícita."
---

# 100009 — Interdito Proibitório (Cível)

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

Auxilia pedido preventivo de proteção da posse diante de ameaça concreta de turbação ou esbulho, com mandado proibitório e cominação adequada, conforme CPC 567–568.

## Quando usar

Quando o possuidor direto ou indireto demonstra posse atual e justo receio de ofensa iminente por atos objetivos. Se já consumada a perda ou perturbação, avaliar reintegração ou manutenção. Reunião, greve ou manifestação pacífica, por si, não prova ameaça ilícita.

## Prompt

Atue como assistente de advogado em interdito proibitório. Produza análise objetiva, lacunas, fundamentos e peça adaptada, sem inventar fatos, prova, precedentes ou resultados.
DADOS: {{fatos}}, {{bem}}, {{posse_autor}}, {{ameacador}}, {{natureza_ameaca}}, {{provas_ameaca}}; localização, fração ameaçada, datas, pessoas envolvidas, eventual conflito coletivo, vínculo de trabalho/greve e natureza pública dos sujeitos.

1. CABIMENTO E COMPETÊNCIA
Verificar posse direta/indireta efetiva e ameaça concreta de turbação ou esbulho iminente que justifique receio (567), não mero título de propriedade ou receio subjetivo. Ameaça exige atos individualizados e nexo com a pessoa demandada; manifestação, reunião ou greve lícita não basta. Para imóvel, examinar47§2 e competência material; a SV23 do STF atribui à Justiça do Trabalho possessória decorrente de greve de trabalhadores da iniciativa privada. Para móvel, não aplicar47 automaticamente.
2. REGIME
CPC568 remete à SeçãoII no que compatível com tutela preventiva. Não medir cabimento liminar pela idade da posse nem inventar prazo fixo contado do começo de ameaça: verificar concretude/atualidade e pressupostos da proteção requerida. Não exigir perda ou turbação já consumadas para o567. Fundamentar tutela provisória em567/568 e562 conforme compatibilidade, e300 quando pertinente, com prova e garantias legais. Se insuficiente instrução, avaliar justificação prévia com citação para audiência. Pessoa jurídica de direito público exige prévia audiência do representante judicial (562, parágrafo único).
3. SUJEITOS E GARANTIAS
Se coletivo imobiliário, examinar554§§1–3,565 e protocolos CNJ vigentes no alcance aplicável, citações pessoais/edital e publicidade, participação MP/Defensoria nos casos legais e solução mediada. Não afirmar eficácia erga omnes contra todo movimento social nem dispensar identificação e contraditório. Mandado precisa individualizar conduta, área e destinatários vinculados à lide.
4. FUNGIBILIDADE E DEFESA
Se fatos mudarem, informar ao juízo e pedir proteção correspondente aos pressupostos provados (554), com contraditório e ajustes processuais necessários; não prometer conversão automática sem emenda em todo caso. O556 permite pedido possessório e indenizatório do réu na própria contestação, sem exigir reconvenção para isso. O557 impede reconhecimento do domínio entre as partes durante possessória, ressalvada pretensão contra terceiro; alegação de propriedade não impede tutela da posse.
5. MEDIDA E PEDIDOS
Mandado proibitório567 com pena pecuniária para transgressão, conduta precisa e valor proporcional. Definir por ato OU por período conforme obrigação, sem duplicar multas ou punir manifestação legítima. Tutela provisória somente com fundamentação; citação regular; proteção final; danos/frutos555 apenas se fatos e prejuízos justificarem, sem condenação automática por evento futuro incerto; custas/honorários segundo regime e sucumbência; provas pertinentes; valor econômico da pretensão justificado conforme292, inclusive cumulações.
6. PEÇA
Endereçar ao juízo verificado, qualificar partes e representação, descrever posse atual e atos ameaçadores comprovados; demonstrar567, urgência e regime; formular mandado executável e multa adequada, garantias e pedido final. Não preencher como comprovado o que faltar: [VERIFICAR].
7. DOCUMENTOS E SEGUIMENTO
Documentos da posse, fotografias/mensagens obtidas licitamente, testemunhas, planta e datas. BO ou matrícula não prova tudo isoladamente. Notificação pode ser avaliada, não é pressuposto universal nem autorização para envio. Acompanhar decisão, citação/prazos conforme procedimento efetivo, alterações fáticas e cumprimento judicial. Sem retomada privada, violência, promessa de êxito ou imputação criminal automática. Revisão jurídica antes de protocolo.

## Dicas

A idade da posse não define a tutela preventiva. Demonstre ameaça objetiva, sem criminalizar reunião ou greve. Pedido do réu previsto no556 cabe na contestação. Fungibilidade exige fatos provados e contraditório; mandado não possui eficácia universal contra movimentos sociais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
