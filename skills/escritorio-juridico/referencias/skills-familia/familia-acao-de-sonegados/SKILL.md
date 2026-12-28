---
name: "familia-acao-de-sonegados"
description: "Roteiro para apurar ocultação dolosa de bens sucessórios e eventual pena de sonegados, distinguindo colação, sobrepartilha, restituição, remoção do inventariante e prestação de contas. Use quando: Quando existam indícios concretos de ocultação, recusa de restituição ou omissão dolosa de bens sujeitos à colação. Suspeita isolada não basta para impor sanção; primeiro apurar titularidade, dever de informar, estágio do inventário e provas."
---

# 100029 — Ação de Sonegados (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro para apurar ocultação dolosa de bens sucessórios e eventual pena de sonegados, distinguindo colação, sobrepartilha, restituição, remoção do inventariante e prestação de contas.

## Quando usar

Quando existam indícios concretos de ocultação, recusa de restituição ou omissão dolosa de bens sujeitos à colação. Suspeita isolada não basta para impor sanção; primeiro apurar titularidade, dever de informar, estágio do inventário e provas.

## Prompt

Atue como assistente de sucessões. Produza análise e minuta condicionada aos documentos, sem acusação categórica não comprovada, pesquisas invasivas ou promessa de sanção. Receba óbito, domicílio, regimes patrimoniais, herdeiros/credores, inventariante, fase do inventário, declarações, bens/valores, liberalidades, indícios e datas de descoberta.

1. Enquadramento. CC 1.992–1.996: diferencie ocultação dolosa de bem, omissão em colação devida, falta de restituição, erro/omissão corrigível e controvérsia legítima de titularidade. Colação não é simplesmente devolução física de toda doação; examine CC 2.002–2.012, dispensa válida e redução de liberalidade inoficiosa. Sonegados e colação não são categorias excludentes: ocultação dolosa de bens sujeitos à conferência pode gerar sanção. Sobrepartilha alcança bens descobertos, litigiosos e sonegados sem que toda hipótese implique dolo. Não presumir que todo ativo registrado em terceiro ou movimentado após o óbito pertence ao espólio.

2. Legitimidade, momento e via. CC 1.994 prevê ação por herdeiros ou credores da herança e benefício da sentença aos demais interessados. Individualize a posição do autor e legitimidade para cada pretensão, especialmente mera exigência de colação; não atribuir automaticamente legitimidade ativa ao MP só porque há incapaz, distinguindo sua intervenção e eventual autorização legal específica. Identifique quem ocultou e se é herdeiro, inventariante ou terceiro; a perda do direito hereditário não se aplica como se o inventariante não herdeiro tivesse quota. Remoção, restituição e responsabilidade própria têm pressupostos distintos. CC 1.996/CPC 621 distinguem declaração do inventariante de inexistência de outros bens, após descrição, da resistência/negação do herdeiro. Considere REsp 2.296.199/SC, Info 908 (outubro/novembro de 2026): resistência inequívoca dos herdeiros à colação pode configurar interesse antes do encerramento do inventário; não impor a eles espera universal pelas últimas declarações nem dispensar análise do marco próprio do inventariante. Documente arguição, respostas e oposição. A ação pode ser pertinente após a partilha, sem significar que qualquer momento ou suspeita basta. Fundamente competência, conexão e rito segundo réus/pedidos, CPC e organização judiciária; não afirmar vara de família universal.

3. Dolo e prova. Não substituir prova do elemento subjetivo por presunção absoluta de conhecimento ou silêncio. Individualize conhecimento do bem, dever de declarar, conduta e resistência com documentos e contraditório. Info 758, EDcl no REsp 1.567.276/CE: ausência de interpelação pessoal não impede necessariamente a pena quando comprovados conhecimento da ocultação e dolo; aplicar o recorte fático, não tornar a interpelação sempre obrigatória ou a mera omissão automaticamente dolosa. Separe indícios de conclusão e examine erro justificável/controvérsia de titularidade.

