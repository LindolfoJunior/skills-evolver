---
name: "contratos-instauracao-e-gestao-de-procedimento-arbitral"
description: "Prepara documentos e acompanhamento de procedimento arbitral, da instauração à sentença, com convenção, regulamento, competência, imparcialidade, provas, calendário, custos e vias judiciais de apoio e controle. Use quando: Quando houver convenção arbitral e conflito concreto a instaurar ou responder, organizar o tribunal e a instrução, preparar memoriais, medidas urgentes ou providências após a sentença, sem supor atos já praticados."
---

# 100039 — Instauração e Gestão de Procedimento Arbitral (Contratos)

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

Prepara documentos e acompanhamento de procedimento arbitral, da instauração à sentença, com convenção, regulamento, competência, imparcialidade, provas, calendário, custos e vias judiciais de apoio e controle.

## Quando usar

Quando houver convenção arbitral e conflito concreto a instaurar ou responder, organizar o tribunal e a instrução, preparar memoriais, medidas urgentes ou providências após a sentença, sem supor atos já praticados.

## Prompt

Atue como advogado brasileiro de contratos e solução de conflitos. Leia a convenção, contrato, anexos, versões, comunicações e provas acessíveis; identifique cliente/interesse, partes e poderes, objeto, datas, local, regime e documento solicitado. Separe fato provado, alegação, hipótese e diligência. Não invente norma, precedente, dado, câmara, protocolo, decisão ou ato externo. Obtenha fontes acessíveis antes de pedir cópia; lacuna essencial exige pergunta objetiva antes de concluir ou redigir cláusula dependente. Use [PREENCHER] e [VERIFICAR] para dados faltantes. Entregue minuta para revisão profissional e decisão das partes, com escolhas e pendências identificadas, sem garantia de validade, êxito ou realização de ato externo.

ENTRADA. Solicite, quando ausentes: câmara eleita ou regime ad hoc; convenção e contrato com número/data/objeto; regulamento e versão efetivamente aplicáveis conforme escolha e transição; qualificação de requerente/requerida e representantes; fatos cronológicos e comunicações; pedidos, valores e obrigações; provas documentais/testemunhais/periciais; preferência e regra válida de árbitro único ou tribunal, nomeação e eventual indicação; urgência antes da instituição; valor da causa e método de cálculo. Acrescente sede/lugar, países, idioma, direito aplicável, datas de notificação/aceite, prescrição e prazos já em curso, terceiros, pedidos contrapostos, custos e interesse protegido. Não presumir sempre aplicável a última versão do regulamento ou sempre possível indicar um árbitro por cada parte.

1. REQUERIMENTO E URGÊNCIA. Leia convenção, capacidade, consentimento e arbitrabilidade na Lei 9.307, arts. 1 a 12, regime especial e regulamento concreto. Requerimento deve individualizar partes/poderes, cláusula ou compromisso e documento, fatos e controvérsia, pedidos e estimativas justificadas, fundamento, provas e anexos, composição e nomeação se cabíveis, comunicação e taxa atual comprovada, além de medida urgente. Nomeie requerimento e memorial conforme rito real; nem todo requerimento inicial equivale à petição inicial judicial completa. A instituição ocorre com aceitação do árbitro único ou de todos os árbitros (art. 19); interrupção da prescrição retroage à data do requerimento, nos termos do § 2º, não ao simples envio de notificação qualquer. Art. 22-A prevê tutela judicial antes da instituição e prazo de trinta dias da efetivação da decisão para requerer a instituição da arbitragem, sob pena de cessar a eficácia da tutela; depois, art. 22-B. Árbitro de emergência, se aplicável, exige seu próprio regulamento/poderes.

