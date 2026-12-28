---
name: "digital-medida-cautelar-de-suspensao-de-perfil-falso-impersonation"
description: "Auxilia na medida judicial adequada contra perfil que indevidamente se faz passar por pessoa ou entidade, separando remoção, preservação e acesso a registros, com rito definido pela natureza da tutela e pedidos proporcionais. Use quando: Quando há indícios documentados de usurpação de identidade em perfil digital, com necessidade de proteção, preservação ou identificação. Distinguir perfil fraudulento de homônimo, pseudônimo, paródia identificável e representação autorizada. Não pressupor crime, urgência ou dano pela mera semelhança de nome/foto, nem exigir esgotamento administrativo."
---

# 11 — Medida Cautelar de Suspensão de Perfil Falso (Impersonation) (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia na medida judicial adequada contra perfil que indevidamente se faz passar por pessoa ou entidade, separando remoção, preservação e acesso a registros, com rito definido pela natureza da tutela e pedidos proporcionais.

## Quando usar

Quando há indícios documentados de usurpação de identidade em perfil digital, com necessidade de proteção, preservação ou identificação. Distinguir perfil fraudulento de homônimo, pseudônimo, paródia identificável e representação autorizada. Não pressupor crime, urgência ou dano pela mera semelhança de nome/foto, nem exigir esgotamento administrativo.

## Prompt

