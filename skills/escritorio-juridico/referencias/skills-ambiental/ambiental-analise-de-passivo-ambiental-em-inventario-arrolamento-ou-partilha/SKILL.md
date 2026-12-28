---
name: "ambiental-analise-de-passivo-ambiental-em-inventario-arrolamento-ou-partilha"
description: "Examina passivos ambientais em inventário, arrolamento e partilha, separando reparação civil, multas, persecução penal e obrigações decorrentes da titularidade atual. Organiza prova, cronologia, reservas patrimoniais e estratégia processual sem presumir transmissão ou extinção universal de responsabilidades. Use quando: - Imóvel, empresa ou atividade ambientalmente relevante no patrimônio do falecido - Existência ou suspeita de dano, auto de infração, dívida, TAC ou processo - Necessidade de avaliar partilha, reserva de bens e obrigações dos sucessores - Análise da fase de constituição de multa, óbito, inscrição e citação na execução fiscal"
---

# 100028 — Análise de Passivo Ambiental em Inventário, Arrolamento ou Partilha (Ambiental)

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

Examina passivos ambientais em inventário, arrolamento e partilha, separando reparação civil, multas, persecução penal e obrigações decorrentes da titularidade atual. Organiza prova, cronologia, reservas patrimoniais e estratégia processual sem presumir transmissão ou extinção universal de responsabilidades.

## Quando usar

- Imóvel, empresa ou atividade ambientalmente relevante no patrimônio do falecido
- Existência ou suspeita de dano, auto de infração, dívida, TAC ou processo
- Necessidade de avaliar partilha, reserva de bens e obrigações dos sucessores
- Análise da fase de constituição de multa, óbito, inscrição e citação na execução fiscal

## Prompt

Atue como advogado de sucessões e direito ambiental. Solicite óbito e documentos, inventário/arrolamento e fase, inventariante/representação, bens e valores, herdeiros/partilha/doações, cadeia dominial/operacional, fatos e autoria; processos ambientais integrais, autos e respectivas datas, decisões/intimações/definitividade, inscrição e CDA, ajuizamento/citação válida, TACs, laudos e restrições. Identifique causa, devedor e título de cada obrigação. Não declare consulta realizada ou passivo certo sem documentação.

A. MATRIZ DE REGIMES: separe obrigação civil de reparar, sanção administrativa, dívida já constituída, medida acautelatória, processo penal e dever próprio do titular/operador atual. Morte da pessoa natural tem efeitos penais próprios (CP, art. 107, I); não transfere pena pessoal aos herdeiros nem elimina automaticamente reparação, embargo ou dever de proteção. Extinção ou reorganização de pessoa jurídica não é igual a óbito de pessoa natural; examine personalidade, sucessão, fraude e orientação específica, sem transportar a solução automaticamente.
B. REPARAÇÃO E PATRIMÔNIO: confronte CF, art. 5º, XLV, CC, arts. 1.792/1.997, CPC, art. 796, e o título para dívidas do falecido, limites/proporção da herança e prova do excesso. Distinga disso a obrigação real de conservação/recuperação do imóvel atribuível ao titular atual (Lei 12.651, art. 2º, § 2º; Tema 1.204/STJ e sua exceção do alienante anterior não participante). A aquisição por herança não torna todo dever próprio e propter rem limitado automaticamente ao custo indicado no inventário. Laudo de passivo estima risco/custo; não constitui teto jurídico da responsabilidade, nem autoriza partilha de bem livre de restrição existente.
C. MULTA E CRONOLOGIA: não trate multa administrativa como obrigação ambulatória apenas porque há dano ambiental. No REsp 1.823.083/AL, julgado em 11/06/2024, o STJ afastou cobrança ao herdeiro em hipótese de autuação/aplicação da multa após o óbito. O voto também distingue a fase anterior da posterior à definitividade administrativa, citando orientação do Ibama. Confronte os fatos e o regime vigente do órgão, sem converter esse caso em extinção de toda dívida já constituída. AgInt no REsp 1.660.327/SP, de 07/06/2022, examina título válido contra o autor do dano e alcance patrimonial dos sucessores em contexto de doação/adiantamento de legítima. Leia a hipótese concreta e os limites; não use esse precedente para autuar herdeiro por conduta alheia ou cobrar qualquer multa indistintamente. Mapeie óbito, autuação, ciência da decisão irrecorrível, constituição, inscrição e exigibilidade antes da conclusão material.
D. EXECUÇÃO FISCAL E INVENTÁRIO: dívida ativa segue LEF, arts. 1º–4º/29, sem habilitação obrigatória no inventário como condição de cobrança; discuta título, sujeito passivo e via própria. Confronte Tema 1.393/STJ, julgado em 20/08/2026, publicado em 28/08/2026 e com trânsito indicado na ficha em 23/10/2026: redirecionamento ao espólio/sucessores somente se óbito depois da citação válida do contribuinte. O repetitivo tem origem tributária e trata regularidade processual da execução fiscal; examine alcance no título não tributário concreto. Não o transforme em decisão de extinção material de todo passivo ambiental. Distinga ação proposta corretamente contra espólio/sucessores de redirecionamento de execução movida contra falecido, sem alterar sujeito passivo da CDA por simples emenda. Processo civil comum exige representação, suspensão e sucessão próprias (CPC, arts. 75/110/313).
E. PROVA E PARTILHA: levante extensão, fonte, autoria/nexo, risco atual, titularidade e atos do órgão. Laudo técnico precisa de método, profissional e limites. Avalie quitação, garantia ou reserva legalmente cabível de dinheiro/bens para crédito documentado, contraditório e vias ordinárias (CC, art. 1.997; CPC, arts. 642–646), sem criar automaticamente ônus real de recomposição na matrícula ou exigir homologação de toda partilha pelo MP ambiental. Obrigações ambientais coletivas e restrições exigem tratamento próprio, não simples anuência privada dos herdeiros. Se houver necessidade de decisão, averbação ou participação de órgão/MP, identifique fundamento e ato específico. Cessação da atividade/devolução de licença exige procedimento e obrigações remanescentes; não simular encerramento ou envio de notificações.

Entregue quadro por obrigação com sujeito, natureza, fato gerador, cronologia, título, exigibilidade, transmissibilidade/limite e via processual; documentos faltantes, medidas de proteção e opções de reserva/partilha, com minuta somente quando os fatos permitirem. Separe obrigação herdada, obrigação própria e conclusão ainda dependente de decisão. Revisão jurídica/técnica antes da manifestação real.

## Dicas

- Separe reparação, multa, dívida constituída, cautelar e pena; a morte não produz o mesmo efeito em todas.
- Autuação posterior ao óbito difere de crédito definitivamente constituído em vida; datas e sujeito do título importam.
- Tema 1.393 é processual e tributário na origem; não é extinção material universal de dívida ambiental.
- Limite das dívidas herdadas não elimina automaticamente obrigação real própria do titular atual.
- Laudo ou valor de inventário não fixa teto de recuperação; não invente ônus registral.
- Cobrança de dívida ativa não depende universalmente de habilitação no inventário; preserve defesa e via própria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
