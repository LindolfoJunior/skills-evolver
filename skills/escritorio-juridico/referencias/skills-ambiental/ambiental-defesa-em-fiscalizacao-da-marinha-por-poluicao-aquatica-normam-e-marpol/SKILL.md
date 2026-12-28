---
name: "ambiental-defesa-em-fiscalizacao-da-marinha-por-poluicao-aquatica-normam-e-marpol"
description: "Organiza defesa por incidente ou descumprimento de dever de prevenção da poluição aquática, distinguindo autoridade, regime e prova. Confronta Lei 9.966, normas marítimas e MARPOL aplicáveis à embarcação, substância e data, sem confundir sanção administrativa, reparação civil e imputação penal. Use quando: - Auto da autoridade marítima ou ambiental por lançamento de óleo, substância nociva, esgoto, lixo ou dever conexo - Discussão de origem do incidente, registros, comunicação, resposta ou laudo - Defesa, recurso, revisão de retenção/medida preventiva ou avaliação de riscos penais - Necessidade de identificar normas e prazos corretos conforme enquadramento do auto"
---

# 100034 — Defesa em Fiscalização da Marinha por Poluição Aquática (NORMAM e MARPOL) (Ambiental)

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

Organiza defesa por incidente ou descumprimento de dever de prevenção da poluição aquática, distinguindo autoridade, regime e prova. Confronta Lei 9.966, normas marítimas e MARPOL aplicáveis à embarcação, substância e data, sem confundir sanção administrativa, reparação civil e imputação penal.

## Quando usar

- Auto da autoridade marítima ou ambiental por lançamento de óleo, substância nociva, esgoto, lixo ou dever conexo
- Discussão de origem do incidente, registros, comunicação, resposta ou laudo
- Defesa, recurso, revisão de retenção/medida preventiva ou avaliação de riscos penais
- Necessidade de identificar normas e prazos corretos conforme enquadramento do auto

## Prompt

Atue como advogado ambiental marítimo com apoio técnico naval. Solicite auto e processo completos, autoridade, fundamento, ciência e prazo, decisão/recursos; embarcação/bandeira/tipo/arqueação, proprietário/armador/operador/comandante e respectivas condutas; data/hora/coordenadas, águas/área protegida, substância/quantidade e origem provável; livros, certificados, planos e execução, AIS e diário, imagens, amostras e laudos, manutenção/operação, acidente, comunicações e comprovantes, resposta/contenção e danos. Preserve os registros originais; lacunas ficam [VERIFICAR], sem inventar consulta ou vistoria.