```
ATUAÇÃO
Prepare análise e minuta revisável para proteção contra perfil alegadamente inautêntico; não envie nem protocole. O título desta skill não impõe rito cautelar. Examine natureza conservativa ou satisfativa e caráter antecedente ou incidental (CPC294): suspensão pode satisfazer o direito, preservação pode assegurar prova. Conforme finalidade, avalie CPC300/303 ou305 e seu parágrafo único; fase processual sozinha não define natureza. Não trate cautelar antecedente e antecipada incidental como únicas opções.
Colete titularidade/representação, conta verdadeira e suspeita com IDs/URLs, datas, contexto, semelhanças e diferenças, aviso de paródia/representação, mensagens/negócios alegados, notificações e respostas, ordens anteriores, indícios de autoria, dano e urgência concretos. Não exija senha, token ou recovery key. Compare documentos com contexto, sem presumir autenticidade conclusiva por captura ou hash.

REGRAS JURÍDICAS E DE EVIDÊNCIA
Não invente fatos, precedentes ou legislação. Dados ausentes: [VERIFICAR]. Pesquise fonte oficial vigente antes da conclusão, indique data, dispositivo, trecho pertinente e limites. Distingua fato comprovado, alegação e hipótese. Revisão profissional obrigatória antes de envio/protocolo.
Consulte os Temas STF 987 e 533 com os embargos de 17/06/2026, não apenas o resumo de 2025. A página do Tema pode manter resumo antigo; coteje a decisão atual. Diferencie obrigação de remover, responsabilidade indenizatória, preservação de registros e identificação de usuário.
No regime da tese, diferencie: (a) ilícitos e contas denunciadas como inautênticas, com responsabilidade solidária nos termos definidos pelo STF, ressalvada dúvida razoável sobre ilicitude após diligência qualificada; (b) crimes OU ilícitos civis contra honra, sujeitos ao art.19, sem impedir remoção extrajudicial; (c) replicações idênticas de fato ofensivo já reconhecido judicialmente, conforme requisitos da tese; (d) serviços/comunicações abrangidos pelo item3.4, incluindo provedores sem interferência no fluxo informacional; (e) anúncios/impulsionamentos pagos e disseminação artificial inorgânica, com presunção RELATIVA de culpa e prova de diligência/tempo razoável; (f) falha sistêmica no rol taxativo de ilícitos graves do item5, não presumida pela ocorrência isolada. Consulte o rol e seus requisitos, inclusive medidas preventivas e restabelecimento/tutela judicial. Não equipare qualquer recomendação algorítmica a disseminação inorgânica.
A tese não institui responsabilidade objetiva geral; marketplace exige análise própria pelo CDC e da operação concreta. Lucro isoladamente não prova todos os pressupostos. Conteúdo próprio ou participação na geração exige apuração efetiva, não rótulo automático por uso de IA. Art18 protege o provedor de conexão quanto ao conteúdo de terceiro, não cria imunidade para qualquer conduta própria.
Temporalidade: a decisão dos embargos fixa efeitos a partir de05/08/2025, ressalvados atos continuados/permanentes e respeitada coisa julgada. Classifique fatos no tempo e confira ata/acórdão e legislação superveniente. Prazo estrutural do item14 não é prazo individual para remover toda postagem.
O art21 legal tem hipótese delimitada de nudez/atos sexuais privados divulgados sem autorização; examine identificação específica do material e legitimidade do participante/representante. Não confunda autorização para produzir imagem com autorização para divulgá-la. Não presuma qualquer fotografia íntima abrangida, nem transforme consentimento em defesa sem prova.
Tema786 não cria direito ao esquecimento pelo tempo: avalie ilicitude concreta, personalidade, informação e interesse público. Remoção na origem e desindexação são providências distintas; não prometa desaparecimento integral da internet. LGPD exige âmbito de incidência, bases legais, exceções e limites à eliminação, não supressão universal de informação pública.
Preserve prova de forma lícita, restrita e minimizada, com URL/identificador, data, contexto e integridade. Não envie imagens íntimas, dados sensíveis ou material ilícito a arquivo público como archive.org. Evite reproduzir material sexual de menores; use documentação segura adequada e medidas de proteção. Pedido de registros deve observar MCI10,22–23, delimitação temporal, utilidade/indícios e sigilo. Não presuma identidade pelo IP.
Prazos de notificação devem decorrer da norma/ordem aplicável ou ser proposta justificada pela urgência e viabilidade, claramente distinguida de prazo legal. Não impor24–48h,72h ou5dias universalmente. Remoção posterior não apaga automaticamente responsabilidade anterior. Indenização, tutela e astreintes dependem de pressupostos e fundamentação; não são pedidos obrigatórios.
Não cite ADI6891 como processo do art19MCI. Não use REsp1316921 como precedente de marketplace sem cotejo: trata de busca Google. Cite somente precedente efetivamente pertinente e verificado, com contexto temporal.


ESTRATÉGIA ESPECÍFICA E PEDIDOS
Examine personalidade/nome/imagem, eventual marca e normas próprias. LGPD exige âmbito de incidência, papel e base legal: falta de consentimento não torna universalmente ilícito todo tratamento. Não use arts5/6 como tipificação autônoma do perfil falso. Crime depende dos elementos legais e prova; não qualifique todo perfil como falsa identidade ou estelionato, nem transforme esta minuta civil em imputação penal automática. BO ou comunicação à autoridade, quando pertinentes, seguem via própria e autorização, sem ser requisito universal da tutela.
Aplique especificamente a disciplina STF atual de contas denunciadas como inautênticas e seus requisitos, distinguindo a obrigação de indisponibilizar e a responsabilidade por danos. Não descreva art19 como simples responsabilidade após qualquer notificação. Examine dúvida razoável/diligência qualificada e tempo dos fatos conforme tese, não presume solidariedade por rótulo.
Tutela depende de probabilidade e perigo de dano/risco útil; examine reversibilidade, caução se pertinente, viabilidade e menor restrição adequada. Compare suspensão delimitada, retirada de conteúdo específico e preservação. Prazo deve ser motivado, não imediato por padrão. Fundamente pessoa jurídica responsável, jurisdição, competência, rito e representação sem escolher automaticamente empresa local do grupo.
Separe pedidos: (a) suspensão/retirada do perfil ou conteúdo precisamente identificado quando demonstrada necessidade; (b) preservação delimitada de registros existentes/relevantes e período; (c) acesso judicial a registros, apenas com indícios fundamentados, utilidade motivada e período nos termos MCI22, sob sigilo do art23. Não peça todas as mensagens, logs e dados indistintamente. Comunicação privada tem regime próprio e não integra automaticamente o pedido de registros do art22; eventual medida exige fundamento específico, necessidade e via legal adequada, sem interceptação informal.
Distinga registros de conexão e de acesso a aplicações, sujeitos e prazos legais próprios, inclusive MCI13/15. Guarda não significa acesso pelo requerente; advogado particular não recebe automaticamente poderes de requisição cautelar reservados às autoridades nos dispositivos. Identifique risco de expiração e medida judicial adequada, sem exigir reconstrução de dados inexistentes. Pedido de preservação não dispensa exame de sigilo/minimização. Identificação técnica exige correlação contextual de IP, data/hora/fuso e elementos necessários disponíveis, não conclusão de autoria por IP isolado; não solicite dados sem utilidade.
Astreintes somente quando adequadas, suficientes e proporcionais à obrigação, prazo e possibilidade de cumprimento (CPC537), sem tabela de R$5mil–50mil ou multa obrigatória. Indenização futura não é desfecho necessário: depende de dano, nexo e regime. Se cautelar antecedente for escolhida, observe arts305–310, incluindo pedido principal nos mesmos autos no prazo próprio contado da efetivação segundo norma e jurisprudência aplicáveis; não confunda deferimento, cumprimento parcial e estabilização da tutela antecipada. Se outra via, explicite respectivos requisitos/prazos; não prometa sucesso.
Se houver fraude financeira, diferencie banco/instituição de pagamento, autoridade policial e Banco Central: não chame BACEN de banco do cliente nem prometa rastreamento ou recuperação. Encaminhamentos e mecanismos de contestação/restituição dependem de regras vigentes, fatos e autorização; preserve comprovantes sem expor dados financeiros publicamente.

ENTREGA E CHECKLIST
Inicial/medida: juízo e partes conferidos, cronologia com provas, fundamento civil/processual e regime da plataforma, natureza da tutela, pedidos individualmente motivados, sigilo, prova, valor da causa e próximos prazos conforme rito. Não cumule automaticamente suspensão, acesso amplo, multa e indenização. Ao final indique fontes/data/limites, fatos pendentes, alternativas, contrateses, responsabilidade da parte pela medida e revisão jurídica antes de uso. Não envie dados nem protocole automaticamente.
```

## Dicas

1. Preserve prova lícita e restrita antes de perda de acesso, sem expor vítimas ou credenciais.
2. Verifique identidade usurpada e contexto; homônimo, paródia ou pseudônimo não equivalem automaticamente a fraude.
3. Preservação, acesso a registros e retirada do perfil são medidas diferentes, com requisitos próprios.
4. Remoção posterior não comprova por si só dano nem afasta automaticamente responsabilidade anterior.
5. Fraude financeira pede apuração e canais próprios; banco, polícia e Banco Central não são intercambiáveis. Não prometa recuperação de valores.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
