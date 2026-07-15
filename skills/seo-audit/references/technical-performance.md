# SEO técnico, arquitetura e performance

## Ordem de diagnóstico

1. URL resolve e responde corretamente.
2. Crawler pode acessar.
3. Diretivas permitem indexação.
4. Canonical e redirects comunicam a URL desejada.
5. Conteúdo principal aparece no HTML/renderização.
6. Página é descoberta por links e sitemap.
7. Mecanismo seleciona/indexa a página.
8. Conteúdo atende a intenção e compete.

## Verificações críticas

- status codes, loops/chains, soft 404, 5xx intermitente;
- robots.txt, meta robots e X-Robots-Tag sem conflito;
- canonical absoluto, indexável e coerente com sitemap/hreflang/links;
- sitemap somente com URLs canônicas 200 e `lastmod` verdadeiro;
- hreflang recíproco, códigos válidos e x-default quando pertinente;
- parâmetros/facetas/filtros sem explosão de crawl;
- links HTML rastreáveis com anchors úteis;
- recursos necessários não bloqueados;
- mobile parity e conteúdo não oculto atrás de interação;
- segurança, spam/hack e ações manuais.

## JavaScript

Comparar source HTML, DOM renderizado e captura do crawler. Preferir SSR/SSG/prerender para conteúdo e links críticos quando a arquitetura permitir. Não declarar que CSR “não indexa”; demonstrar o problema concreto de descoberta, renderização, atraso ou inconsistência.

## Core Web Vitals

Usar percentil 75 de dados reais quando disponível:

| Métrica | Bom | Precisa melhorar | Ruim |
|---|---:|---:|---:|
| LCP | ≤ 2,5 s | >2,5–4,0 s | >4,0 s |
| INP | ≤ 200 ms | >200–500 ms | >500 ms |
| CLS | ≤ 0,1 | >0,1–0,25 | >0,25 |

Separar campo de laboratório. Diagnosticar LCP por TTFB, descoberta/prioridade do recurso, download e render delay; INP por tarefas longas, JS e renderização; CLS por mídia sem dimensões, fontes, anúncios e inserções tardias.

## Arquitetura

- Agrupar por intenção e entidade, não apenas volume de keyword.
- Manter páginas importantes próximas de hubs relevantes.
- Encontrar órfãs, becos sem saída e links repetitivos sem valor.
- Preservar consistência entre navegação, breadcrumbs, URLs e canonicals.

## Migrações

Inventariar URLs e métricas; mapear redirects 1:1; atualizar links, canonicals, hreflang e sitemaps; evitar múltiplas grandes mudanças simultâneas; validar staging bloqueado e produção liberada; monitorar 404/5xx, indexação, rankings, tráfego e conversão.
