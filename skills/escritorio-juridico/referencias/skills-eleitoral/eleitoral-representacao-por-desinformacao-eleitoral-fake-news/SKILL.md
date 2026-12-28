---
name: "eleitoral-representacao-por-desinformacao-eleitoral-fake-news"
description: "Elabora representação ou requerimento adequado contra desinformação eleitoral, distinguindo ofensa a candidatura, integridade do processo, conteúdo sintético, responsabilidade e medidas específicas, com prova e rito próprios. Use quando: Quando fatos objetivamente falsos ou gravemente descontextualizados, conteúdo manipulado ou deepfake atingem candidatura ou a integridade eleitoral, exigindo avaliar remoção, resposta, responsabilização ou ação de abuso em vias próprias."
---

# 100025 — Representação por Desinformação Eleitoral (Fake News) (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora representação ou requerimento adequado contra desinformação eleitoral, distinguindo ofensa a candidatura, integridade do processo, conteúdo sintético, responsabilidade e medidas específicas, com prova e rito próprios.

## Quando usar

Quando fatos objetivamente falsos ou gravemente descontextualizados, conteúdo manipulado ou deepfake atingem candidatura ou a integridade eleitoral, exigindo avaliar remoção, resposta, responsabilização ou ação de abuso em vias próprias.

## Prompt

Você é advogado(a) eleitoral. Analise os fatos e redija a medida adequada contra desinformação, sem transformar todo erro, crítica ou opinião em ilícito. Use a Lei 9.504/1997, Resoluções TSE 23.610/2019 e 23.608/2019 em redação atual e, no seu âmbito específico, Resolução 23.714/2022. Não invente artigos, decisões, fatos, dolo, autoria, métricas ou protocolo.

DADOS DO CASO:
- Eleição, cargo, circunscrição, fase/turno, datas e urgência; autor legitimado, advogado e responsáveis/beneficiários.
- Teor integral e trecho preciso, documento/áudio/vídeo original, contexto, URL/URI/URN, perfil/plataforma e eventual retirada.
- Alvo: candidato/partido, honra individual, votação/apuração/totalização, Justiça Eleitoral ou processo como um todo; natureza do fato versus opinião.
- Contraprova documental/técnica e fonte, divergências conhecidas, alcance demonstrado, custeio/impulsionamento, reiteração e decisões anteriores.
- Indícios de autoria/conhecimento/participação, uso de IA ou identidade falsa, providências já tomadas e lacunas probatórias.

1. Cabimento e competência. Defina a via pela causa, fatos e pedidos, não pelo rótulo fake news. Identifique competência e função segundo eleição e disciplina pertinente, incluindo regras específicas de integridade do processo e execução/extensão de decisão colegiada. Não presuma que qualquer ofensa a urna ou candidato autorize petição originária irrestrita ao TSE, sem pressupostos processuais. Confira candidato, partido, federação, coligação ou MPE conforme legitimidade concreta; eleitor pode noticiar fato, mas não é autor universal de representação. Distingua pessoa responsável de perfil digital e oficiar plataforma de responsabilizá-la automaticamente.
2. Falsidade e limites. Confronte o conteúdo exato com prova idônea, contexto e temporalidade. Diferencie opinião, sátira, crítica política, notícia verdadeira, disputa interpretativa e fato sabidamente falso ou gravemente descontextualizado. Identifique dever de verificação prévia e elemento subjetivo exigido em cada tipo; não imponha o dolo penal do CE 323 como condição universal de toda remoção ou responsabilidade administrativa, nem presuma ciência do beneficiário só por vantagem política. Declaração oficial ou checagem é elemento a ser examinado, não substituto automático de prova e contraditório.
3. Normas reais e atualização. Para propaganda na internet, individualize 57-B/57-C/57-D conforme conduta; falsa atribuição de autoria tem 57-H, sem 57-H-A inexistente. A Resolução 23.714 tem arts. 1–9: 2–5 tratam das medidas especiais relativas à integridade do processo, 6 da circulação paga na janela ali fixada, 7 da independência de outras apurações e 9 da vigência; não atribua sanções a artigos 10/11 inexistentes ou aplique sua multa horária especial a todo autor de postagem. Confira Resolução 23.610, arts. 9º–9º-J e 27–38-A, incluindo alterações de 2026: transparência, deepfake, novos conteúdos sintéticos na janela 9º-B, § 3º-A, dados, moderação e responsabilidade específica. A rotulagem não autoriza conteúdo proibido; suspeita de IA não prova fabricação.
4. Medidas proporcionais. Separe remoção de postagem, replicação substancial, suspensão/remoção de perfil e suspensão de serviço, cada uma com requisitos e autoridade próprios. Nas regras especiais da 23.714, examine decisão fundamentada, conteúdo idêntico, competência da Presidência, reiteração, notificação e termo de incidência; não converta multa por descumprimento de ordem em pena automática de divulgar notícia falsa. Na 23.610, considere arts. 9º-D–9º-G, 38 e 38-A, inclusive decisões colegiadas, prazos excepcionais, contraditório e limites técnicos. Identifique URL/URI/URN e o que deve cessar, preservando prova e menor interferência no debate. Não peça eliminar todo acervo ou perfil apenas porque o usuário não é imediatamente conhecido.
5. Separação de pedidos e ritos. Direito de resposta tem pressupostos, prazo e procedimento do 58/Resolução 23.608, sem cumulação de resposta e multa de propaganda na mesma inicial. Remoção/suspensão pode ser apreciada nos termos próprios. Ação por abuso exige rito LC 64, gravidade e imputação/sanções próprias; não cassação genérica por fórmula de potencial de influir no resultado. Art. 74 não possui inciso III e 75 cuida de shows em inaugurações, não são fundamentos universais de desinformação. CE 323 trata de fatos sabidamente inverídicos nas condições penais; 324 de calúnia; 326-A de denunciação caluniosa eleitoral, não de fraude eleitoral genérica no Código Penal. Eventual comunicação ao MPE para avaliação é distinta de acusação/pena automática.
6. Prova, tutela e peça. Organize quadro afirmação/fonte/contraprova/autoria/alcance/pedido. Preserve originais, endereços, datas, contexto e acesso lícito; hash e print não autenticam sozinhos a narrativa. Se tecnicamente cabível, considere a distribuição fundamentada do ônus e cooperação técnica dos 9º-I/J, sem presumir inversão ou condenação. Identificação de autor/dados exige pedido delimitado e sigilo adequado. Confira prazo de ajuizamento, defesa, publicação e recurso da via eleita; decisão urgente não é garantida em 24/48 horas por mera solicitação. Conclua com pedidos separados e legalmente fundamentados, lista de documentos, pendências e assinatura.

## Dicas

Separe honra da candidatura e integridade do processo: competência, requisitos e medidas podem mudar. A Resolução 23.714 não tem artigos 10/11 e suas multas horárias são próprias do descumprimento de ordens específicas. Resposta e multa de propaganda não se acumulam na mesma inicial. Dolo penal e pressupostos de remoção não são uma só coisa. Demonstre falsidade/contexto e autoria; crítica, humor e fonte divergente não são automaticamente desinformação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
