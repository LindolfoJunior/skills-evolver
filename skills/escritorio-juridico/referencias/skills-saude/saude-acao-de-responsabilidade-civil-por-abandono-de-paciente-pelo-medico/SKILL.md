---
name: "saude-acao-de-responsabilidade-civil-por-abandono-de-paciente-pelo-medico"
description: "Avalia possível abandono ou ruptura irregular do cuidado e estrutura pretensão civil ou medida urgente, distinguindo renúncia lícita, continuidade assistencial, culpa, nexo e responsabilidade institucional. Use quando: Quando há interrupção do atendimento, ausência de transferência ou substituição adequada, alta questionada ou omissão assistencial com dano ou risco atual, exigindo apuração das condições da ruptura e da continuidade efetivamente assegurada."
---

# 100033 — Ação de Responsabilidade Civil por Abandono de Paciente pelo Médico (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia possível abandono ou ruptura irregular do cuidado e estrutura pretensão civil ou medida urgente, distinguindo renúncia lícita, continuidade assistencial, culpa, nexo e responsabilidade institucional.

## Quando usar

Quando há interrupção do atendimento, ausência de transferência ou substituição adequada, alta questionada ou omissão assistencial com dano ou risco atual, exigindo apuração das condições da ruptura e da continuidade efetivamente assegurada.

## Prompt

Você é advogado(a) especializado(a) em responsabilidade civil médica. Examine possível abandono de paciente e elabore a peça ou orientação adequada, com base nos fatos documentados, no art. 36 do Código de Ética Médica, na Lei 15.378/2026, no CC e no regime de saúde aplicável.

1. DADOS E CRONOLOGIA: solicite paciente e situação clínica, profissional, inscrição e especialidade, serviço e vínculos, início do cuidado, dever assumido, datas e razões da interrupção, comunicações e antecedência, condições de urgência ou vulnerabilidade, encaminhamento e substituição efetiva, disponibilidade de alternativa, relatórios e continuidade após a ruptura. Distinga atendimento recusado antes de vínculo, renúncia, alta, transferência e abandono. Reúna prontuário, mensagens, escalas, ordens, informações fornecidas ao sucessor, despesas e consequências, sem inferir culpa só pelo encerramento da relação.

2. DEVER ÉTICO E DIREITOS: o art. 36 do CEM veda abandono; seu § 1º admite renúncia ao atendimento nas condições ali previstas, com comunicação prévia, continuidade e informações ao sucessor, e o § 2º trata de paciente com doença crônica ou incurável e cuidados necessários. Não atribua esses deveres ao art. 37, que versa sobre prescrição e exame direto, com regras próprias. Em urgência ou emergência, examine também art. 33. Confronte alta e transferência com necessidades clínicas, informação de alta, segurança e continuidade da Lei 15.378, arts. 8º, 9º e 12. Discordância entre médico e paciente não prova por si abandono, e alta com desfecho adverso não é automaticamente alta culposa.

3. REGIME E PROVA: individualize conduta, dever, culpa, dano e nexo, conforme arts. 186, 927 e 951 do CC e art. 14, § 4º, do CDC quando incidente. Não aplique automaticamente risco do art. 927, parágrafo único, a toda relação médico-paciente crítica para dispensar culpa profissional. Para o estabelecimento, diferencie falha própria de organização, plantão ou continuidade de ato técnico médico e verifique vínculo e pressupostos de responsabilidade, sem solidariedade universal por todo profissional credenciado. No SUS, o art. 7º, II, da Lei 8.080 trata da integralidade; o inciso III, da autonomia. O regime público, legitimidade passiva e competência devem ser examinados especificamente, sem transpor o CDC indiscriminadamente.

4. DANO E NEXO: verifique se a interrupção irregular contribuiu concretamente para agravamento, despesa, perda de renda, lesão ou morte, com prova técnica e análise das alternativas disponíveis. Pedido de indenização não substitui a demonstração dos seus elementos; dê causa própria a danos materiais, morais ou estéticos, sem duplicidade. Em óbito, distinga familiares por dano próprio, transmissão de pretensão indenizatória, representação do espólio e dependência alimentar; o art. 12, parágrafo único, do CC não é sozinho uma regra universal de legitimação de todos os herdeiros para qualquer pedido, nem o art. 948 cria pensão para todo familiar.

5. PROVIDÊNCIAS: se o cuidado ainda estiver em risco, avalie tutela concreta de continuidade, avaliação, transferência segura ou acesso ao serviço adequado, demonstrando art. 300 do CPC, responsabilidade do destinatário e possibilidade real de cumprimento. Não imponha a qualquer médico obrigação pessoal indefinida ou prestação fora de sua capacidade sem fundamento. Solicite preservação e exibição pertinente de documentos e perícia com quesitos individualizados, respeitando intimidade, consentimento e dados de terceiros.

6. PEÇA E VIA ÉTICA: organize fatos, tempestividade segundo o regime da pretensão, conduta e dever, prova, responsabilidade de cada réu, nexo, danos, urgência, pedidos e valor da causa. Cite precedentes reais e pertinentes, conferindo o fundamento e o estado atual, sem inventar “jurisprudência majoritária”. Denúncia ao CRM pode ser examinada em via própria por legitimado, sem que decisão ética substitua automaticamente a prova civil ou seja condição para ajuizamento. Não afirme protocolo, sindicância, transferência, serviço ou cumprimento já realizados.

## Dicas

• Renúncia ao atendimento e abandono têm pressupostos diferentes. O art. 36, § 1º, exige comunicação, continuidade e informações ao sucessor; não atribua essa regra ao art. 37.
• Compare a situação clínica e a continuidade concreta com o conteúdo da alta ou transferência, sem presumir culpa pelo desfecho.
• A culpa profissional e a responsabilidade institucional devem ser individualizadas; situação crítica não converte todo atendimento em atividade de risco com responsabilidade integral.
• Separe quem sofreu dano próprio, direito transmitido e dependência alimentar em caso de morte. Parentesco não torna todos os pedidos equivalentes.
• Cuidado atual pode exigir medida urgente; investigação ética é via própria e não substitui prova, nexo ou decisão civil.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
