# Medição, diagnóstico e experimentos

## Árvore de métricas

- Descoberta: URLs descobertas, crawl, indexação e cobertura por template.
- Visibilidade: impressões, consultas, posição/distribuição, presença em features e citações por IA.
- Aquisição: cliques, CTR e referrals por mecanismo.
- Qualidade: engajamento útil, leads, receita, margem e assisted conversions.
- Saúde: CWV de campo, erros, freshness, disponibilidade e precisão de dados.

## Queda de tráfego

Decompor nesta ordem:

1. tracking/consent/tag mudou?
2. demanda ou sazonalidade mudou?
3. impressões caíram, CTR caiu ou ambos?
4. quais países, dispositivos, consultas, diretórios e templates explicam a perda?
5. houve deploy, migração, incidente, ação manual, update ou mudança de SERP?
6. indexação/canonical/rastreamento mudou?
7. concorrentes ou intenção da consulta mudaram?

Evitar atribuir automaticamente a uma atualização de algoritmo.

## Priorização

Para cada ação registrar:

- impacto esperado: alcance × valor do segmento;
- confiança: evidência e causalidade;
- esforço: desenvolvimento, conteúdo, QA e operação;
- risco: tráfego, receita, compliance, marca e reversibilidade;
- dependências e owner;
- critério de aceite técnico e KPI de negócio.

## Experimentos

- Definir hipótese, população, controle, mudança única, métricas primária/secundárias e guardrails.
- Preferir grupos de páginas comparáveis e séries temporais suficientemente longas.
- Anotar releases, sazonalidade e mudanças externas.
- Validar implementação antes de interpretar resultado.
- Classificar resultado como positivo, negativo, inconclusivo ou inválido; não forçar conclusão.

## Monitoramento de IA

Manter um conjunto versionado de perguntas por intenção. Registrar plataforma, modo, data, localidade, resposta, domínio/URL citada, posição/visibilidade, exatidão e referral. Como respostas são não determinísticas, usar repetição e tendência, não um único prompt.
