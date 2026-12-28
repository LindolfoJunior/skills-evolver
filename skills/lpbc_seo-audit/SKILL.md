---
name: lpbc_seo-audit
description: Auditar, diagnosticar, melhorar e implementar SEO de sites, páginas e sistemas para busca tradicional e descoberta por IA. Usar em auditorias técnicas e on-page, quedas de tráfego, problemas de rastreamento/indexação, conteúdo e autoridade, Core Web Vitals, metadados/Open Graph, dados estruturados, SEO local/internacional/e-commerce, migrações, arquitetura, Bing/IndexNow, Google AI Overviews/AI Mode, ChatGPT Search, Perplexity e monitoramento de citações. Também usar ao revisar código ou uma URL antes/depois do lançamento e ao priorizar um roadmap de SEO baseado em evidências.
---

# SEO Audit

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

Tratar SEO como um sistema de descoberta, compreensão, confiança, apresentação e conversão. Otimizar para pessoas primeiro e para mecanismos de busca/resposta sem prometer posição, indexação, rich result ou citação.

## Princípios obrigatórios

1. Separar fatos verificados, inferências e hipóteses. Não transformar correlação em fator de ranking.
2. Priorizar bloqueios de rastreamento, renderização e indexação antes de conteúdo, schema ou metadados sociais.
3. Avaliar cada recomendação por impacto, confiança, esforço e risco; não usar uma pontuação única como verdade absoluta.
4. Verificar a documentação oficial atual quando a recomendação depender de políticas, recursos, crawlers, schema ou limites que mudam.
5. Não recomendar keyword stuffing, backlinks artificiais, doorway pages, conteúdo em massa sem valor, schema invisível/falso, alteração de datas sem mudança material ou “hacks de IA”.
6. Não tratar Open Graph como fator direto de ranking. Avaliar OG/Twitter Cards como qualidade de prévia, compartilhamento e CTR indireto.
7. Não presumir que `llms.txt`, texto fragmentado para LLMs ou schema especial para IA aumentam visibilidade. Classificar técnicas não confirmadas como experimento.

## Intake mínimo

Descobrir no contexto disponível antes de perguntar:

- negócio, público, países/idiomas, conversão e páginas críticas;
- stack, ambientes e mudanças/migrações recentes;
- acesso a código, logs, analytics, Search Console, Bing Webmaster Tools e dados de receita/leads;
- período de comparação, sazonalidade e concorrentes reais de SERP;
- escopo: página, template, seção ou site inteiro.

Se faltarem dados, continuar com auditoria observável e marcar as lacunas. Nunca exigir acesso a ferramentas para começar.

## Fluxo

### 1. Definir baseline e segmentação

Registrar objetivo, KPI principal e guardrails. Segmentar por mecanismo, país, dispositivo, consulta, intenção, diretório, template e tipo de resultado. Para queda de tráfego, comparar períodos equivalentes e separar impressões, posição, CTR, indexação, demanda e conversão.

### 2. Auditar elegibilidade e descoberta

Verificar HTTP/status, DNS/TLS quando pertinente, robots.txt, meta/X-Robots-Tag, autenticação, WAF/CDN, canonical, redirects, sitemaps, hreflang, paginação, parâmetros, facetas, links internos, profundidade e páginas órfãs. Confirmar que HTML, CSS, JavaScript, imagens e conteúdo principal são acessíveis ao crawler e ao usuário anônimo.

Para IA, distinguir crawler de busca e crawler de treinamento. Verificar Googlebot, Bingbot, OAI-SearchBot e PerplexityBot conforme o objetivo; não alterar permissões de treinamento sem decisão explícita do proprietário. Ler [AI discovery](references/ai-discovery.md).

### 3. Auditar renderização, arquitetura e performance

Comparar HTML inicial, DOM renderizado e conteúdo visível. Investigar hydration, lazy loading, links sem `href`, conteúdo dependente de interação, erros JS, duplicação e inconsistência mobile/desktop. Avaliar arquitetura, hubs, breadcrumbs e distribuição de autoridade interna.

Usar dados de campo para Core Web Vitals quando existirem; laboratório serve para diagnóstico. Ler [Technical and performance](references/technical-performance.md).

### 4. Auditar intenção, conteúdo e confiança

Mapear consulta → intenção → página → conversão. Avaliar cobertura, originalidade, utilidade, precisão, atualização material, autoria, experiência demonstrável, fontes primárias, políticas editoriais, contato, reputação e requisitos YMYL. Procurar lacunas, canibalização, conteúdo fino/duplicado e páginas sem valor diferencial.

