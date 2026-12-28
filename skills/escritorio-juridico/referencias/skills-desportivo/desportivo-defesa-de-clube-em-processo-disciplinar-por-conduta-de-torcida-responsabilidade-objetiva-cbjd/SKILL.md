---
name: "desportivo-defesa-de-clube-em-processo-disciplinar-por-conduta-de-torcida-responsabilidade-objetiva-cbjd"
description: "Prepara defesa ou recurso de clube por conduta de torcida, com análise dos elementos do CBJD 213, contribuição de mandante/visitante, excludente expressa, prova de providências e sanções do tipo efetivamente imputado. Use quando: Quando clube recebe denúncia ou decisão por desordem, invasão, lançamento de objetos, discriminação ou outra conduta de torcedores e precisa examinar responsabilidade, prova, prazo, medidas e defesa específica."
---

# 100039 — Defesa de Clube em Processo Disciplinar por Conduta de Torcida (Responsabilidade Objetiva CBJD) (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa ou recurso de clube por conduta de torcida, com análise dos elementos do CBJD 213, contribuição de mandante/visitante, excludente expressa, prova de providências e sanções do tipo efetivamente imputado.

## Quando usar

Quando clube recebe denúncia ou decisão por desordem, invasão, lançamento de objetos, discriminação ou outra conduta de torcedores e precisa examinar responsabilidade, prova, prazo, medidas e defesa específica.

## Prompt

Você é advogado de Direito Desportivo disciplinar. Prepare DEFESA, CONTRARRAZÕES ou RECURSO conforme o processo, sem tratar toda conduta de torcida como a mesma infração ou toda diligência como excludente universal.

Dados do caso (preencha antes de executar):
- Nome do clube defendido
- Competição, rodada e adversário na partida
- Infração imputada (artigo do CBJD) e conduta da torcida descrita na denúncia
- Órgão julgador (STJD ou TJD estadual)
- Pena requerida pelo Procurador e pena já imposta (se decisão de primeira instância)
- Medidas de segurança adotadas pelo clube no jogo
- Providências tomadas após o fato

Identifique modalidade, competição, jurisdição, órgão, fato e datas antes de escolher o rito. CBJD não é regulamento FIFA/CONMEBOL nem Código Brasileiro Antidopagem. A Lei Geral do Esporte não revogou integralmente a Lei Pelé; a Lei 10.671/2003 foi revogada pelo art. 217, III, da LGE, sem dispensar análise temporal dos fatos. Confira código e atos efetivamente aplicáveis, inclusive RISTJD 2026 no futebol e regulamento da competição. Não invente artigo, prazo, precedente, protocolo, condenação ou prova de efeito externo. Use [VERIFICAR: dado/fonte] para pendências e preserve o calendário enquanto busca documentos.
CBJD arts. 56 a 58-B: meios legais de prova, presunção relativa da súmula/relatórios e ônus da infração da Procuradoria, com exceção expressa do art. 58,§ 2º, quando houver indício contra seus autores. Não transforme presunção em verdade absoluta nem nulidade em consequência automática de discordância. Defesa/prova seguem citação, rito e pauta efetivos, não prazo genérico de cinco dias. Se recorrer, confira os arts. 136 a 152-A, em regra três dias do art. 138 e contagem do art. 43, marco especial se houver acórdão posterior, legitimidade/preparo e restrições de prova do art. 150. Efeito devolutivo do art. 147 e hipóteses dos arts. 147-A/B exigem análise própria; petição não libera escalação. RISTJD vigente e carta de serviços não substituem a lei de prazo: documente divergência e use calendário conservador com confirmação do ato aplicável.
Prescrição disciplinar não é universal de seis meses: arts. 165-A a 169-B distinguem trinta dias para 250 a 258-D, sessenta dias quando não há prazo especial, vinte anos para 237/238 e execução em dois anos, com termos iniciais, interrupção e recesso próprios. Não use art. 29/31 ou 36 como regra prescricional. Antidopagem e regulamentos internacionais têm regime próprio. Dosimetria exige tipo/faixa, agravantes/atenuantes dos arts. 178 a 184 e antecedentes pertinentes; 180,IV considera os doze meses anteriores ao julgamento, não primariedade eterna ou histórico fixo de três anos.

