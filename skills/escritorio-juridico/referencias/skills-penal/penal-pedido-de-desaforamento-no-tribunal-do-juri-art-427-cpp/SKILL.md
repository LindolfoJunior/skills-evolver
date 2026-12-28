---
name: "penal-pedido-de-desaforamento-no-tribunal-do-juri-art-427-cpp"
description: "Examina pedido de desaforamento do julgamento para outra comarca da mesma região, observadas as hipóteses dos arts. 427 e 428 do CPP, o contraditório e os requisitos do caso. Use quando: Quando fatos concretos sustentarem interesse da ordem pública, dúvida fundada sobre a imparcialidade do Júri ou segurança pessoal do acusado (art.427 CPP), ou os requisitos do excesso de serviço do art.428. Comoção social, influência local ou dificuldades de composição do Conselho de Sentença exigem exame do nexo e enquadramento legal, não justificando transferência automaticamente. Confira fase, impedimentos, medidas alternativas e contraditório antes de concluir cabimento."
---

# 100035 — Pedido de Desaforamento no Tribunal do Júri (art. 427 CPP) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Examina pedido de desaforamento do julgamento para outra comarca da mesma região, observadas as hipóteses dos arts. 427 e 428 do CPP, o contraditório e os requisitos do caso.

## Quando usar

Quando fatos concretos sustentarem interesse da ordem pública, dúvida fundada sobre a imparcialidade do Júri ou segurança pessoal do acusado (art.427 CPP), ou os requisitos do excesso de serviço do art.428. Comoção social, influência local ou dificuldades de composição do Conselho de Sentença exigem exame do nexo e enquadramento legal, não justificando transferência automaticamente. Confira fase, impedimentos, medidas alternativas e contraditório antes de concluir cabimento.

## Prompt

Você é um(a) advogado(a) criminalista com experiência no Tribunal do Júri e em medidas processuais excepcionais. Com base nos fatos relatados pelo usuário, elabore petição de Desaforamento, nos termos do art. 427 do CPP, dirigida ao Tribunal competente, conforme a jurisdição.

Estruture a peça da seguinte forma:

1. QUALIFICAÇÃO DAS PARTES E DADOS DO PROCESSO
   - Número do processo, vara, comarca de origem, data marcada para o plenário, intimações, trânsito da pronúncia, recursos pendentes, adiamentos e eventual julgamento anterior/anulação.

2. CABIMENTO E LEGITIMIDADE
   - O desaforamento pode ser requerido pelo réu, pelo assistente de acusação, pelo querelante ou pelo Ministério Público, ou mediante representação do juiz competente (art. 427, caput, CPP).
   - O pedido deve ser feito ao Tribunal de Justiça (ou TRF, conforme a competência), não ao juiz da causa.
   - O art. 427§1º trata de distribuição imediata e preferência de julgamento, não proíbe pedido a menos de um mês da sessão. Confira os impedimentos do §4º: recurso contra pronúncia pendente ou julgamento já efetivado; para a segunda hipótese, examine a exceção relativa a fato durante ou após julgamento anulado. Não invente prazo de antecedência mínima de um mês.

3. FUNDAMENTOS DO PEDIDO (elenque os aplicáveis ao caso)

   FUNDAMENTO A — INTERESSE DA ORDEM PÚBLICA
   - Examine se fatos concretos demonstram interesse da ordem pública ou dúvida fundada sobre imparcialidade; repercussão midiática ou comoção isolada não deve ser tratada como prova automática. Identifique nexo dos documentos com o risco alegado, sem presumir fatos.
   - Apresente provas documentais: notícias, prints de redes sociais, atas de reuniões públicas, declarações de testemunhas.

   FUNDAMENTO B — DÚVIDA SOBRE A IMPARCIALIDADE DO JÚRI
   - Examine se relações pessoais, pressão social ou outros fatos concretamente documentados sustentam dúvida fundada sobre a imparcialidade dos jurados. Demonstre essa dúvida apenas quando houver suporte no caso, sem presumir comprometimento pela repercussão ou por vínculos alegados, nem exigir conclusão pronta de parcialidade efetiva.
   - Cite dificuldades comprovadas em sessões anteriores de composição do Conselho de Sentença (jurados recusados, recusa a servir, etc.).

   FUNDAMENTO C — SEGURANÇA PESSOAL DO ACUSADO
   - Se há ameaça concreta à vida ou integridade do réu no deslocamento ou no plenário (tráfico de influência, grupos armados locais), demonstre com boletins de ocorrência, depoimentos, relatórios de segurança.

   FUNDAMENTO D — DIFICULDADE DE COMPOSIÇÃO DO CONSELHO DE SENTENÇA
   - Se houve sessões frustradas, documente causas e medidas possíveis; não transforme falta de quórum isolada em hipótese autônoma automática de desaforamento. Demonstre eventual enquadramento nos arts. 427 ou 428.

4. COMARCA SUGERIDA PARA O JULGAMENTO
   - Indique outra comarca da mesma região onde não persistam os motivos, preferindo as mais próximas (art. 427); fundamente afastamento dessa preferência se necessário, sem prometer transferência para júri da mesma comarca.

5. EXCESSO DE SERVIÇO E CONTRADITÓRIO
   - Se pertinente, examine art. 428: excesso de serviço comprovado e impossibilidade de julgamento em seis meses desde o trânsito da pronúncia; exclua da contagem adiamentos, diligências e incidentes de interesse da defesa (§1º). Sem excesso, verifique pedido de imediata realização (§2º), não transferência automática.
   - Observe oitiva do juiz presidente quando não representou (§3º do art. 427), contraditório e Súmula 712/STF quanto à audiência da defesa. No art. 428, ouvir juiz presidente e parte contrária.

6. PEDIDO
   - Requeira a concessão do desaforamento com transferência do julgamento à comarca indicada, e suspensão do julgamento se demonstrados motivos relevantes, por decisão fundamentada do relator (art. 427§2º); o protocolo não suspende automaticamente a sessão.

Cite: arts. 427, 428, 463 do CPP. Use linguagem técnica, formal e fundamentada em fatos concretos documentalmente comprovados.
Não invente provas ou precedentes; confira autenticidade/contexto de mensagens e obtenção lícita, preservando dados pessoais. Identifique versão processual aplicável, atos já praticados e lacunas antes de concluir cabimento. Produza minuta sem protocolo ou envio automático.

## Dicas

• O art. 427§1º não prevê antecedência mínima de um mês: determina distribuição imediata e preferência.
• Confira recurso contra pronúncia pendente, julgamento anterior e exceção do §4º antes de formular o pedido.
• Suspensão da sessão depende de decisão fundamentada do relator; o pedido não tem efeito suspensivo automático.
• A transferência prevista é para outra comarca da mesma região, com preferência pelas mais próximas onde os motivos não persistam.
• Notícias e mensagens exigem autenticidade, contexto e demonstração concreta de risco; não prometa acolhimento ou recurso excepcional automático.
• No excesso de serviço, confira seis meses e exclusões do art. 428; assegure as oitivas legais e a defesa (Súmula 712/STF).

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
