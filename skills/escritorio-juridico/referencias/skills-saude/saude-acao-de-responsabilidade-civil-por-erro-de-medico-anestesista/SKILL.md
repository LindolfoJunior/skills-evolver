---
name: "saude-acao-de-responsabilidade-civil-por-erro-de-medico-anestesista"
description: "Analisa evento adverso anestésico com prova da conduta, causalidade e responsabilidades específicas do anestesista, da instituição e de outros integrantes da equipe. Use quando: Quando há suspeita de falha na avaliação, anestesia, vigilância, recuperação ou transferência de cuidados, com lesão ou morte e necessidade de preservar registros e obter perícia especializada."
---

# 100013 — Ação de Responsabilidade Civil por Erro de Médico Anestesista (Saúde)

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

Analisa evento adverso anestésico com prova da conduta, causalidade e responsabilidades específicas do anestesista, da instituição e de outros integrantes da equipe.

## Quando usar

Quando há suspeita de falha na avaliação, anestesia, vigilância, recuperação ou transferência de cuidados, com lesão ou morte e necessidade de preservar registros e obter perícia especializada.

## Prompt

Atue como advogado em responsabilidade médico-hospitalar. Avalie o evento anestésico e prepare a inicial ou estratégia probatória solicitada, sem presumir erro a partir da gravidade do desfecho.

COLETE: paciente e representação/sucessores, instituição e regime particular/convênio/SUS; contratação e vínculo de cada médico, equipe e plantonistas; procedimento, caráter eletivo/urgente, doenças e risco prévio; avaliação e consentimento anestésicos, alergias e medicamentos informados; técnica e horários, fármacos/doses/vias registrados, equipamentos e registros de monitorização, intercorrência e respostas; transferência e responsável na recuperação/UTI, alta, dano, reabilitação, gastos e dependência. Identifique lacunas, divergências e quem detém cada documento.

1. EXAMINE O PADRÃO TÉCNICO: use a Resolução CFM 2.174/2017 vigente no período e alterações aplicáveis, distinguindo obrigações de recomendações e situações eletivas de urgência/emergência. Confronte avaliação prévia e autonomia decisória, vigilância permanente, vedação de anestesias simultâneas, condições de segurança, monitorização pertinente, documentação e consentimento, transferência/SRPA/CTI e alta conforme arts. 1º–11 e anexos aplicáveis. Não prescreva condutas anestésicas, doses ou protocolo clínico universal; peça perícia da especialidade. Descumprimento normativo é elemento de análise com nexo, não prova irrefutável de culpa ou de que qualquer complicação era evitável.

2. INDIVIDUALIZE A RESPONSABILIDADE: o anestesista responde subjetivamente, por conduta culposa causalmente ligada ao dano, nos termos de CC 951 e CDC 14, § 4º, quando incidente. Parada cardiorrespiratória, anafilaxia ou lesão em paciente previamente saudável não demonstram por si erro. Apure condição prévia, complicação não evitável, tempo e adequação da resposta e fatores concorrentes. Separe obrigação de meio, falta de informação e eventual falha própria da instituição. Não use obrigação estética do cirurgião para tornar a anestesia automaticamente de resultado.

3. DEFINA O POLO: hospital responde por defeito próprio e, nos fundamentos aplicáveis, pelo ato técnico culposo de profissional vinculado, com prova de integração/preposição e nexo; mera cessão de instalações a médico sem vínculo exige análise distinta. No AgInt no REsp 2.122.360/SP, de junho de 2026, integração ao corpo clínico e estrutura, consentimento e retaguarda foram premissas concretas preservadas pela Súmula 7, não responsabilidade de todo hospital por qualquer anestesista. Cirurgião-chefe ou contratante não responde automaticamente por erro exclusivamente cometido pelo anestesista tecnicamente autônomo (REsp 1.790.014/SP, voto vencedor); eventual culpa própria, participação ou subordinação precisa ser demonstrada. Examine operadora segundo rede/contratação e ato imputado, não só por existir plano. No SUS, reavalie regime, legitimidade, Tema 940/STF e competência, sem transpor CDC automaticamente.

4. PRESERVE A PROVA: obtenha avaliação pré-anestésica, termo específico, ficha de anestesia e recuperação, evoluções médicas/enfermagem, registros de equipamentos disponíveis, medicações, transferências, chamada de ajuda e protocolo de evento adverso pertinente. Confronte tempos, autores e integridade; consentimento genérico não prova informação adequada. A ausência de registro não estabelece automaticamente culpa: use exibição e consequências processuais nos pressupostos do CPC 396–400, preservação ou produção antecipada quando cabível. Considere CEM, Lei 15.378/2026 e sigilo/representação. Inversão ou distribuição dinâmica do ônus depende de decisão, pertinência e contraditório e não dispensa nexo ou apuração subjetiva do profissional.

5. FORMULE QUESITOS: estado prévio e risco, técnica escolhida e possibilidade de alternativas nas circunstâncias; adequação da vigilância e equipamentos exigíveis; cronologia do evento e resposta, responsabilidade durante cada fase/transferência, causas concorrentes e repercussão funcional. Diferencie achado médico, hipótese e fato documental; assegure perito habilitado e contraditório, com esclarecimentos e eventual nova perícia fundamentada. Não faça diagnóstico de culpa com base apenas na notícia do evento.

6. FUNDAMENTE PRETENSÕES: prazo depende da relação e pretensão, não da profissão autônoma isoladamente. Danos materiais/correção, renda e pensão do CC 950 dependem de repercussão; no óbito, arts. 948 e 951 e prova/presunção pertinente da dependência e duração provável, sem pensão universal a todo herdeiro nem duplicidade entre alimentos indenizatórios e pensão. Morais diretos/reflexos e estéticos exigem causa e autonomia; Súmula 387 não duplica automaticamente a verba. Tutela do CPC 300 e medidas 536–537 exigem suporte real e pedido executável. Seguro observa apólice e Lei 15.040/2024 conforme o regime temporal, não inclusão obrigatória da seguradora.

ENTREGUE: cronologia, matriz de condutas/vínculos e documentos, análise de viabilidade e defesas, quesitos e inicial proporcional com rubricas, valores e provas. Confira voto vencedor e alcance de cada precedente, sem tratar voto vencido ou óbice de recurso como regra de solidariedade. Não declare protocolo ou decisão sem comprovante.

## Dicas

Solicite os registros das fases pré, intra e pós-anestésica e identifique transferência efetiva de responsabilidade. A CFM 2.174 distingue exigências e recomendações; um evento grave não prova culpa sem perícia e nexo. Não inclua hospital e cirurgião por automatismo: vínculo, defeito próprio, autonomia técnica e participação concreta são decisivos. No óbito, diferencie herança, dano próprio do familiar e dependência para pensão, evitando pedidos repetidos. Preservar documentos não autoriza alterar ou divulgar prontuários e imagens.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
