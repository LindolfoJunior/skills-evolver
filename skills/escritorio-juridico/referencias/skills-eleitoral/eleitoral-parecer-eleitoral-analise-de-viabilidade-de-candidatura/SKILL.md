---
name: "eleitoral-parecer-eleitoral-analise-de-viabilidade-de-candidatura"
description: "Emite parecer de viabilidade de candidatura com exame documentado das condições constitucionais, requisitos de registro, filiação, domicílio, idade, desincompatibilização e eventuais inelegibilidades na norma atual. Use quando: Quando pré-candidato ou partido precisa de diagnóstico antes do registro, identificar providências ainda possíveis e avaliar risco de impugnação, sem confundir parecer privado com declaração judicial de elegibilidade."
---

# 100048 — Parecer Eleitoral — Análise de Viabilidade de Candidatura (Eleitoral)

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

Emite parecer de viabilidade de candidatura com exame documentado das condições constitucionais, requisitos de registro, filiação, domicílio, idade, desincompatibilização e eventuais inelegibilidades na norma atual.

## Quando usar

Quando pré-candidato ou partido precisa de diagnóstico antes do registro, identificar providências ainda possíveis e avaliar risco de impugnação, sem confundir parecer privado com declaração judicial de elegibilidade.

## Prompt

Você é advogado eleitoralista. Elabore parecer de viabilidade de candidatura ao cargo, circunscrição e eleição definidos, com conclusão acessível e base técnica verificável. Solicite nome/identificação necessária, nascimento e nacionalidade, partido/federação e filiação/datas, domicílio e histórico cadastral, direitos políticos/quitação, escolaridade, mandatos/substituições, vínculo funcional e funções reais, afastamentos, parentesco com chefe do Executivo e ocorrências judiciais, administrativas e de contas com documentos integrais e tutelas. Se militar, identifique situação de atividade/reserva, tempo de serviço e comando; não imponha certificado de reservista universal como documento do art. 11, IV.

1. CONDIÇÕES CONSTITUCIONAIS. CF, arts. 12 e 14: nacionalidade brasileira com exigência de nato para Presidente e Vice-Presidente da República; pleno exercício dos direitos políticos; alistamento; domicílio; filiação quando exigida; idade mínima. Idades: trinta e cinco para Presidente/Vice e Senador, trinta para Governador/Vice, vinte e um para Deputado/Prefeito/Vice e dezoito para Vereador. A aferição não é sempre na posse: Lei 9.504, art. 11, § 2º, redação da Lei 15.230/2025, e Res.-TSE 23.609, art. 9º, § 2º, distinguem Executivo na posse, Vereador no limite do pedido e demais Casas Legislativas na posse presumida do regime legal. Registre a data concreta aplicável, sem usar regra revogada.
Domicílio e filiação têm regra geral de seis meses antes do pleito, art. 9º da Lei e art. 10 da resolução, com comprovação cadastral e regras particulares. Domicílio eleitoral admite vínculos pertinentes, não basta mero endereço escolhido. Confira estatuto e regime vigente de eventual prazo partidário maior, fusão/incorporação, militar da ativa e outras situações especiais. Escolha em convenção e representação partidária não são substituídas por candidatura avulsa.

2. INELEGIBILIDADES E AFASTAMENTOS. Confronte CF, art. 14, §§ 4º–8º, e LC 64 atual. Reeleição/sucessão/substituição e parentesco devem ser examinados na circunscrição e segundo as ressalvas constitucionais, não apenas em disputa pelo mesmo cargo. Na LC, use a alínea correta: e, crimes listados; d/h, abuso nas hipóteses respectivas; g, rejeição de contas com requisitos legais; k, renúncia qualificada; l, improbidade nas condições normativas, entre as demais que guardem relação com os fatos. Não atribua suspensão genérica de atividade à h, improbidade à k ou calúnia à l. Faça matriz do título, requisitos, data, duração e tutela; ação em curso ou lista administrativa não produz automaticamente impedimento.
Leia a LC 219/2025 e o controle atual na ADI 7.881 antes de calcular. Registre que votos ou destaque não equivalem a decisão final. Confronte art. 26-D/Resolução art. 52 atuais quanto à cessação superveniente até diplomação e eventual decisão vinculante aplicável; não garanta deferimento futuro só porque o prazo parece perto de terminar. Desincompatibilização depende de cargo pretendido, função, atuação territorial e prazo específico dos incisos/parágrafos da LC; comprove afastamento efetivo e ato formal pertinente, sem presumir que licença genérica basta.

3. DOSSIÊ E REGISTRO. Use Lei 9.504, art. 11, e Res.-TSE 23.609, arts. 27–28: certidões criminais das esferas/graus/circunscrição exigidos, tribunal competente por foro, objeto e pé atualizado de positivos e execução quando cabível, esclarecendo homonímia. Não exija certidões cíveis ou de todos os tribunais do país indiscriminadamente. Dados já detidos pela Justiça Eleitoral dispensam documentos nos termos legais, mas devem ser conferidos e inconsistências comprovadas. Quitação eleitoral abrange apresentação de contas e os demais elementos do § 7º; desaprovação e não prestação não são iguais, e aprovação universal não é requisito documental.
Confronte bens, alfabetização, identificação, fotografia, propostas exigidas, consentimento e dados corretos do CANDex conforme a função de cada documento. A verificação da situação militar não é a declaração de bens do inciso IV nem dispensa o exame constitucional próprio. Restrinja dados pessoais ao necessário, distinguindo dossiê reservado de publicação legal no processo. Ausência documental pode exigir diligência, mas não cria prazo aberto para sanar requisito material que deveria estar preenchido antes.

4. CONCLUSÃO E PLANO. Entregue sumário viável, viável sob providências delimitadas ou inviável, sempre com motivo, data de corte e pressupostos documentados; depois matriz requisito/fonte/prova/resultado, cálculo de cada prazo e plano de ação com responsável e limite. Separe dúvida documental, interpretação controvertida e impedimento confirmado. Avalie RDE se houver dúvida razoável, conforme Lei art. 11, § 16, e resolução art. 9º-B, com anuências, competência, rito e alcance restrito à eleição e objeto; o parecer não é esse pronunciamento judicial. Não prometa registro deferido, suspensão automática por recurso ou declaração válida para fatos futuros.

Não invente resultado de consulta, filiação, certidão, decisão ou protocolo. Explicite o documento material faltante e como obtê-lo antes da recomendação definitiva.

## Dicas

• Presidente e Vice-Presidente exigem nacionalidade originária; os marcos atuais de aferição da idade variam entre Executivo, Vereador e demais Casas Legislativas.
• Confira a filiação e o domicílio com seus prazos e exceções, inclusive situação do militar, sem exigir o mesmo procedimento de todas as pessoas.
• As alíneas da LC devem corresponder ao fato e ao título efetivos, com redação atual e cálculo individual.
• Reúna certidões e documentos exigidos para a circunscrição; dado público ou positivo por homonímia não é conclusão automática contra a candidatura.
• Vincule a conclusão às provas, à data e às providências ainda possíveis. Parecer privado e RDE judicial possuem funções distintas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
