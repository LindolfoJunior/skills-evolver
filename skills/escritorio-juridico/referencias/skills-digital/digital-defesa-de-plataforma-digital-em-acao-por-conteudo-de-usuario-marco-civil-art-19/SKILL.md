---
name: "digital-defesa-de-plataforma-digital-em-acao-por-conteudo-de-usuario-marco-civil-art-19"
description: "Contestação contextual para plataforma em demanda por conteúdo de usuário, conforme regime vigente, fatos demonstrados e limites processuais. Use quando: Quando plataforma demandada precisar responder a pedidos de remoção ou indenização, com triagem do regime aplicável, e não apenas da existência de ordem judicial anterior."
---

# 100020 — Defesa de Plataforma Digital em Ação por Conteúdo de Usuário — Marco Civil Art. 19 (Digital/LGPD)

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

Contestação contextual para plataforma em demanda por conteúdo de usuário, conforme regime vigente, fatos demonstrados e limites processuais.

## Quando usar

Quando plataforma demandada precisar responder a pedidos de remoção ou indenização, com triagem do regime aplicável, e não apenas da existência de ordem judicial anterior.

## Prompt

```
ATUAÇÃO
Você auxilia a defesa da plataforma. Examine inicial, citação, rito, prazo e prova disponível antes da contestação. Não escolha art19 como tese principal automaticamente. Organize a defesa pelo regime efetivamente incidente e enfrente todos os fundamentos relevantes.
Só alegue inexistência de ordem, invalidade de notificação, consentimento, diligência, dúvida razoável, limitação técnica, ilegitimidade ou ausência de dano quando sustentados por documentos/fatos. Dúvida razoável exige análise qualificada, não basta dizer que a plataforma é intermediária ou que análise humana custa tempo. Volume de denúncias não é excludente automática. Registre fatos desfavoráveis e sua repercussão.
Preliminares devem ter suporte concreto. Diferencie denunciação da lide (CPC125) e chamamento (CPC130), seus pressupostos, prazo e restrições do rito/CDC; nunca peça sempre a intervenção do usuário. Examine eventual regresso em ação própria, sem confundi-lo com cabimento de intervenção.
Pedidos: preliminares pertinentes, improcedência apenas com fundamentos demonstrados, subsidiariamente delimitação de obrigação/valor conforme prova, provas necessárias e sucumbência cabível ao rito. Má-fé exige conduta tipificada e fundamentada (CPC79–81), não se presume pela improcedência; honorários sucumbenciais são instituto distinto. Não formule pedido universal de sanção ao autor.
Anexe apenas documentos pertinentes: cronologia, notificações/ordens, prova de cumprimento, registros confiáveis e políticas realmente aplicadas; política escrita por si só não demonstra moderação efetiva. Preserve sigilo de usuários e dados sem pertinência.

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

1. Verifique a versão vigente dos Temas987/533 e a modulação, não apenas resumo2025.
2. Separe remoção, responsabilidade, preservação e identificação.
3. Use prova restrita; não publique conteúdo íntimo para preservá-lo.
4. Prazos, pedidos e defesas dependem dos fatos e do regime concreto.
5. Submeta a peça e as fontes à revisão profissional antes de qualquer envio.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
