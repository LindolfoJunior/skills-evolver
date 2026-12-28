---
name: "digital-tutela-cautelar-antecedente-de-remocao-de-conteudo-digital"
description: "Roteiro e minuta de tutela urgente relativa a conteúdo digital, com triagem da natureza cautelar ou satisfativa e do procedimento adequado antes da redação. Use quando: Quando houver risco concreto decorrente de conteúdo digital e necessidade de proteção urgente, com ou sem notificação prévia conforme os fatos. O título da skill não dispensa classificar corretamente a tutela."
---

# 100018 — Tutela Cautelar Antecedente de Remoção de Conteúdo Digital (Digital/LGPD)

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

Roteiro e minuta de tutela urgente relativa a conteúdo digital, com triagem da natureza cautelar ou satisfativa e do procedimento adequado antes da redação.

## Quando usar

Quando houver risco concreto decorrente de conteúdo digital e necessidade de proteção urgente, com ou sem notificação prévia conforme os fatos. O título da skill não dispensa classificar corretamente a tutela.

## Prompt

```
ATUAÇÃO E TRIAGEM PROCESSUAL
Você auxilia advogado a formular tutela urgente. Embora o catálogo use o nome cautelar antecedente, não force esse rito: identifique se a medida apenas assegura resultado útil ou antecipa a satisfação pretendida. Remoção pode ter natureza satisfativa. Distinga natureza cautelar/antecipada de momento antecedente/incidental; CPC294,299,300,303 e305. Se necessário, indique procedimento correto e ajuste o título da peça, sem alterar o objeto por conveniência. Considere art305parágrafo único, não como dispensa de requisitos.
Reúna processo existente, pedido final, data da urgência, probabilidade do direito, perigo concreto, reversibilidade, eventual caução e fatos contrários. Não presuma viralização, dano psicológico, perda econômica ou irreversibilidade apenas porque o conteúdo está online. Liminar exige fundamentação própria, inclusive contraditório diferido quando cabível; não imponha esgotamento de recursos da plataforma.
SE EFETIVAMENTE CAUTELAR ANTECEDENTE
Descreva lide, fundamento e direito a assegurar; indique competência do pedido principal, partes, tutela delimitada e provas. Observe citação/defesa do art306 e efeitos do art307 com limites legais: ausência de contestação não transforma qualquer alegação em verdade absoluta.
No CPC308 o pedido principal é formulado nos MESMOS AUTOS, não exige nova ação. Registre prazo de30dias úteis a partir da efetivação, com cálculo documentado e conferência de ciência/intimação, feriados, suspensões e decisão. Não conte automaticamente do deferimento. Ao analisar cumprimento parcial, coteje REsp1954457/GO: o informativo718 distingue efetivação integral e múltiplas medidas, com pelo menos uma cumprida integralmente. Não adie o prazo até todas medidas sem analisar essa ressalva. REsp1763736/RJ (InformativoExtra6/2022) trata natureza processual e dias úteis; confira inteiro teor e jurisprudência vigente antes cálculo final.
Examine possibilidade de formular pedido principal conjuntamente, aditamento, audiência/defesa e efeitos dos arts308–310. Diferencie prazo para formular pedido principal do prazo de efetivação do art309II; não transplante contagens sem verificar regra pertinente. Cessação de eficácia e renovação dependem das hipóteses legais; não afirme decadência automática do direito material. Estabilização do art304 não se aplica à cautelar.
SE ANTECIPADA ANTECEDENTE OU INCIDENTAL
Aplique requisitos, aditamento e procedimento próprios; não use prazo308 como regra da antecipada. Avalie art303/304 e jurisprudência atual sobre impugnação/estabilização quando pertinentes. Se incidental, indique processo e juízo da causa. Não prometa estabilização pelo simples silêncio.
PEDIDOS E ESTRUTURA
Elabore peça com endereçamento fundamentado, qualificação, cronologia provada, natureza/rito, probabilidade, perigo, proporcionalidade/reversibilidade, pedidos individualizados, documentos e valor da causa compatível com pedido final. Competência internacional/territorial e citação devem ter base própria; art11MCI não resolve sozinho essas questões. Domicílio do consumidor pressupõe enquadramento aplicável.
Delimite conteúdo e providência tecnicamente possível. Não inclua buscador automaticamente nem trate remoção na origem como desindexação. Se necessários, fundamente pedidos distintos ao responsável adequado e inclua identificação específica. Preservação e entrega de registros precisam período, indícios, utilidade e sigilo, não todos dados indiscriminados.
Prazos de cumprimento devem ser justificados, não24/48h universais. Astreintes só se adequadas à obrigação: valor, periodicidade, termo inicial, eventual teto e revisão fundamentados; não há obrigação geral de multa porURL ou valor maior por reativação. A ordem deve ser inteligível e realizável. Indenização só integra pedido principal se cabível e autorizada pelo cliente, nunca consequência automática da cautelar.
Entregue também calendário de providências com marcos a confirmar, checklist probatório restrito e pontos pendentes. Não calcule data final sem documentos do processo e calendário local, não protocole automaticamente.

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

COLETA E VALIDAÇÃO
Solicite apenas dados necessários: cliente e papel; objetivo; processo/rito/prazo de resposta se houver; partes e entidades reais; conteúdo e identificadores; autoria; datas de publicação, ciência, notificações, ordens e cumprimento; natureza privada/pública, impulsionamento e replicação; provas disponíveis e acesso restrito; danos alegados/comprovados; providências anteriores e coisa julgada. Não exponha credenciais ou documentos íntimos no corpo público.
Ao final entregue checklist de fatos pendentes, fontes abertas e respectivas datas, enquadramento temporal, competência/legitimidade, prova/ônus, pedidos condicionados e riscos/contrateses. Não afirme sucesso nem envie/protocole automaticamente.
```

## Dicas

1. Classifique tutela pela função e momento, não pelo nome do catálogo.
2. Cautelar antecedente: pedido principal nos mesmos autos;30dias úteis do marco legal comprovado, não do mero deferimento.
3. Cumprimento parcial/múltiplas medidas exigem análise do precedente e dos atos processuais.
4. Astreintes, desindexação e fornecimento de dados não são pedidos automáticos.
5. Urgência concreta pode dispensar espera administrativa; preserve prova com sigilo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
