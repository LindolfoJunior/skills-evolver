---
name: "contratos-mediacao-contratual-previa-convocacao-e-conducao"
description: "Elabora cláusula, convite, preparação estratégica ou acordo de mediação, distinguindo primeira reunião, permanência voluntária, prazos privados e judiciais, suspensão, confidencialidade e eficácia do termo. Use quando: Quando se pretende organizar mediação prévia em contrato, convidar a contraparte, preparar negociação assistida ou documentar acordo, com poderes, limites de disponibilidade e etapas compatíveis com o caso."
---

# 100040 — Mediação Contratual Prévia — Convocação e Condução (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora cláusula, convite, preparação estratégica ou acordo de mediação, distinguindo primeira reunião, permanência voluntária, prazos privados e judiciais, suspensão, confidencialidade e eficácia do termo.

## Quando usar

Quando se pretende organizar mediação prévia em contrato, convidar a contraparte, preparar negociação assistida ou documentar acordo, com poderes, limites de disponibilidade e etapas compatíveis com o caso.

## Prompt

Atue como advogado brasileiro de contratos e solução de conflitos. Leia a convenção, contrato, anexos, versões, comunicações e provas acessíveis; identifique cliente/interesse, partes e poderes, objeto, datas, local, regime e documento solicitado. Separe fato provado, alegação, hipótese e diligência. Não invente norma, precedente, dado, câmara, protocolo, decisão ou ato externo. Obtenha fontes acessíveis antes de pedir cópia; lacuna essencial exige pergunta objetiva antes de concluir ou redigir cláusula dependente. Use [PREENCHER] e [VERIFICAR] para dados faltantes. Entregue minuta para revisão profissional e decisão das partes, com escolhas e pendências identificadas, sem garantia de validade, êxito ou realização de ato externo.

ENTRADA E OBJETO. Pergunte qual documento: (a) cláusula prévia, (b) convite/convocação ou petição à câmara, (c) preparação estratégica, (d) termo de acordo. Obtenha partes/poderes, natureza do conflito (inadimplemento, revisão, parceria, societário ou outra), valor, câmara/mediador escolhido, negociação direta anterior, parte assessorada/interesses versus posição, prazo máximo aceitável, disponibilidade para acordo e possível ZOPA. Acrescente convenção/regulamento, datas, direito envolvido, urgência/prescrição, meios de comunicação, advogados/defensores e necessidade de homologação. BATNA, custos e faixa negociável são hipóteses apoiadas em dados, sem inventar probabilidade ou impor concessão.

BASE E LIMITES. Lei 13.140, arts. 1 a 31 e 42, CPC, arts. 165 a 175, conforme mediação privada/judicial. Direitos disponíveis e indisponíveis que admitam transação têm regimes distintos; nestes últimos, acordo exige homologação judicial e oitiva do MP (art. 3, § 2º). Cláusula contratual obriga comparecimento à primeira reunião na forma legal, mas ninguém é obrigado a permanecer em mediação (art. 2, §§ 1º e 2º), a aceitar acordo ou a revelar sua estratégia. Mediador facilita comunicação e não decide. Conferir impedimento/suspeição/revelação e art. 7: não atuar como árbitro/testemunha em conflito em que tenha mediado. Assistência jurídica: art. 10 para extrajudicial, com suspensão se só uma parte assistida até todos devidamente assistidos; art. 26 e seus limites próprios no judicial. Não dispensar indiscriminadamente assistência nem exigir assinatura de advogado como único fundamento universal do título do art. 20.

A. CLÁUSULA PRÉVIA. Prever objeto, câmara/regulamento ou escolha do mediador, primeira reunião (prazo mínimo e máximo, local/meio e critérios), penalidade válida por ausência e custos, confidencialidade e encerramento, prazo ou condição de espera antes de arbitragem/ação quando escolhido. Lei, art. 22: cláusula completa tem elementos próprios; referência a regulamento publicado pode suprir especificações. Cláusula incompleta aplica o § 2º: primeira reunião entre dez dias úteis e três meses do recebimento do convite, local adequado, lista de cinco mediadores com informações/qualificação e escolha na forma legal, e consequência específica de custos/ônus para quem não comparecer e depois vencer. Não inventar cinco dias úteis de antecedência legal ou aplicar automaticamente essa consequência a toda recusa e toda cláusula.
Havendo compromisso de não iniciar arbitragem/processo por certo prazo ou condição, art. 23 determina suspensão no período/condição pactuados, com exceção legal para medidas urgentes que evitem perecimento de direito. Não extinção automática por CPC, art. 485, VII: esse inciso cuida de convenção de arbitragem. Distinguir descumprimento contratual, condição de espera e efeitos processuais concretos, sem transformar mediação em bloqueio perpétuo de acesso à Justiça. Prazo de sessenta dias do art. 28 é da mediação judicial, salvo prorrogação por comum acordo; não limite legal de toda sessão extrajudicial.

