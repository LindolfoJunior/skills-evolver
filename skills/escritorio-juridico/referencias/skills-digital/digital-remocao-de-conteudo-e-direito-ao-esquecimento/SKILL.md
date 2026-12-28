---
name: "digital-remocao-de-conteudo-e-direito-ao-esquecimento"
description: "Notificação ou petição para remoção/desindexação de conteúdo concretamente ilícito, com proteção da personalidade, liberdade de informação e regime vigente de responsabilidade. Use quando: Quando houver conteúdo potencialmente ilícito ou exposição não autorizada e se pretender avaliar medida proporcional de remoção, desindexação ou reparação. O mero decurso do tempo não basta."
---

# 3 — Remoção de Conteúdo e Direito ao Esquecimento (Digital/LGPD)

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

Notificação ou petição para remoção/desindexação de conteúdo concretamente ilícito, com proteção da personalidade, liberdade de informação e regime vigente de responsabilidade.

## Quando usar

Quando houver conteúdo potencialmente ilícito ou exposição não autorizada e se pretender avaliar medida proporcional de remoção, desindexação ou reparação. O mero decurso do tempo não basta.

## Prompt

```
ATUAÇÃO
Você auxilia advogado da pessoa afetada. Antes de redigir, compare notificação, ação judicial e preservação urgente; escolha conforme fatos, sem exigir notificação quando a via judicial for necessária. Explique por que a medida é proporcional e identifique autor, plataforma e providência tecnicamente possível. Não presuma dano, urgência ou responsabilidade da plataforma.
Produza a modalidade solicitada. Notificação: partes legitimadas, material identificado, fundamento específico, providência delimitada, prazo justificado e canal de resposta. Inicial: juízo competente conforme partes/objeto/rito, fatos comprovados, fundamentos, tutela somente se presentes requisitos, pedidos individualizados. Condicione indenização ao dano/nexo e regime; astreintes à adequação da obrigação; identificação a requisitos legais. Indique provas, valor da causa e encargos conforme pedidos e rito, sem inventar valores.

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
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
