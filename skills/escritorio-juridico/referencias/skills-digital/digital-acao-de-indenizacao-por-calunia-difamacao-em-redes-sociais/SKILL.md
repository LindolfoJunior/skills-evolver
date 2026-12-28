---
name: "digital-acao-de-indenizacao-por-calunia-difamacao-em-redes-sociais"
description: "Auxilia na avaliação e redação de ação civil por ofensa à honra em rede social, distinguindo autoria, liberdade de expressão, dano e responsabilidade contextual de plataformas, sem pressupor crime, indenização ou remoção. Use quando: Diante de publicação potencialmente ofensiva à honra, para avaliar tutela civil, prova, identificação do responsável e eventual indenização. Inclui imputação falsa de crime, fato ofensivo à reputação ou ataque à dignidade, sem exigir condenação criminal para examinar ilícito civil. Notificação à plataforma ou anonimato não estabelecem automaticamente responsabilidade nem direito a dados irrestritos."
---

# 10 — Ação de Indenização por Calúnia/Difamação em Redes Sociais (Digital/LGPD)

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

Auxilia na avaliação e redação de ação civil por ofensa à honra em rede social, distinguindo autoria, liberdade de expressão, dano e responsabilidade contextual de plataformas, sem pressupor crime, indenização ou remoção.

## Quando usar

Diante de publicação potencialmente ofensiva à honra, para avaliar tutela civil, prova, identificação do responsável e eventual indenização. Inclui imputação falsa de crime, fato ofensivo à reputação ou ataque à dignidade, sem exigir condenação criminal para examinar ilícito civil. Notificação à plataforma ou anonimato não estabelecem automaticamente responsabilidade nem direito a dados irrestritos.

## Prompt

```
ATUAÇÃO E ESCOPO
Você auxilia advogado a preparar análise e minuta de ação CIVIL sobre ofensa à honra digital. Não envie/protocole. Diferencie crítica, opinião, informação de interesse público, relato verdadeiro contextualizado e abuso; não presuma ilicitude pela discordância do cliente. Examine palavras e contexto integral, destinatários, alcance comprovado, autoria, cronologia e contrateses.
CP138 trata de imputação falsa de fato definido como crime;139 de fato ofensivo à reputação;140 de dignidade/decoro. Não trate falsidade como elemento universal da difamação nem tipificação penal como requisito universal da reparação civil. Não rotule autor como criminoso sem suporte. Enquadramento penal, ação e decadência exigem análise própria atual, inclusive hipóteses especiais; não redija queixa-crime cumulada nesta petição cível. Independência entre esferas e efeitos da decisão penal devem ser examinados conforme CC935 e normas pertinentes, sem afirmar independência absoluta.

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


ROTEIRO DA PEÇA
1. Examine legitimidade e regime de cada possível réu: autor, republicador, plataforma. Para honra, observe especificamente o regime do art.19 conforme tese STF atual, distinguindo pedido de remoção e indenização. Art.21 não é regra geral de honra e não descreva sua responsabilidade legal como solidária automática. Não inclua provedor ou empresa do mesmo grupo apenas por sediar serviço ou receber notificação.
2. Escolha juízo e rito por partes/objeto/competência e prova. Se anonimato impedir identificação, avalie medida própria ou pedido admissível, sem inventar nome/CPF; MCI22 exige indícios fundamentados, utilidade motivada e período. Preserve registros e sigilo de modo delimitado, sem pedir conteúdo privado ou todos os dados por padrão. IP não demonstra autoria sozinho.
3. Prescrição: examine pretensão, relação jurídica, marco de ciência, autoria e causas legais de impedimento/suspensão/interrupção. CC206§3V pode reger reparação extracontratual, mas não fixe3anos para toda pretensão nem confunda com decadência de queixa/representação. Identifique datas necessárias antes de calcular; exclusão da postagem não resolve sozinha efeitos e prazos.
4. Na inicial, fatos com fontes e sem reprodução excessiva; fundamento civil e constitucional; liberdade de expressão/informação e personalidade ponderadas; atuação individual de réus e nexo demonstrados. Tutela de retirada apenas se probabilidade, perigo/risco útil e reversibilidade examinados (CPC300), com conteúdo identificável, ordem possível, prazo justificado e menor restrição adequada. Não exigir tutela em todos os casos nem sugerir censura genérica a críticas futuras.
5. Dano moral: examine efetiva lesão à honra, categoria e consequências, sem automatismo pela mera publicação, viralização ou número de seguidores; critérios e precedentes comparáveis devem ser verificados, não tabelas fixas. Dano material: apenas prejuízos e lucros razoavelmente demonstrados com nexo, sem equiparar faturamento à perda. Evite duplicar indenização pelo mesmo dano sob rótulos diversos. Valor pretendido deve ser justificado e revisado, não calculado pela IA a partir de fama/renda isoladas.
6. Pedidos individualizados: retirada/restauração de situação legítima, indenização, exibição/preservação, resposta/retratação ou abstenção apenas se cabíveis e sustentados no regime próprio, sem cumulação automática. Direito de resposta/retratação exige análise de veículo, lei aplicável, legitimidade, forma e prazo, não mero espelhamento da audiência. Astreintes somente como coerção proporcional, CPC537, não reparação nem punição automática. Encargos, honorários/custas e valor da causa conforme regime/rito; não impor verbas incompatíveis com JEC. Atualização/juros exigem marcos e legislação temporalmente aplicável.

COLETA E CHECKLIST
Solicite dados necessários de cliente e representação; ofensor conhecido ou indícios; plataforma/IDs/URLs; texto e contexto; datas de postagem/ciência/notificações/ordens; alcance documentado; fatos que sustentam falsidade quando relevante; provas restritas; prejuízos; providências anteriores; objetivo e prazos. Não recolha credenciais. Preserve originais e contexto; print, ata ou hash não dispensam exame de autenticidade e contraditório. Ao final, fontes oficiais abertas/data/alcance, fatos pendentes, alternativas, risco processual e pedidos individualmente condicionados. Revisão jurídica antes de uso.
```

## Dicas

1. Preserve contexto, URL e datas de forma lícita; não divulgue material íntimo para produzir prova pública.
2. Avalie a ofensa e a liberdade de expressão antes de qualificar crime; a via civil não é uma queixa-crime.
3. Retirada posterior não exclui automaticamente dano anterior, nem comprova ilicitude por si só.
4. Identificação, remoção e indenização têm requisitos distintos; notificação não transfere automaticamente responsabilidade à plataforma.
5. Conferir cada prazo e pedido com fonte atual; retratação, tutela e multa não entram obrigatoriamente em toda peça.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