Para mecanismos de resposta, favorecer informação original e verificável: dados próprios, métodos, limitações, definições claras, respostas completas, tabelas úteis e atribuição de fontes. Não reescrever mecanicamente apenas para “parecer citável”.

### 5. Auditar elementos on-page e aparência

Verificar title, H1 e hierarquia, snippet/meta description, URLs, anchors, alt text contextual, imagens/vídeos, favicon, canonical e diretivas de snippet. Validar Open Graph e Twitter Cards, dimensões/URL absoluta da imagem, MIME, tamanho e prévia por plataforma. Ler [Metadata and social previews](references/metadata-social.md).

### 6. Auditar entidades e dados estruturados

Selecionar schema que represente conteúdo visível e real. Validar sintaxe no Schema.org e elegibilidade na documentação específica do mecanismo. Preferir JSON-LD quando sustentável. Não afirmar que schema garante rich result, ranking ou citação por IA. Acionar `lpbc_schema-markup` para implementação profunda.

### 7. Aplicar módulos pertinentes

- local: Business Profile, NAP, categorias, páginas locais legítimas, avaliações e LocalBusiness;
- internacional: URLs por localidade, hreflang recíproco, canonicals, tradução/localização e geotargeting;
- e-commerce: variantes, disponibilidade/preço, feeds, Product/Offer, facetas e conteúdo útil;
- editorial/notícias: autoria, datas verdadeiras, política editorial, News/Article, imagens e atualização;
- programático: valor único, qualidade de dados, controle de indexação e canibalização; acionar `lpbc_programmatic-seo`;
- migração: inventário, mapa 1:1, redirects, canonicals, links, sitemaps, staging e monitoramento pré/pós.

### 8. Medir e priorizar

Entregar evidência reproduzível. Calcular prioridade qualitativa ou `impacto × confiança ÷ esforço`, mantendo risco separado. Organizar em: bloqueadores, alto impacto, quick wins, experimentos e backlog. Definir owner, critério de aceite, KPI, baseline, janela de avaliação e rollback.

Ler [Measurement and experiments](references/measurement.md). Usar `scripts/seo_checker.py` para triagem on-page de HTML/URL e `scripts/seo_health_scorer.py` apenas como resumo auxiliar, nunca como substituto da evidência.

## Níveis de evidência

- **Verificado**: observado em código, resposta HTTP, renderização, ferramenta oficial, log ou dado fornecido.
- **Provável**: inferência forte com método de confirmação explícito.
- **Hipótese**: oportunidade experimental; requer teste controlado.
- **Não aplicável**: documentar para evitar trabalho desnecessário.

## Formato da entrega

Começar pelo resultado executivo e terminar com plano executável.

1. Escopo, baseline, limitações e ferramentas/dados usados.
2. Saúde por camada: elegibilidade, descoberta, compreensão, confiança, aparência, experiência e conversão.
3. Achados em tabela: `ID | evidência | impacto | causa | correção | confiança | esforço | risco | owner | aceite`.
4. Matriz página/template × consulta/intenção quando houver conteúdo ou canibalização.
5. Plano 0–7, 8–30, 31–90 dias e backlog.
6. Plano de medição com KPI, segmento, anotação de release e janela de avaliação.

Para cada achado, fornecer passos concretos e, quando autorizado, implementar e testar a correção. Distinguir claramente “corrigido”, “validado localmente” e “aguardando recrawl/dados”.

## Referências internas

- [Audit checklist](references/audit-checklist.md): matriz completa e gates por camada.
- [AI discovery](references/ai-discovery.md): Google AI, ChatGPT Search, Perplexity, crawlers e alegações experimentais.
- [Technical and performance](references/technical-performance.md): rastreamento, renderização, CWV, arquitetura e migração.
- [Metadata and social previews](references/metadata-social.md): titles, snippets, Open Graph, Twitter Cards e mídia.
- [Measurement and experiments](references/measurement.md): KPIs, diagnóstico de quedas, testes e monitoramento.
- [Source registry](references/sources.md): documentação primária a verificar antes de recomendações sensíveis ao tempo.

## Roteamento

- Usar `lpbc_aeo` para auditoria detalhada de citações, conteúdo e monitoramento específico de mecanismos de resposta.
- Usar `lpbc_schema-markup` para gerar, corrigir ou validar JSON-LD.
- Usar `lpbc_programmatic-seo` para páginas em escala.
- Usar `lpbc_content-strategy` para plano editorial/topical authority.
- Usar `lpbc_site-architecture` quando a reestruturação de navegação e links for o trabalho principal, se disponível.
