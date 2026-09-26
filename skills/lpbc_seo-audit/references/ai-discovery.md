# Descoberta por IA e mecanismos de resposta

## Regra central

Tratar “IA” como vários produtos com controles e índices distintos. Verificar documentação atual antes de editar robots.txt ou afirmar como uma plataforma seleciona fontes.

## Google AI Overviews e AI Mode

- Aplicar os fundamentos de SEO; a página precisa estar indexada e elegível para snippet.
- Permitir Googlebot e garantir conteúdo importante em texto, links internos, boa experiência e dados estruturados coerentes com o visível.
- Não exigir arquivo especial, schema exclusivo, `llms.txt` ou fragmentação artificial.
- Medir no Search Console conforme a documentação vigente; não inventar separação que a interface não forneça.

## ChatGPT Search

- Verificar se `OAI-SearchBot` está permitido no robots.txt, WAF e CDN para inclusão de conteúdo em resumos/snippets.
- Tratar `GPTBot` (treinamento) separadamente de `OAI-SearchBot` (busca). Uma decisão sobre busca não autoriza treinamento e vice-versa.
- Confirmar IPs e user agents na documentação oficial atual.
- Monitorar referrals identificáveis e executar testes de consultas representativas, registrando data, localidade e variação de resposta.

## Perplexity

- Verificar `PerplexityBot` para descoberta/indexação e `Perplexity-User` para fetch iniciado pelo usuário, conforme documentação atual.
- Não depender apenas do user agent; WAFs podem exigir ranges oficiais.
- Registrar consultas e citações com data, porque respostas variam.

## Conteúdo recuperável e citável

Recomendar somente quando melhora também a utilidade humana:

- resposta direta seguida de contexto, método, limitações e fontes;
- dados próprios e evidência de primeira mão;
- autores e organizações identificáveis;
- datas de publicação/modificação verdadeiras;
- URLs estáveis, canonicals corretos e texto acessível sem interação;
- tabelas e listas quando forem a forma natural da informação;
- referências primárias próximas às alegações.

## Classificação de alegações

| Alegação | Tratamento |
|---|---|
| Fundamentos de SEO ajudam a descoberta | Base operacional |
| Permitir crawler de busca da plataforma | Requisito técnico condicionado ao objetivo |
| Schema ajuda compreensão/rich results elegíveis | Recomendação, sem garantia de ranking/citação |
| `llms.txt` aumenta visibilidade | Experimental; não afirmar sem evidência por plataforma |
| “Chunking para LLM” melhora Google AI | Não recomendar como hack |
| Mais menções autênticas/autoridade podem ajudar descoberta | Hipótese contextual; não comprar/manipular menções |

## Auditoria

1. Definir em quais plataformas o negócio quer aparecer e quais usos de treinamento aceita.
2. Testar robots.txt, meta robots, X-Robots-Tag, WAF/CDN e acesso anônimo.
3. Verificar indexação clássica e conteúdo renderizado.
4. Avaliar originalidade, entidades, autoria, evidência e atualidade.
5. Criar conjunto fixo de consultas e registrar presença, link/citação, exatidão e referral.
6. Reavaliar após mudanças sem atribuir causalidade a um único teste não controlado.
