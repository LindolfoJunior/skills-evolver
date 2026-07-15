# Metadados, snippets e prévias sociais

## Busca

- Escrever `<title>` único, descritivo e coerente com o conteúdo e H1. Não perseguir limite rígido de caracteres; validar truncamento e clareza por dispositivo/consulta.
- Escrever meta description única como proposta de clique, sabendo que mecanismos podem gerar outro snippet.
- Não usar meta keywords como recomendação de Google SEO.
- Verificar canonical, robots, `max-snippet`, `nosnippet`, `data-nosnippet`, favicon e idioma.

## Open Graph

Validar no HTML inicial:

```html
<meta property="og:title" content="Título específico">
<meta property="og:description" content="Descrição útil">
<meta property="og:type" content="website">
<meta property="og:url" content="https://example.com/canonical">
<meta property="og:image" content="https://example.com/share.jpg">
<meta property="og:image:alt" content="Descrição da imagem">
```

- Usar URL absoluta, HTTPS, resposta 200, MIME correto e imagem pública.
- Informar largura/altura quando útil e testar corte em formatos diferentes.
- Manter título/descrição coerentes com a página, sem exigir igualdade ao title/meta description.
- Para conteúdo localizado, avaliar `og:locale` e alternates.
- Tratar OG como controle de prévia/compartilhamento, não como garantia de ranking.

## Twitter/X Cards

Validar `twitter:card`, `twitter:title`, `twitter:description`, `twitter:image` e alt quando aplicável. Não presumir fallback idêntico em todas as plataformas.

## Mídia

- Imagens: dimensões reais, compressão, formato suportado, `srcset/sizes`, contexto, alt funcional e sitemap quando relevante.
- Vídeo: página assistível, thumbnail estável, transcrição/legenda, metadata e VideoObject quando verdadeiro.
- Testar previews nas ferramentas/depuradores atuais das plataformas; caches podem exigir refresh.

## Evidência do verificador indicado pelo usuário

A ferramenta Ferramentas Já é útil como inspeção de OG e orientação de títulos/descrições. Usá-la como verificador auxiliar, não como fonte definitiva de limites universais ou fator de ranking. Confirmar comportamento nas plataformas de destino.