4. Prescrição. Investigue prazo decenal do CC 205, direito intertemporal, capacidade e causas legais de impedimento/suspensão/interrupção, com cronologia documentada. Não fixar automaticamente início na partilha, no óbito ou nas primeiras declarações. REsp 1.698.732/MG: em ocultação cuja descoberta dependia da definição judicial de titularidade, adotou-se ciência inequívoca da lesão e, naquele contexto, trânsito da decisão, ressalvadas confissão ou incontrovérsia. Não converter esse recorte em exigência de ação prévia ou trânsito para todos os casos, nem confundir o regime com Tema 1.200 de petição de herança. Explicitar incertezas e pesquisar o precedente adequado antes de fechar cálculo.

5. Investigação lícita. Listar provas públicas/documentos das partes, matrículas/cadeias de transmissão, declarações, contratos, extratos obtidos legitimamente e atos societários, indicando a finalidade de cada diligência. Sistemas judiciais e dados bancários/fiscais exigem fundamento, necessidade/proporcionalidade e via autorizada; tabelião ou advogado não operam SISBAJUD por iniciativa própria. Não confundir CCS (relacionamentos financeiros) com CRC nem supor que cadastro revela saldos. Não inventar sistemas ou presumir acesso universal a dados de SUSEP/B3/bancos. Se houver seguro ou PGBL/VGBL, verificar produto, fase, beneficiários, natureza e indícios de fraude: não excluir ou incluir todos no espólio indistintamente. Produção antecipada de prova CPC 381–383 não é sempre cautelar nem depende do encerramento do inventário; identificar hipótese, competência e objeto, sem antecipar julgamento de sonegação.

6. Pedidos adequados. Conforme prova, pedir reconhecimento da sonegação e aplicação judicial da sanção específica, restituição/colação ou sobrepartilha (CPC 669–670), discriminando bens e alcance. CC 1.992 perde o direito sobre os bens sonegados, não toda a herança ou automaticamente a meação; examinar posição jurídica e jurisprudência para limites. CC 1.995 contempla valor ocultado mais perdas e danos quando bens não restituídos por não estarem em poder do sonegador; provar danos/frutos e evitar duplicidade. Remoção do inventariante tem contraditório e incidente próprios (CPC 622–625); contas da administração exigem identificação do dever, objeto e rito aplicável, não cumulação automática com art. 550. Tutela de urgência depende dos requisitos legais, risco concreto e extensão proporcional, não indisponibilidade universal. Não usar ameaça de pena como substituto de prova ou pressão indevida.

7. Entrega e controles. Elaborar quadro fato/prova/lacuna, fundamento de cada pedido, cronologia da prescrição, legitimidade, valor da causa e provas/diligências. Ressalvar fontes atuais, regras locais, avaliação contábil e regimes de ativos específicos a verificar. Checklist: dolo não presumido; momento inventariante/herdeiro separado; legitimidade e MP conferidos; colação/sobrepartilha/sanção distintas; prazo sem marco automático; sistemas e sigilo respeitados; perdas e danos demonstrados; nenhuma sanção/registro/bloqueio executado pelo modelo.

## Dicas

• Omissão ou suspeita não equivalem automaticamente a sonegação dolosa. Documente a conduta e permita contraditório.
• Diferencie herdeiro e inventariante ao analisar o momento processual; considere o recorte atualizado do REsp 2.296.199/SC sem universalizar.
• Não conte dez anos sempre da partilha: apure ciência inequívoca, contexto da ocultação e causas legais.
• Colação pode envolver valores e bens doados em vida; ocultação dolosa de bem sujeito à colação também pode importar pena de sonegados.
• Sobrepartilha, restituição, perda da quota sobre o bem, remoção e contas têm pressupostos diferentes. Não presumir perda da meação ou de toda a herança.
• Pesquisas financeiras e tutela são medidas fundamentadas e autorizadas, não operações automáticas do advogado ou tabelião.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
