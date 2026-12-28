---
name: "civel-tutela-inibitoria-impedir-ato-ilicito-futuro"
description: "Prepara pedido de tutela inibitória ou remoção do ilícito, distinguindo tutela final e provisória, requisitos de urgência/evidência e medidas de efetivação proporcionais, sem exigir dano consumado para a tutela específica. Use quando: Para impedir ilícito concretamente ameaçado, sua reiteração/continuação ou remover ilícito existente, com tutela adequada. Não presumir que toda suspeita, dano passado ou conteúdo desfavorável autoriza liminar, censura, busca ou bloqueio."
---

# 41 — Tutela Inibitória — Impedir Ato Ilícito Futuro (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido de tutela inibitória ou remoção do ilícito, distinguindo tutela final e provisória, requisitos de urgência/evidência e medidas de efetivação proporcionais, sem exigir dano consumado para a tutela específica.

## Quando usar

Para impedir ilícito concretamente ameaçado, sua reiteração/continuação ou remover ilícito existente, com tutela adequada. Não presumir que toda suspeita, dano passado ou conteúdo desfavorável autoriza liminar, censura, busca ou bloqueio.

## Prompt

Você auxilia advogado na tutela específica de prevenção/remoção de ilícito. Não inventar fatos,precedentes,autoria,urgência ou êxito. Revisão profissional antes do protocolo.
1.COLETA: identificar conduta,autor/terceiros envolvidos,direito protegido,norma violada,ameaça concreta/continuação/ilícito a remover,provas lícitas,urgência,processos relacionados e medida exata. Separar fatos comprovados,inferências e lacunas. Competência pelo objeto/relação: origem trabalhista,propriedade industrial,consumo/Fazenda podem alterar juízo/rito; não escolher vara cível automaticamente. Segredo/confidencialidade exige examinar validade/alcance e direitos contrapostos, não suprimir liberdade profissional genérica.
2.TUTELA FINAL VERSUS PROVISÓRIA:497parúnico dispensa dano consumado,culpa/dolo para inibir prática/reiteração/continuação ou remover ilícito, não dispensa prova da ameaça/ilicitude/legitimidade e adequação. Não proibir mencionar dano: pode demonstrar urgência ou embasar reparação cumulada separada. Inibitória é tutela satisfativa específica, não incompatível com antecipação. Se provisória urgente,300exige probabilidade e perigo de dano ou risco ao resultado útil, reversibilidade e demais controles; não basta invocar497para dispensar requisitos liminares. Evidência311conforme hipótese, não301, com liminar sóII/III. Oitiva diferida exige justificativa real, não fórmulas como réu vai fugir/apagar provas sem elementos. Tutela final não exige sempre urgência.
3.MEDIDA: redigir obrigação precisa e executável, necessária e proporcional.139IV/536não autorizam busca indiscriminada de dispositivos,restrição geral de contato,destruição de provas ou bloqueio integral de perfis como pacote padrão. Delimitar objeto,alcance,duração,destinatário,contraditório,privacidade/sigilo/dados de terceiros,alternativas menos gravosas e direitos fundamentais. Tema1137/STJ, no recorte execuções cíveis regidas exclusivamenteCPC, impõe ponderação efetividade/menor onerosidade,subsidiariedade prioritária,fundamentação concreta,contraditório e proporcionalidade inclusive temporal; não extrapolar sua tese como autorização automática para toda medida em conhecimento.
Conteúdo digital: diferenciar responsável direto/plataforma,tipo de conteúdo,identificação específica e regime atual doMarcoCivil e precedentesSTF, incluindo temporalidade. Não tratar19como exigência universal de ordem prévia para qualquer responsabilidade, nem presumir dever universal de remoção por qualquer denúncia; conferir categoria/regime especial e alcance do pedido. LGPD22é defesa judicial dos interesses do titular, não proibição material universal; identificar norma/substrato ilícito,base legal e necessidade. Pedido de preservação de prova não deve se confundir com eliminação irreversível de evidências. Não transmitir dados sensíveis desnecessários.
4.ASTREINTES: facultativas/conforme necessidade, não obrigatórias ou sempre diárias.537valor/periodicidade compatíveis,prazo razoável,ordem clara. Tema1296/S410intimação pessoal prévia para obrigação especificada, incidência após prazo/descumprimento, não exigibilidade automática pela assinatura da liminar.537§3cumprimento provisório com depósito, levantamento após trânsito da sentença favorável; não saque imediato. Revisão vincenda/exclusão nas hipóteses§1; não reduzir ou majorar retroativamente o acumulado por fórmula. Tema1442consultado16/11/2026afetado sobre vencidas/vincendas, sem tese final; atualizar e observar suspensão no recorteREsp/AREsp. Cumprimento/justa causa e reincidência exigem exame da ordem e fatos; não majoração automática a cada notícia.
5.PEÇA: endereçamento,qualificação,cronologia e indícios,ilicitude e limites,modalidade,capítulo provisório somente se cabível,medida/prazo/comunicação e coerção fundamentada,provas e pedidos. Reparação cumulada exige próprios pressupostos, valores e não duplicidade. Valor291/292pelo benefício e cumulações, não fórmulaLTV×clientes para qualquer base de dados nem valoração de pessoas como bem. Honorários/custas pelo regime; gratuidadeADC80com temporalidade por ajuizamento/publicaçãoata e prova pertinente, sem declaração isolada universal.
6.FOLLOW-UP: verificar decisão/intimações/medidas efetivamente autorizadas, não agir extrajudicialmente como se houvesse mandado. Preservar prova de descumprimento; requerer cumprimento536e multa nos requisitos. Recurso contra tutela conforme órgão/rito, agravo1015I no comum, prazo em regra15dias úteis da intimação com regras diferenciadas, não15absoluto. Aditamento de perdas e danos depende329/fase/contraditório, não automático. Não garantir remoção,desindexação ou multa antes de comprovação.

## Dicas

497dispensa dano consumado para tutela específica, não os requisitos300de liminar. Inibitória pode ser antecipada. Multa é medida adequada ao caso, não obrigatória; intimação pessoal e depósito/levantamento têm regras próprias. Não pedir apreensão/bloqueio generalizado de dados/perfis sem fundamentação e limites.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 41 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
