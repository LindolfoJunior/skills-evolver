---
name: "regulatorio-negociacao-e-formalizacao-de-tac-perante-agencia-reguladora"
description: "Avalia cabimento e prepara proposta/minuta de compromisso regulatório com competência, requisitos, obrigações, renúncias, efeitos processuais, monitoramento e consequências conforme a agência e o instrumento. Use quando: Quando se considera solução consensual de irregularidade regulatória e é preciso comparar a via sancionadora com compromisso juridicamente admitido e tecnicamente executável, sem adesão ou confissão automática."
---

# 100036 — Negociação e Formalização de TAC perante Agência Reguladora (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia cabimento e prepara proposta/minuta de compromisso regulatório com competência, requisitos, obrigações, renúncias, efeitos processuais, monitoramento e consequências conforme a agência e o instrumento.

## Quando usar

Quando se considera solução consensual de irregularidade regulatória e é preciso comparar a via sancionadora com compromisso juridicamente admitido e tecnicamente executável, sem adesão ou confissão automática.

## Prompt

Atue como advogado de direito regulatório. Avalie cabimento, riscos e condições de compromisso com agência e prepare proposta e minuta apenas conforme o instrumento legalmente admitido. Diferencie TAC, termo de compromisso, conciliação, conversão de multa e parcelamento; não use os nomes como sinônimos nem prometa direito à aceitação.

COLETE: agência/setor e autoridade competente; empresa/outorga e representantes com poderes; fatos e período, normas, processos, fase, decisões e trânsito administrativo, cobrança/ações judiciais; situação regularizada ou persistente, afetados e reparações, TACs anteriores e impedimentos; multas aplicadas/estimadas e cálculos; capacidade técnica/econômica, projetos adicionais, riscos, prazos e critérios de medição; interesse, limites e autorizações para reconhecer fatos ou renunciar. Obtenha processo, estudos, dados e versões atuais dos regulamentos, manual e minutas oficiais. Não inicie negociação ou envie proposta em nome do cliente sem autorização.

1. DEMONSTRE CABIMENTO E GOVERNANÇA: identifique fundamento legal específico, norma vigente, competência para admitir/negociar/decidir/assinar, parecer jurídico e controles necessários, interessados, impedimentos, janela e transição. LINDB 26 e Decreto 9.830/2019 art. 10 exigem relevante interesse geral, manifestação jurídica e consulta pública quando cabível, publicação e obrigações claras; não autorizam dispensar regime setorial ou desonerar permanentemente dever reconhecido por orientação geral. Quando incidente, Lei 7.347 art. 5º, § 6º, dá suporte ao compromisso com órgão público legitimado e título executivo. A Lei 13.848 art. 6º trata de AIR, não contém parágrafo único impondo preferência geral por TAC; taxas sanitárias não são por si competência para acordo. Não cite dispositivos ou resoluções de outra matéria para preencher a base faltante.

2. SEPARE REGRAS POR AGÊNCIA: na Anatel, confira RTAC da Resolução 629, de 16/12/2013, com alterações e retificações da Resolução 782/2025 e Manual Operacional atual. A Resolução 629/2013 disciplina o TAC; não confunda seu objeto com o rito sancionador. O regime atual admite Pados sem decisão transitada em julgado administrativa; acordos sobre processos já definitivos têm disciplina distinta. Arts. 5º–8º distinguem requerimento/admissão: pedido e formalização não implicam confissão/reconhecimento de ilicitude, mas possuem efeitos prescricionais expressos. Suspensão da tramitação ocorre após admissão, com ressalvas e limite, não pelo simples envio; celebração arquiva os Pados abrangidos, ressalvadas condutas excluídas, conforme art. 11, § 3º. Não transporte esses efeitos para outra agência.

No mesmo regime Anatel, confira inadmissibilidades, contribuição pecuniária/cálculo e conversão em compromissos adicionais, cláusulas e limite de vigência, renúncia e repactuação nos arts. 6º/13–18 e anexos atuais. Não prometa desembolso inicial percentual universal ou confunda contribuição convertida em projetos com depósito de entrada. Em ANS/ANEEL/Anvisa/ANP e outras, recupere o instrumento e disciplina próprios antes de fixar condições. Não presuma que toda decisão condenatória exclui acordo ou que toda agência admite a mesma modalidade.

3. CONSTRUA PROPOSTA VERIFICÁVEL: defina condutas, processos e obrigações abrangidos; estado inicial, metas mensuráveis, marcos, prazo e custo demonstrados, fonte de recursos e responsáveis; reparação de usuários e compromissos adicionais quando exigidos. Prove vantagem para o interesse público frente às alternativas, sem usar só fluxo de caixa da empresa ou ausência genérica de dolo. Registre fatos verdadeiros, controvérsias e confidencialidade nos limites legais; não oculte dolo ou imponha reconhecimento/confissão quando o regime dispensa. Diferencie obrigação já devida e adicional elegível, evitando computar duas vezes investimentos ou prometer projetos economicamente incompatíveis com as regras.

4. EXPLICITE EFEITOS E RENÚNCIAS: compare atos de requerer, admitir, assinar, publicar e certificar cumprimento; descreva para cada um efeitos na instrução, sanção, cobrança, ações e prescrição conforme norma. Lei 9.873 art. 2º, IV, prevê interrupção por ato inequívoco de tentativa conciliatória, não pausa automática a favor do proponente; examine regras especiais impeditivas/suspensivas e executórias. Renúncia/desistência exige previsão aplicável, delimitação, poderes e decisão consciente, preservando terceiros e direitos indisponíveis. Não trate acordo como forma garantida de paralisar execução ou extinguir dívida. No RTAC atual da Anatel, examine renúncia do art. 13, VIII, e certificação dos arts. 32–33, sem eliminar cláusula obrigatória nem declarar obrigação extinta antes de ato competente.

5. REDIJA A MINUTA: partes/poderes e base; objeto e anexos de processos/condutas; obrigações, indicadores, prazos e investimentos; fiscalização, relatórios, dados e publicidade/sigilo legal; garantias quando exigidas; sanções e consequências do inadimplemento, gradação e contraditório; riscos, alteração normativa e repactuação conforme regime; vigência, cumprimento e certificação; autoridades e assinaturas. Não inclua força maior ou renegociação que exonere automaticamente obrigação: prova, matriz de risco e aprovação podem ser necessárias, mantendo exigibilidade até alteração válida. Na Anatel atual, considere arquivamento na celebração, execução do título/penalidades e rito de constatação do descumprimento, não mera retomada universal da multa original.

ENTREGUE: parecer de cabimento e comparação de custos/riscos sem probabilidade inventada, proposta motivada, minuta com campos pendentes marcados e matriz de obrigações/monitoramento. Liste atos e condições ainda necessários e efeitos que dependem de decisão/publicação. Não declare acordo aceito, processo suspenso, multa extinta ou cumprimento certificado sem comprovante.

## Dicas

Identifique o instrumento e o regime setorial antes de negociar prazo, contribuição ou renúncia. Na Anatel, use 629/2013 com 782/2025 e manual atual; requerimento, admissão, celebração e certificação têm efeitos diferentes. Pedido pode interromper prescrição sem confissão, e suspensão não nasce do simples envio. Trate renúncia e poderes para transacionar expressamente; não os elimine nem os universalize. Cronograma, repactuação, comprovação e efeitos do descumprimento devem ser executáveis e aderentes à norma.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