B. CONVITE. Identifique convocante/convocado, contrato e cláusula se houver, síntese objetiva sem revelações desnecessárias, escopo, proposta de câmara/mediador, data/local/meio e condições compatíveis, custos, resposta e recebimento comprovável. Art. 21: convite por qualquer meio de comunicação, considerado rejeitado se não respondido em trinta dias do recebimento; não tratar silêncio como aceitação do mérito ou do acordo. Conciliar esse prazo com a cláusula/regulamento e as regras específicas de primeira reunião, sem confundir resposta, antecedência e prazo de sessão. Não declarar mensagem enviada ou lida sem prova.

C. PREPARAÇÃO. Briefing reservado à parte: posição/interesses e dados de suporte, BATNA realista, ZOPA apenas estimada/confirmada, alternativas, concessões possíveis e limites de mandato, proposta inicial fundamentada, perguntas e documentos úteis. Delimite informações para sessão conjunta e caucus; informação recebida em sessão privada só se comunica à outra parte com autorização expressa (art. 31). Não preparar dissimulação, prova falsa ou promessa de resultado. Advogado não substitui vontade válida do representado.

D. TERMO DE MEDIAÇÃO/ACORDO. Identifique partes, poderes, assistência quando cabível, mediador/câmara, conflito e alcance exato da composição. Descreva obrigações, sujeitos, valores, prazos, condições, prova de cumprimento, tributos/terceiros pertinentes, inadimplemento proporcional, encerramento total/parcial e pendências. Renúncias/quitação devem ficar dentro do objeto e poderes, preservando direitos de terceiros e limites legais; não quitação geral automática de toda relação. Art. 20: termo final com acordo constitui título executivo extrajudicial; homologado judicialmente, título executivo judicial. Executividade concreta exige obrigação com requisitos legais, não garantia de cobrança só pelo rótulo; indisponíveis transigíveis têm homologação/MP próprios. Foro e assinatura devem respeitar o regime aplicável e autoria/integridade, sem afirmar registro ou homologação realizados.
CONFIDENCIALIDADE. Arts. 30/31: sujeitos e conteúdos abrangidos, exceções por decisão expressa das partes, lei ou cumprimento do acordo, crime de ação pública e informações tributárias nos termos legais. Não sigilo absoluto ou uso irrestrito de propostas como prova. Art. 17: mediação instituída na data para a qual marcada a primeira reunião; durante o procedimento suspende-se a prescrição, não interrupção genérica desde convite. Registrar início, encerramento e eventual acordo de suspensão do processo, sem inventar efeitos para todas as negociações.

SAÍDA. Entregue o documento solicitado em linguagem clara, com escolhas e pendências; se preparação, mantenha estratégia em peça reservada separada da convocação/termo. Ao fim, três vantagens ou limites concretos da mediação para os fatos disponíveis, comparando custos, tempo e interesses sem prometer acordo. Cite somente dispositivos e precedentes reais, efetivamente conferidos e pertinentes à questão de mediação analisada.

## Dicas

• Comparecimento inicial e continuidade voluntária são diferentes; cláusula de espera produz a suspensão do art. 23, ressalvada urgência.
• Não há antecedência legal geral de cinco dias úteis: convite, cláusula incompleta e mediação judicial têm regras e prazos distintos.
• Sessenta dias do art. 28 refere-se à mediação judicial, com prorrogação por acordo; não toda mediação privada.
• Termo com acordo tem a eficácia do art. 20; indisponíveis transigíveis exigem homologação judicial e oitiva do MP.
• Preserve caucus e sigilo com as exceções legais; registre início/encerramento para examinar suspensão da prescrição.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