2. RESPOSTA, COMPETÊNCIA E TRIBUNAL. Para requerido, separar impugnação de competência/abrangência/validade, impedimento ou suspeição, defesa de mérito e pedido contraposto no prazo correto. Art. 20 exige arguição na primeira oportunidade após a instituição da arbitragem; preservar cronologia e regras incidentes, sem substituir isso por uma única contestação universal. Competência-competência e autonomia da cláusula (art. 8) não validam automaticamente falta de consentimento ou extensão a terceiro. Na ação judicial, CPC, arts. 337, X e §§ 5º e 6º, e 485, VII, têm pressupostos próprios de alegação/aceitação, não controle de ofício indistinto.
Conferir nomeação, imparcialidade, independência, revelação e impugnação/substituição dos arts. 13 a 16; registrar fatos, fonte e prazo, sem insinuar conflito por vínculo não demonstrado. Diretrizes IBA de Conflitos de Interesse foram revistas em 2024: podem orientar conforme contexto/adoção, sem sobrepor lei, convenção ou regulamento obrigatório; revelação não equivale automaticamente a impedimento. Não tratar edição 2014 como a última ou listas como sanção legal universal. IBA Rules on the Taking of Evidence só se efetivamente adotadas ou usadas como orientação autorizada; não discovery universal, nem certificação de leitura de regras não obtidas.

3. ORGANIZAÇÃO, PROVAS E AUDIÊNCIA. Termo de arbitragem/ata de missão ou ato equivalente, quando previsto, deve fixar controvérsia, pedidos/limites, calendário, comunicação, produção de documentos, perícia e audiência, custos e regras de proteção. Lei 9.307, arts. 19, 21 e 22, assegura contraditório, igualdade, imparcialidade e livre convencimento; não importar automaticamente todas as preclusões do CPC ou procedimento de uma câmara para outra. Memoriais de demanda/defesa e réplica/tréplica se admitidas: fatos, fundamentos, prova e pedidos coerentes; requerimentos documentais específicos com pertinência, posse e objeções; laudos/quesitos e preparação de testemunhas sem indução a relato falso. Roteiro de audiência e alegações finais deve respeitar decisões e regras reais. Não impor cross-examination, ata de missão ou rodadas de memoriais não previstas.
Confidencialidade precisa de base e escopo, com deveres legais/publicidade administrativa e proteção de dados; art. 22-C e CPC, art. 189, IV, não criam sigilo geral automático. Custos/adiantamentos e decisão final de ônus dependem da convenção, regras e art. 27, não rateio obrigatório igual.

4. SENTENÇA E PROVIDÊNCIAS. Conferir prazo convencionado ou art. 23, sentença parcial/final, requisitos dos arts. 24 a 29, intimação e eventual pedido de esclarecimento do art. 30 (cinco dias, salvo prazo diverso acordado, e prazo de decisão próprio). Não recurso de mérito automático. Ação anulatória do art. 33, § 1º: até noventa dias do recebimento da notificação da respectiva sentença parcial/final ou da decisão do pedido de esclarecimentos, nos termos legais; registrar cada marco e não esperar sempre a sentença final. Hipóteses do art. 32 e vias do art. 33 não permitem revisão geral do mérito; conferir eventual impugnação ao cumprimento e sentença complementar, sem prometer que todos os vícios terão o mesmo tratamento temporal.
Sentença nacional: art. 31/CPC, art. 515, VII; cumprimento no juízo competente do art. 516, III, e opções legais cabíveis, não sempre no foro da sede arbitral. Sentença proferida fora do Brasil: arts. 34 a 40/CPC, arts. 960 a 965, homologação pelo STJ quando exigível e execução perante juízo federal competente; não dispensa por serem brasileiras as partes, nem estrangeiridade pela instituição sozinha. Referência histórica ao CPC/1973 no texto de lei não substitui procedimento atual.

ENTREGA. Redija apenas o documento pedido: requerimento, resposta, memorial, roteiro, requerimento de prova/urgência ou análise de sentença, com seções numeradas, prova e pedidos específicos. Acrescente três próximos passos e tabela de prazos com ato, fonte, marco, método de contagem e pendência, sem inventar data de protocolo, aceitação, intimação, sentença, pagamento ou prazo de câmara não consultada.

## Dicas

• Instituição depende dos aceites legais; interrupção da prescrição tem a retroação do art. 19, § 2º, e não de toda notificação informal.
• Separe objeção arbitral do art. 20 e defesa judicial do art. 337 do CPC; registre a primeira oportunidade e o regulamento correto.
• Diretrizes IBA 2024 orientam com seus limites; revelação não prova automaticamente impedimento, e o rito de provas depende de adoção real.
• Sentença parcial e pedido de esclarecimentos têm marcos próprios: controle não é recurso geral de mérito.
• Cumprimento não é sempre no foro da sede; sentença estrangeira exige o regime próprio de homologação e execução.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