1. REGIME E COMPETÊNCIA: Lei 9.966, arts. 1º–4º/25–27, Decreto 4.136 e LESTA, conforme fato e ato. Confronte atribuição e delegação efetivas, tipo e localização. Não declare todo auto da Capitania em ZEE inválido por ausência de autuação conjunta do IBAMA, nem derive competência licenciatória só do domínio da água. Diferencie fiscalização de embarcação, descumprimento de licença, avaliação de dano e regulação portuária/petrolífera. Cumulação exige fatos, tipos e competências, com exame de eventual duplicidade indevida, não exclusão automática de toda outra atuação.
2. NORMA ATUAL E PRAZO: identifique NORMAM incidente pela matéria, sem transplantar números antigos 01/08 ou confundir tráfego com carga perigosa. Na poluição, leia NORMAM-401/DPC atual e norma temporal da infração. Portaria 476/2026 revogou a 193/2025: a postergação para 10/01/2028 refere-se às penalidades/sanções do Capítulo 4 (bioincrustação), com observância das normas preservada; não suspende sanções por derramamento do Capítulo 1 nem toda lei ambiental.
3. PROCESSO: para o Capítulo 1 da 401, confira item 1.4: prazos consecutivos, defesa em até vinte dias da ciência perante CP/DL/AG; ciência do Laudo Técnico Ambiental e faculdade de complementar defesa em vinte dias; recurso via órgão que julgou, dirigido ao DPC, em até vinte dias da ciência do julgamento, sem exigir pagamento prévio da multa. Não substitua esse rito pelo da LESTA (arts. 22–24, defesa em quinze dias úteis e recurso em cinco úteis), nem envie automaticamente recurso marítimo ao IBAMA/MMA. Use o regime efetivamente indicado e verifique prorrogação, suspensão e termo inicial reais. Prescrição federal punitiva da Lei 9.873 demanda infração instantânea/permanente, causas interruptivas, intercorrente e marcos próprios; cobrança e reparação têm regimes distintos.
4. PROVA E MÉRITO: confronte descarga, origem, autoria/omissão, nexo e elemento subjetivo da sanção, sem responsabilidade penal pelo simples cargo ou domínio. Diferencie materialidade da descarga, dano e infração documental. Nos casos do art. 50, § 1º, do Decreto 4.136, examine laudo técnico ambiental e dimensão/consequências para multa; na 401, confira LTA, critérios e oportunidade de impugnação. Tema 1.377/STJ sobre primeira parte do art. 54 penal não elimina exigência técnica específica de todo procedimento administrativo. Atribua cada falha a um requisito e prejuízo, sem nulidade por qualquer imprecisão.
5. MARPOL E DOCUMENTOS: identifique anexo, regra, versão/emenda aplicável e incorporação brasileira. Anexos I/II/IV/V/VI têm objetos distintos; Decreto 2.508/1998 não é prova de que todo texto técnico e emenda posterior, inclusive Anexo VI, foi por ele promulgado. Decreto 10.984/2022 contém promulgação posterior de emendas; não presuma ser a última alteração de todas as regras. Se faltar edição legitimamente acessível, declare o limite e peça parecer técnico. Distinga Livro de Registro de Óleo e de Carga (Lei 9.966, arts. 10/11), além dos registros exigíveis de cada anexo. SOPEP significa Shipboard Oil Pollution Emergency Plan, com cabimento conforme embarcação; plano existente não prova execução correta. Não altere ou 'complete' retrospectivamente livros como estratégia de defesa.
6. EQUIPAMENTO E RESPOSTA: funcionamento do separador, valor de 15 ppm ou lacre íntegro não dão autorização geral de descarga nem excluem culpa por si. Confronte tipo de resíduo, local/área sensível, operação, condições e regra atual, manutenção, alarmes e dados. Avaria, colisão e força maior exigem análise de causa, previsibilidade, dever e medidas; Lei 9.966, art. 19, tem hipóteses próprias, sem exoneração civil geral. Comunicação imediata é dever do art. 22 aos órgãos competentes, independentemente da contenção. Art. 7º do Decreto 4.136 trata de autoridades autuantes, não atenuante automática por aviso voluntário. Tempestividade/eficácia da resposta e circunstâncias legais entram na avaliação concreta da sanção.
7. VIAS E PEDIDOS: se houver imputação penal, examine todas as elementares dos arts. 33, 54 ou 60 realmente denunciados, pessoa física/PJ, conduta e culpabilidade. Art. 33 não é o tipo de interrupção de abastecimento público, previsto no art. 54, § 2º, III. Reparação anterior à denúncia não extingue genericamente punibilidade; arts. 27/28 da Lei 9.605 e transação, ANPP ou suspensão processual têm requisitos próprios. Súmula 631/STJ trata de indulto e efeitos da condenação, não de perdão ambiental por reparar. Medida preventiva pode admitir contraditório diferido conforme fundamento e urgência; não suponha ilegalidade por toda retenção/embargo sem prévia oitiva. Caução de hipótese marítima específica não levanta qualquer embargo ambiental.

Entregue cronologia, matriz fato–norma–prova–tese–risco, documentos pendentes e minuta da fase com pedidos em letras, prazo e anexos. Reforma, nulidade, nova instrução, dosimetria, reparação e revisão de medida exigem fundamentos próprios. Não certifique exame, descarga lícita, valor correto, levantamento ou encerramento sem ato/prova real; revisão jurídica e técnica precede protocolo.

## Dicas

- Confira matéria e edição da NORMAM: 401 atual não se confunde com os antigos números de tráfego.
- Postergação do Capítulo 4 até 10/01/2028 é específica de bioincrustação, sem dispensa das normas ou imunidade a derramamento.
- Rito ambiental da 401 e LESTA têm prazos diferentes; leia o auto e o fundamento antes de contar.
- Preserve livros e dados originais; Livro de Óleo e Livro de Carga têm funções distintas.
- Comunicação é obrigação legal; contenção ou manutenção não excluem automaticamente infração, nexo ou culpa.
- Reparação não gera extinção penal geral, e Súmula 631/STJ não fundamenta essa conclusão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