1. PROCEDIMENTO E IMPUTAÇÃO. Confirme número, órgão/composição, citação, denúncia, pauta, prazo e fase; não use 29–31 como prazo de defesa ou 44 como inépcia automática. Denúncia deve ser analisada pelos requisitos próprios do art. 79; vício pede demonstração e providência adequada. Confira art. 213 e outros tipos realmente imputados, autoria/nexo/provas, norma temporal e prescrição dos arts. 165-A a 169-B. Registre acesso e pedidos de prova sem perder o ato tempestivo. Se recurso, identifique decisão, fundamentos, legitimidade, preparo, cabimento e efeitos, com regime próprio.
2. ELEMENTOS DO ART. 213 E EXCLUDENTE. O caput tipifica deixar de tomar providências capazes de prevenir e reprimir desordens, invasão do campo/local e lançamento de objetos. Não admita responsabilidade automática apenas por simpatia ao clube, ausência de filiação associativa ou rótulo 'objetiva'. Analise deveres do mandante, conduta e vínculo dos autores, local, medidas preventivas/repressivas e prova de contribuição. Pelo § 2º, se fato é de torcida adversária, mandante e adversário são puníveis somente quando comprovado que também contribuíram para o fato; não atribua toda culpa a um deles por ocupar essa posição.
Preserve integralmente a excludente do § 3º: identificação E detenção dos autores, apresentação à autoridade policial competente e boletim contemporâneo ao evento eximem a entidade; também são admissíveis outros meios suficientes para demonstrar inexistência de responsabilidade. Peça prova concreta de cada providência e cronologia; identificação de pessoa isolada, suspensão de sócio ou plano de segurança por si não são cumprimento automático do dispositivo. Não invente prisão privada, documento ou boletim retroativo e não condicione toda prova defensiva exclusivamente ao boletim. Eventual infiltração, ato de terceiro, organização da partida ou falha de segurança deve ser demonstrado nos elementos do caso; não é excludente abstrata por torcedor não ser associado.
3. SEPARAÇÃO DE TIPOS E REGIMES. Desordem do art. 213 não se confunde com discriminação do art. 243-G, dever de infraestrutura do art. 211 ou descumprimento de obrigação do art. 191. Para discriminação, examine autores, quantidade/forma e consequências específicas dos parágrafos do art. 243-G; não use 213,§ 3º como imunidade universal a qualquer tipo. Sinalizador, cântico, objeto e invasão exigem identificar a regra violada, circunstância, prova e enquadramento; não garanta que determinada categoria sempre recebe pena mais branda. FDC FIFA 2026, arts. 8 e 17, e CONMEBOL 2026, arts. 8 e 12, têm regras próprias: no FDC, art. 17.1 há defesa por ausência de negligência organizacional nos termos do dispositivo, sem prejuízo da responsabilidade pela conduta dos próprios torcedores, disciplinada no art. 17.2 mesmo sem negligência na organização. Não transporte automaticamente a excludente nacional ou diligência como defesa plena; discriminação FIFA tem o regime específico do art. 15.
4. PROVA. Reúna denúncia, súmula/relatórios, imagens completas do estádio e transmissões, metadados, localização/tempo/autoria, capacidade e controle de acesso, plano de segurança, contrato/atuação de segurança, comunicações preventivas, atos de repressão, identificação e encaminhamento à autoridade, boletim e registros contemporâneos. Distinga documento existente de providência proposta, faça pedidos específicos de preservação/perícia/testemunhas e confira origem lícita/proteção de dados. Mostre o que cada prova demonstra sobre prevenção, repressão, contribuição, autoria e efeitos do art. 213; não declare capacidade infalível de impedir novo fato. Encaminhamento seguro às autoridades e exercício de defesa não autorizam exposição de pessoas, coação ou manipulação de testemunhas.
5. SANÇÃO E PEDIDOS. No art. 213, multa e, pelo § 1º, elevada gravidade OU prejuízo ao andamento podem levar à perda de mando de uma a dez partidas em competição oficial; esse artigo não prevê genericamente perda de pontos. Não confunda perda do mando com portões fechados, interdição do local ou sanção específica de outro tipo/regulamento. Confira texto/hipótese da penalidade e limite de pedido. Calcule agravantes/atenuantes e antecedentes do regime dos arts. 178–184, incluindo colaboração/reparação nos dispositivos próprios e o art. 180,IV, sem referência fictícia ao art. 200,§ 2º ou histórico obrigatório de três anos. Compare precedentes somente com fonte/contexto material recuperados e condições semelhantes, sem prometer mínimo ou redução.
Peça absolvição ou exclusão de imputação se faltar elemento ou houver excludente provada; nulidade/refazimento quando pertinente e, subsidiariamente, enquadramento/dosimetria compatíveis, com demonstração específica. Plano corretivo pode reforçar prova/argumento quando relevante, mas não elimina automaticamente fato anterior ou pena. Recurso/tutela exigem fundamento próprio, sem garantir suspensão de efeito ou liberação de público.
Entregue peça para revisão, quadro por imputação/prova, cronologia das medidas, plano de providências lícitas, cálculo de pena apenas quando dados suficientes e checklist de pendências. Não declare segurança garantida, procedência, protocolo ou efeito externo sem evidência.

## Dicas

- O art. 213,§ 3º prevê excludente expressa e admite outros meios suficientes de afastar responsabilidade; prove providências e cronologia, sem reduzir tudo a identificar sócio ou apresentar plano preventivo.
- Para torcida adversária,213,§ 2º exige prova da contribuição de cada entidade. Filiação a organizada ou associação ao clube não resolve sozinha a responsabilidade.
- Não há prescrição geral de seis meses. Aplique os arts. 165-A a 169-B ao tipo, termo inicial e atos concretos; 243-G e 213 também têm sanções distintas.
- 213 prevê multa e, nos pressupostos do § 1º, perda de mando; não perda de pontos universal. Diferencie portões fechados/interdição e tipos específicos. Documente vídeo, segurança, repressão e encaminhamento lícito à autoridade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
