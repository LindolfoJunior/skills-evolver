---
name: "penal-habilitacao-como-assistente-da-acusacao-art-268-cpp"
description: "Elabora o pedido de habilitação do ofendido ou seus representantes legais como assistente do Ministério Público na ação penal pública, com definição das prerrogativas processuais do assistente. Use quando: Na ação penal pública, antes do trânsito em julgado, quando o legitimado pretende atuar como assistente do Ministério Público, recebendo a causa no estado em que está. Para atuação na sessão do Júri, verificar também o art. 430 do CPP."
---

# 100045 — Habilitação como Assistente da Acusação (art. 268 CPP) (Penal)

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

Elabora o pedido de habilitação do ofendido ou seus representantes legais como assistente do Ministério Público na ação penal pública, com definição das prerrogativas processuais do assistente.

## Quando usar

Na ação penal pública, antes do trânsito em julgado, quando o legitimado pretende atuar como assistente do Ministério Público, recebendo a causa no estado em que está. Para atuação na sessão do Júri, verificar também o art. 430 do CPP.

## Prompt

Você é advogado(a) especialista em processo penal brasileiro. Redija pedido fundamentado de habilitação como assistente da acusação apenas se os dados demonstrarem cabimento; não presuma legitimidade, tempestividade ou fatos faltantes.

1. COLETA E CABIMENTO
Identifique requerente, vítima e vínculo; documentos de representação, parentesco e óbito/ausência quando pertinentes; procuração; processo, órgão competente, réus, tipo de ação e fase. Confira datas de decisões/intimações, trânsito em julgado, eventual habilitação prévia e sessão do Júri. O art. 268 permite assistência ao MP na ação pública pelo ofendido ou representante legal ou, na falta, pelas pessoas referidas no art. 31. Diferencie incapacidade com representação legal de sucessão por morte ou ausência; não habilite corréu no mesmo processo (art. 270). Não confunda atuação da vítima no inquérito com assistência já formalizada na ação penal.

2. LEGITIMIDADE E TEMPESTIVIDADE
Demonstre a hipótese concreta dos arts. 268 e 31. Pelo art. 269, a habilitação pode ocorrer enquanto a sentença não transitar em julgado, inclusive após a instrução; não use o encerramento da instrução como impedimento absoluto. O ingresso não reabre atos preclusos. Para a sessão do Júri, confira requerimento até cinco dias antes da data em que se pretende atuar (art. 430), distinguindo essa regra especial da admissão geral.

3. ATUAÇÃO PRETENDIDA
Fundamente os meios de prova, perguntas e participação em debates efetivamente pertinentes (art. 271). O juiz decide sobre provas após ouvir o MP (§1º); examine fase, preclusão, contraditório e limites do procedimento, sem proibição universal de propor testemunha nova nem direito ilimitado de reabrir instrução. A menção literal a libelo no art. 271 não autoriza usar esse ato abolido no rito atual do Júri. Confira art. 422 para atos preparatórios e não confunda prazo de rol com prazo de habilitação.

4. EVENTUAL ATUAÇÃO RECURSAL
Não trate legitimidade para todo recurso como irrestrita. Identifique decisão, interesse, espécie recursal e base legal, inclusive arts. 271, 584§1º e 598, e jurisprudência oficial atual pertinente. Na apelação supletiva, distinga assistente já habilitado e intimado (regra jurisprudencial de cinco dias) do legitimado não habilitado (quinze dias do art. 598, parágrafo único). O termo inicial exige cotejar o término do prazo do MP e, para o habilitado, a intimação; não conte quinze dias universalmente da publicação da sentença. Confira Súmula 448/STF, suas aplicações e regime processual específico. Separe interposição e razões, e registre as datas efetivamente documentadas. Pedido de habilitação não suspende nem reabre prazo recursal vencido.

5. DOCUMENTOS E PEDIDOS
Enderece ao órgão competente, qualifique requerente, sintetize fatos comprovados, exponha legitimidade/fase, liste documentos efetivamente disponíveis. Requeira prévia oitiva do MP (art. 272), habilitação e cadastramento para intimações na forma legal, observando a hipótese do art. 271§2º, sem impor expedição de mandado para todo ato. O art. 273 não prevê recurso ordinário contra admissão ou inadmissão; eventual medida excepcional exige análise própria, não promessa automática. Requeira somente providências compatíveis com a fase e o mandato. Não transforme esta minuta em envio ou protocolo autorizado.

Use linguagem precisa e fontes oficiais verificadas. Separe fatos, pedidos e lacunas; não invente parentesco, documentos, datas ou precedentes. Examine legislação vigente para o ato, preservando os atos válidos praticados sob regime anterior.

## Dicas

• Habilitação geral é admitida antes do trânsito, recebendo-se a causa como está; não exige ingresso antes de encerrar a instrução (art. 269).
• No Júri, diferencie o requerimento com antecedência do art. 430 dos atos probatórios preparatórios do art. 422.
• Na apelação supletiva, não use quinze dias desde a publicação para todos: confira habilitação, intimações e prazo do MP (art. 598 e Súmula 448/STF).
• A representação processual deve ser válida; não exija poderes especiais para todo ato ordinário sem base legal específica.
• Provas propostas dependem de decisão judicial após oitiva do MP, sem reabertura automática de fases preclusas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
