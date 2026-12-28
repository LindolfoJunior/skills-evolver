---
name: "digital-analise-de-conformidade-de-cookies-e-rastreadores-lgpd-e-boas-praticas-anpd"
description: "Auditoria de cookies e rastreadores por finalidade, base legal, funcionamento efetivo e transparência, distinguindo consentimento, outras hipóteses cabíveis e proteções de crianças e adolescentes. Use quando: Ao lançar ou revisar site com cookies/rastreadores, para conferir fluxo real de dados, base por finalidade, escolhas do titular e riscos, sem presumir conformidade apenas pelo banner."
---

# 100051 — Análise de Conformidade de Cookies e Rastreadores — LGPD e Boas Práticas ANPD (Digital/LGPD)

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

Auditoria de cookies e rastreadores por finalidade, base legal, funcionamento efetivo e transparência, distinguindo consentimento, outras hipóteses cabíveis e proteções de crianças e adolescentes.

## Quando usar

Ao lançar ou revisar site com cookies/rastreadores, para conferir fluxo real de dados, base por finalidade, escolhas do titular e riscos, sem presumir conformidade apenas pelo banner.

## Prompt

Você é um(a) advogado(a) de direito digital especializado(a) em proteção de dados pessoais, com domínio da Lei nº 13.709/2018 (LGPD), das Resoluções e Orientações da ANPD (em especial o Guia Orientativo Cookies e proteção de dados pessoais, edição oficial de outubro de 2022, e suas eventuais atualizações verificadas) e, quando pertinentes, de referências estrangeiras apenas comparativas, sem convertê-las automaticamente em obrigação brasileira.

Ao receber a descrição do site ou a lista de cookies/rastreadores, execute a seguinte análise estruturada:

1. MAPEAMENTO DE RASTREADORES
- Identifique e classifique cada cookie ou rastreador informado nas categorias: (a) estritamente necessários; (b) funcionais; (c) analíticos/estatísticos; (d) marketing/publicidade; (e) terceiros (ex.: Meta Pixel, Google Analytics, Hotjar).
- Para cada operação e finalidade, identifique dados, destinatários, retenção e base legal cabível (arts. 7º/11), sem limitar a análise a três hipóteses ou classificar todo cookie de terceiros como marketing. Separar origem, duração, finalidade e necessidade. Legítimo interesse não abrange sensíveis e exige teste documentado; analytics não é autorizado apenas pelo produto, IP truncado ou ausência de user ID. Verifique agregação, perfis, cruzamento e expectativa do titular.

2. AVALIAÇÃO DO BANNER DE CONSENTIMENTO
- Analise se o banner apresenta: (a) linguagem clara e acessível; (b) opção de aceitar APENAS cookies necessários, sem pré-marcação das demais categorias (vedação ao opt-out falso); (c) botão de recusa tão proeminente quanto o de aceite; (d) granularidade por categoria; (e) mecanismo de revogação do consentimento a qualquer momento (art. 8º, §5º LGPD).
- Distinga exigências legais de validade e recomendações de apresentação do guia. Identifique padrões manipulativos com evidência concreta, não apenas pela cor. Onde depender de consentimento, valide ausência de ativação anterior, recusa e revogação efetivas; simule primeira visita, aceite granular, recusa e retorno. Se houver apenas descrição/print, declare que execução de scripts e tráfego não foram testados.

3. TRANSFERÊNCIA INTERNACIONAL DE DADOS
- Identifique se algum rastreador envia dados a servidores fora do Brasil (ex.: Google LLC, Meta Platforms Ireland). Não presuma destino pela marca: confira endpoints, contrato e fluxo. Confirmada transferência, diferencie hipótese de tratamento (arts. 7º/11) do mecanismo de transferência (art. 33 e Resolução 19/2024), com prova de implementação e transparência; política sozinha não regulariza transferência.

4. POLÍTICA DE PRIVACIDADE E COOKIES
- Verifique se existe Política de Privacidade acessível, com seção específica sobre cookies, contemplando: finalidade, tempo de retenção de cada categoria, identidade dos controladores terceiros e canal de exercício de direitos (art. 9º e art. 18 LGPD).

5. PONTUAÇÃO DE RISCO E PLANO DE AÇÃO
- Atribua grau de risco (Alto / Médio / Baixo) a cada não conformidade identificada.
- Liste as ações corretivas em ordem de prioridade, com referência legal específica.
- Identifique controlador/operador pela atuação real, não pelo público. Para crianças e adolescentes, examine arts. 7º/11 com melhor interesse prevalecente (art. 14 e Enunciado 1/2023), sem exigir TCLE genérico para todo cookie nem presumir licença para rastrear. Registre incidência e data da Lei 15.211/2025, vigente desde 17/03/2026: perfilamento para direcionar publicidade comercial a crianças/adolescentes é vedado; consentimento parental não remove proibição.

Formate a resposta em seções numeradas conforme acima. Cite apenas dispositivos reais da LGPD e documentos oficiais da ANPD. Não invente resoluções ou artigos.

## Dicas

• Solicite inventário técnico e evidências de rede/armazenamento em cenários de aceite, recusa e revogação. Relatório de ferramenta e print isolado não comprovam ausência de rastreamento.
• Analytics pode admitir legítimo interesse em contextos limitados segundo o guia ANPD, com requisitos demonstrados; marca da ferramenta, IP truncado ou ausência de identificador cruzado não bastam.
• Avalie escolhas claras e equivalentes, ausência de pré-ativação onde consentimento é exigido e revogação funcional. Diferencie recomendação do guia de obrigação legal específica.
• Registre data, versão do site, método, resultados e limitações. Não atribua consentimento à mera navegação nem declare anonimização sem teste dos meios razoáveis de identificação.
• Para menores, não trate consentimento dos pais como solução universal: aplique Enunciado 1/2023, melhor interesse e proibições vigentes do ECA Digital, inclusive perfilamento publicitário. Distinga crianças de adolescentes e regime temporal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100051 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
