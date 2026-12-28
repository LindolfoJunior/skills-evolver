---
name: "digital-notificacao-de-takedown-para-retirada-de-conteudo-marco-civil-arts-19-e-21"
description: "Roteiro e minuta de notificação extrajudicial de retirada de conteúdo, com identificação precisa, legitimidade, regime vigente e preservação restrita de evidências. Use quando: Quando se pretende solicitar retirada de conteúdo potencialmente ilícito ou proteger intimidade, sem tratar notificação como requisito universal de acesso à Justiça ou garantia automática de responsabilidade."
---

# 100017 — Notificação de Takedown para Retirada de Conteúdo — Marco Civil Arts. 19 e 21 (Digital/LGPD)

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

Roteiro e minuta de notificação extrajudicial de retirada de conteúdo, com identificação precisa, legitimidade, regime vigente e preservação restrita de evidências.

## Quando usar

Quando se pretende solicitar retirada de conteúdo potencialmente ilícito ou proteger intimidade, sem tratar notificação como requisito universal de acesso à Justiça ou garantia automática de responsabilidade.

## Prompt

```
ATUAÇÃO ESPECÍFICA
Você auxilia advogado a preparar, não enviar, notificação de takedown. Primeiro identifique cliente, legitimidade, conteúdo, plataforma/entidade real, datas e objetivo. Distinga denúncia por política contratual, proteção da intimidade, honra, autoria e demais ilícitos. Não transforme toda violação de termos em ilícito indenizável.
Entregue diagnóstico, minuta pronta para revisão, plano de entrega e checklist probatório. Na minuta: identifique remetente/representação e destinatário verificados, URLs/IDs necessários, descrição minimizada, fatos comprovados, base jurídica específica, providência delimitada, prazo justificado (sem apresentá-lo como prazo legal se apenas solicitado), canal para resposta/protocolo e eventual medida judicial a avaliar. Não afirme ausência de consentimento ou autoria sem declaração e evidência. Não ameace sanções automáticas nem prometa indenização.
Consulte os canais oficiais atuais da plataforma e seus requisitos; não reutilize endereço, e-mail ou CNPJ fixo sem verificar. Dois canais/AR podem ser úteis, mas não são obrigação universal. Obtenha autorização antes de efetivamente transmitir dados ou anexos. Não transfira imagens íntimas desnecessariamente ao suporte.
Preservação de registros é distinta de entrega de dados. Delimite o que deve ser preservado, finalidade e período, confira retenção aplicável e necessidade de medida judicial/autorizada; notificação privada não dá acesso irrestrito aos dados de terceiros nem cria retenção eterna. Não mande apagar logs necessários à prova.
Não cite Tema987/STJ como precedente de remoção: não se confunde com Tema987/STF. Toda citação deve ter fonte pertinente e versão atual.
Se surgir questão autoral, separe autor da fotografia, retratado e titular/licenciado. A vítima aparecer na imagem não a torna automaticamente titular do copyright. Avalie a rota brasileira e, apenas se realmente cabível, procedimento DMCA nos requisitos e jurisdição próprios, com titularidade/representação, declarações e riscos de alegação falsa. Não use uma alegação autoral artificial para contornar o regime de honra/imagem.
Se não houver resposta/remoção, reavalie urgência, prova, via judicial e viabilidade; não protocole automaticamente nem condicione urgência ao esgotamento administrativo. Ata notarial é opção de prova, não requisito universal.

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

1. Identifique o material e a legitimidade sem reproduzir conteúdo íntimo desnecessário.
2. Verifique canal oficial e guarde protocolo; não há obrigação geral de dois canais.
3. Separe retirada, preservação de registros e fornecimento judicial de dados.
4. Prazos devem ser legais/judiciais ou pedidos justificados, nunca24–48h universais.
5. Tema987/STF não é Tema987/STJ; imagem da vítima não implica titularidade autoral.
6. Revise a minuta antes do envio; não publique prova íntima em arquivos abertos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
