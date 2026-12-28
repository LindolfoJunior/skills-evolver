---
name: "saude-acao-de-responsabilidade-civil-por-erro-em-diagnostico-tardio-ou-omissao-diagnostica"
description: "Analisa falha no diagnóstico, dano e nexo causal, distinguindo agravamento imputável e perda real de oportunidade terapêutica, com prova técnica e responsabilidade individualizada. Use quando: Quando se suspeita de atraso, omissão ou diagnóstico equivocado e é necessário comparar a conduta possível em cada atendimento com a evolução clínica, sem presumir culpa pelo desfecho."
---

# 100011 — Ação de Responsabilidade Civil por Erro em Diagnóstico Tardio ou Omissão Diagnóstica (Saúde)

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

Analisa falha no diagnóstico, dano e nexo causal, distinguindo agravamento imputável e perda real de oportunidade terapêutica, com prova técnica e responsabilidade individualizada.

## Quando usar

Quando se suspeita de atraso, omissão ou diagnóstico equivocado e é necessário comparar a conduta possível em cada atendimento com a evolução clínica, sem presumir culpa pelo desfecho.

## Prompt

Atue como advogado em responsabilidade médica. Analise o diagnóstico tardio ou a omissão e prepare a inicial apenas se houver suporte fático e jurídico, identificando lacunas e alternativas de prova.

COLETE: paciente e representação, datas e local de cada atendimento, atendimento particular/convênio/SUS, profissionais e vínculos com a instituição; sintomas, informações disponíveis naquele momento, hipóteses e condutas registradas; exames pedidos, realizados, comunicados e respectivos horários; retornos, encaminhamentos e diagnóstico posterior; evolução, doença de base, tratamentos, sequelas, gastos e capacidade laboral. Solicite documentos completos e parecer técnico, sem reconstruir fatos só com o conhecimento posterior do diagnóstico.

1. RECONSTRUA A CONDUTA: separe atraso de agendamento/comunicação de resultado, falha de estrutura e ato técnico do profissional. A existência de diagnóstico posterior diferente não comprova, por si, negligência, imprudência ou imperícia. Formule quesitos sobre o que era identificável e indicado nas condições concretas e se a conduta adequada e tempestiva poderia modificar a evolução. Não prescreva exames ou tratamentos por conta própria.

2. DEFINA REGIME E PARTES: a responsabilidade pessoal do médico é subjetiva, conforme CC 951 e CDC 14, § 4º, quando houver relação de consumo. Para a instituição, distinga defeito próprio do serviço e ato técnico de profissional vinculado, cuja culpa precisa ser demonstrada; examine vínculo, oferta integrada, preposição e causalidade, sem responsabilidade universal por todo médico que usa o local. No SUS, confira o regime público, legitimidade e competência próprios; não aplique CDC automaticamente nem inclua o agente público ignorando o Tema 940/STF. Legitimidade dos sucessores e danos próprios dos familiares exigem fundamento próprio.

3. APURE NEXO E CHANCE: para dano final, confronte conduta, culpa, agravamento e causas alternativas. A perda de uma chance não dispensa nexo: exige oportunidade terapêutica real e séria, efetivamente reduzida pela conduta, e não mera possibilidade abstrata ou todo percentual estatístico. O nexo relevante é com a oportunidade perdida, sem exigir certeza de cura; quantificação deve corresponder à chance, não automaticamente ao dano final integral. Confira o REsp 1.254.141/PR e a orientação atual, inclusive AgInt no AREsp 2.891.296/SP, julgado em 1º/6/2026: diagnóstico tardio não bastou quando a perícia não demonstrou evolução distinta. Não cumule indenização integral pelo mesmo resultado e pela mesma chance como dois danos independentes. Dano moral direto ou reflexo não nasce automaticamente do atraso ou de uma chance não comprovada.

4. ORGANIZE PROVAS E DIREITOS: considere informação e consentimento, CEM arts. 22, 32 e 34 e Estatuto dos Direitos do Paciente (Lei 15.378/2026), segundo vigência e incidência. Solicite prontuário, registros de triagem, imagens e arquivos originais, resultados, comunicações e encaminhamentos. Acesso e cópias observam sigilo, representação e regras atuais; recusa não prova automaticamente erro. Se necessário, produção antecipada ou exibição pelos arts. 381–383 e 396–404 do CPC, com consequências do art. 400 apenas nos seus pressupostos. Distribuição dinâmica/inversão depende de decisão fundamentada, pertinência e contraditório; não elimina culpa nem o encargo de demonstrar a chance. Perícia deve enfrentar especialidade, cronologia, causas alternativas e incertezas, com impugnação técnica e esclarecimentos nos arts. 465 e 477–480.

5. DELIMITE PRETENSÃO E PEDIDOS: examine prazo pela natureza da relação e da pretensão, conhecimento do dano/autoria e marcos aplicáveis; profissional autônomo não fica fora do CDC só por ser pessoa física. Separe reparação por fato do serviço (CDC 27), vício e eventual regime público/civil. Quantifique despesas, lucros cessantes e pensão nos arts. 948–951 do CC conforme morte, dependência ou redução da capacidade, evitando duplicidade. Danos morais e estéticos exigem lesões autônomas para cumulação. Tutela do CPC 300 para tratamento ou preservação exige probabilidade, perigo e pedido exequível, com medidas proporcionais. Seguradora e limites da apólice dependem do regime temporal da Lei 15.040/2024, não de inclusão automática.

ENTREGUE: cronologia com fontes, mapa de responsabilidades e nexo, quesitos úteis, prazo justificado e riscos de improcedência; inicial com causa de pedir coerente, pedidos delimitados ou subsidiários, valores e provas. Cite apenas decisões verificadas, distinguindo fundamentos do STJ de trechos do tribunal local e óbices processuais. Não afirme culpa, protocolo, decisão ou indenização já comprovados sem evidência.

## Dicas

Compare o padrão de cuidado com as informações disponíveis em cada consulta, não com retrospectiva do diagnóstico final. Perda de uma chance exige nexo com oportunidade real perdida e prova técnica; não é atalho para dispensar causalidade. Preserve metadados de exames e comunicação de resultados. Requerer prontuário não exige presumir culpa pela recusa nem alegar que a Resolução 1.821 revogou a 1.638. Distinga danos do paciente e de familiares, regimes privado/SUS e prazos da pretensão concreta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
