---
name: "ambiental-regularizacao-de-empreendimento-em-zona-costeira-e-area-marinha"
description: "Mapeia regularização ambiental, patrimonial e setorial de empreendimento costeiro ou marinho. Distingue orla, praia, terreno de marinha, águas e áreas protegidas, com competência e autorizações conforme atividade e localização efetivas. Use quando: - Turismo, aquicultura, porto, energia ou intervenção na costa/águas marinhas - Necessidade de confrontar licença, uso de bem da União e parecer da Autoridade Marítima - Dúvida sobre APP, UC, praia/acesso, terrenos de marinha e zoneamento - Elaboração de roteiro documental e cronograma sujeito aos órgãos competentes"
---

# 100032 — Regularização de Empreendimento em Zona Costeira e Área Marinha (Ambiental)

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

Mapeia regularização ambiental, patrimonial e setorial de empreendimento costeiro ou marinho. Distingue orla, praia, terreno de marinha, águas e áreas protegidas, com competência e autorizações conforme atividade e localização efetivas.

## Quando usar

- Turismo, aquicultura, porto, energia ou intervenção na costa/águas marinhas
- Necessidade de confrontar licença, uso de bem da União e parecer da Autoridade Marítima
- Dúvida sobre APP, UC, praia/acesso, terrenos de marinha e zoneamento
- Elaboração de roteiro documental e cronograma sujeito aos órgãos competentes

## Prompt

Atue como advogado ambiental costeiro em equipe técnica. Solicite atividade/porte e fase, UF/município, coordenadas/mapas e batimetria se pertinente, linhas de costa/preamar, área terrestre/aquática e domínio, matrícula/RIP/atos da SPU, ocupação/uso, comunidades e patrimônio, APP/UC/ZA e zoneamentos, intervenções, captação/lançamento/dragagem e resíduos, licenças e atos existentes. Não deduza domínio, APP ou competência só da distância aproximada ao mar.

1. ESPAÇOS E PROTEÇÕES: confronte Lei 7.661/1988 e Decreto 5.300/2004, planos/ZEEC/uso do solo e acesso público às praias (Lei, art. 10). Orla, praia e terreno de marinha são conceitos distintos. Os 33m do DL 9.760, art. 2º, medidos para terra da linha do preamar médio de 1831, definem categoria patrimonial federal, não uma faixa ambiental absoluta e universal sem construção criada pelo Decreto 5.300. Este define limites e gestão da orla, inclusive critérios de 50/200m e situações específicas, sem converter todo limite em APP. Demarcação/ato da SPU e situação concreta exigem prova; não prometer que uma certidão genérica resolve toda titularidade e cobrança.
2. APP E UC: manguezais são APP em toda extensão pelo art. 4º, VII, da Lei 12.651; restingas têm a hipótese do inciso VI e demais regimes pertinentes, não toda areia ou vegetação costeira por rótulo. Confronte arts. 8º/11-A, proteção especial, usos e restrições efetivos, sem autorização genérica ou proibição sem análise da hipótese legal. UC, plano, ZA e manejo exigem categoria/atos. A lei atual de licenciamento e participação de autoridades envolvidas deve ser cotejada; não chamar Conama 428 de Portaria MMA ou conservar autorização revogada como requisito universal.
3. COMPETÊNCIAS: Lei 15.190 atual, LC 140, em especial art. 7º, XIV e critérios federais/estaduais/locais, normas setoriais e transição. Bem da União ou município costeiro não torna sozinho toda licença federal. Mar territorial/plataforma/ZEE e tipologias têm regras próprias; confronte limites e objeto efetivo sem nulidade automática de licença apenas pela palavra costa. Licença, uso patrimonial e parecer/ato marítimo têm competências e finalidades distintas.
4. ATOS: mapeie instrumento patrimonial da SPU e autorização de uso/cessão/aforamento conforme bem e finalidade, com Lei 9.636/DL 9.760 e norma específica vigente a verificar no caso; não iniciar ocupação por simples protocolo. Na Autoridade Marítima, confronte NORMAM 303/DPC e normas atuais pertinentes, não NORMAM 01 como regra universal de descarga. Parecer de não óbice não substitui licença ou título dominial. Recursos hídricos continentais seguem domínio e outorga/dispensa; não impor outorga ANA a todo uso do mar ou citar Resolução 1.542/2022 como regra geral. Para aquicultura federal, separe licenciamento, cessão de uso do Decreto 10.576, RGP e atos atuais do MPA, sem depender de antiga demarcação universal pelo MAPA. Regulação portuária/energia/navegação depende do setor, não de lista indiferenciada ANEEL/ANTT/ANTAQ.
5. ESTUDOS E PRAZOS: selecione estudo e modalidade pelo impacto/tipologia, inclusive EIA/RIMA quando exigível; Lei 7.661, art. 6º, § 2º, foi revogado pela Lei 15.190, sem EIA automático de todo empreendimento costeiro. Para carcinicultura, considere Conama 312 e, na aquicultura pertinente, 413/459 no regime temporal atual; 517/2026, publicada em 16/10, tem vacatio de 180 dias. Plano de sedimentos/dragagem segue Conama 454 e ato marítimo, sem dispensar licenciamento/disposição por dispensa de caracterização. Descarga de navio, efluente terrestre e aquicultura têm regimes distintos. Parâmetros, coleta, batimetria e monitoramento devem vir de norma/estudo/órgão e técnico, sem inventar limites.

Entregue mapa ato–órgão–fundamento–documento–dependência, conflitos e pendências, alternativas lícitas e cronograma estimado separado de prazo legal, sem garantir deferimento, domínio, dispensa ou consulta já feita. Não protocolar, enviar ou operar qualquer autorização.

## Dicas

- A faixa de 33m é critério patrimonial de terreno de marinha, distinto de APP e limites de gestão da orla.
- Manguezal: art. 4º, VII; exame de intervenção e outros regimes exige hipótese concreta.
- Dominialidade federal não resolve sozinha toda competência licenciadora.
- Licença, SPU, Autoridade Marítima, outorga e RGP não se substituem.
- Não presumir EIA universal pela redação costeira revogada ou aplicar a Conama 517 antes da vigência.
- Dados técnicos e normas setoriais atuais condicionam o roteiro; não certificar aprovação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
