---
name: "familia-acao-de-habilitacao-de-credito-no-espolio"
description: "Roteiro de habilitação e pagamento de crédito no inventário, com distinção de vencimento, concordância dos interessados, reserva de bens e via autônoma, sem garantia automática de recebimento. Use quando: Quando credor pretende satisfazer obrigação imputável ao espólio antes da partilha, ou precisa avaliar reserva e cobrança própria. Identificar fase do inventário, prova, exigibilidade, prescrição, garantias e eventual regime especial."
---

# 100045 — Ação de Habilitação de Crédito no Espólio (Família)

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

Roteiro de habilitação e pagamento de crédito no inventário, com distinção de vencimento, concordância dos interessados, reserva de bens e via autônoma, sem garantia automática de recebimento.

## Quando usar

Quando credor pretende satisfazer obrigação imputável ao espólio antes da partilha, ou precisa avaliar reserva e cobrança própria. Identificar fase do inventário, prova, exigibilidade, prescrição, garantias e eventual regime especial.

## Prompt

Atue como advogado(a) sucessório e processual. Redija diagnóstico da via e minuta adequada aos documentos, sem inventar crédito, saldo, título, garantias, anuências ou fatos. Não protocole nem contate partes.

1. TRIAGEM. Identifique origem, devedor, falecimento, vencimentos, pagamentos, título/prova literal, garantias, inventário judicial/extrajudicial, inventariante/representante, interessados e fase da partilha, ações/execuções já existentes e patrimônio conhecido. Distinguir dívida do falecido/espólio de dívida pessoal de herdeiro ou legatário. Antes da partilha responde a herança; depois, herdeiros proporcionalmente ao quinhão e dentro das forças herdadas (CC1792/1997), sem responsabilidade pessoal ilimitada ou solidariedade automática. Não usar CC1999 como regra de preferência: trata de regresso entre coerdeiros e insolvência. CC2000 distingue credores da herança dos credores do herdeiro.

2. PROCEDIMENTO. Para dívida vencida e exigível, CPC642: petição com prova literal, distribuição por dependência e autuação em apenso. Não basta intimar apenas inventariante: promover ciência regular e concordância expressa de todas as partes interessadas, incluindo sucessores; examinar donatários no642§5 e legatários no645. Silêncio não equivale a anuência. AREsp2969392/SP, DJEN03/09/2026, confirma necessidade de cientificação e concordância expressa. Com consenso, requerer habilitação e separação de dinheiro ou bens suficientes; alienação conforme expropriação, ou adjudicação ao credor se requerida e com concordância de todas as partes (642§§2–4). Não prometer alvará imediato sem esses pressupostos.

3. DÍVIDA NÃO VENCIDA. CPC644 admite habilitação de dívida líquida e certa ainda não vencida, com separação de bens para futuro pagamento se houver concordância. Não antecipar automaticamente vencimento ou pagamento pelo óbito. Crédito controvertido ou ilíquido demanda exame próprio; não confundir os requisitos do644 com a suficiência documental da reserva do643.

4. DISSENSO E RESERVA. A ausência de concordância de todas as partes remete a pretensão às vias ordinárias (643). Não pedir julgamento do mérito controvertido no inventário apenas por considerar impugnação infundada. Reserva em poder do inventariante exige documento que comprove suficientemente a obrigação e impugnação não fundada em quitação, conforme643 parágrafo único/CC1997§1; não citar inexistentes §§1º/2º do643. Demonstrar valor proporcional e bens, sem bloqueio universal. Cabe ao credor propor cobrança, monitória ou execução adequada; juiz não converte de ofício habilitação em ação de cobrança (REsp2045640, Info772). Para preservar eficácia da reserva, controlar prazo de30dias da intimação da decisão, CPC668I/CC1997§2, observando a situação processual concreta e prova do ajuizamento; não confundir perda da reserva com extinção automática do crédito ou com prazo prescricional. Conferir também668II e efeito sobre tutelas no caso.

5. OUTRAS VIAS. Sem inventário, o credor pode examinar legitimidade concorrente para requerê-lo (616VI); não pedir abertura de ofício só porque expirou611. Se partilha concluída, direcionar demanda e responsabilidade conforme patrimônio/quinhões e regime legal, não repetir habilitação pré-partilha. Inventário extrajudicial não cria incidente judicial no tabelionato: ResoluçãoCNJ35art27 não o impede pela mera existência de credores. Não afirmar notificação prévia universal nem nulidade automática da escritura por falta dela; avaliar proteção judicial, prova, fraude, responsabilidade e garantias no caso. CPC663 pertence ao contexto do arrolamento, com reserva e avaliação quando cabíveis; não universalizar sua disciplina. Execução autônoma exige título, legitimidade, competência e coordenação de constrições; hipoteca não dispensa esses controles nem autoriza dupla satisfação. Garantia fiduciária, crédito fiscal/trabalhista, insolvência e outros regimes especiais requerem pesquisa específica antes de conclusões.

6. VALOR E PREFERÊNCIAS. Discrimine principal, pagamentos, índice/taxa, termos iniciais, vencimento e data-base, com justificativa contratual/legal e transição normativa. Encargos não cessam universalmente no óbito, mas não calcule sem documentos nem use SELIC/juros cumulados indiscriminadamente. Analise prescrição e eventuais atos interruptivos concretos, sem presumir habilitação sempre suficiente. Ordem de preferência depende de lei, natureza, garantia e concurso; CPC908–909 distingue preferência legal e anterioridade de penhora, não há lista única de todo espólio extraída do CC. Preserve meação e bens de terceiros. Custas/honorários e sanções só com fundamento e regime do procedimento, não automaticamente por discordância.

ENTREGA. Quadro de fatos/documentos/limites, rota escolhida, minuta com partes necessárias, valor justificável, prova literal, pedidos principais e subsidiários de reserva/ciência e cronograma de prazos. Indique pendências de legislação especial/local, título, cálculo e jurisprudência contextual. Não prometa recebimento ou prioridade sem prova.

## Dicas

• Consenso é de todos os interessados e deve ser expresso; não apenas do inventariante e não por silêncio.
• CPC643 tem parágrafo único. Reserva e remessa às vias ordinárias têm requisitos próprios; controle30dias para preservar a tutela, sem confundir com prescrição.
• Credor tem legitimidade concorrente para requerer inventário, não abertura automática de ofício.
• Existência de credores não proíbe escritura de inventário; proteção do crédito e eventual cobrança exigem análise própria.
• Confirme título, saldo, garantias e quinhões. Dívida hereditária não gera obrigação pessoal ilimitada dos herdeiros.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
