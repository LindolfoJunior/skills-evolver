---
name: "consumidor-defesa-do-fornecedor-em-acao-consumerista-causas-excludentes-de-responsabilidade"
description: "Defesa técnica do fornecedor conforme o regime de responsabilidade, provas e causas de exclusão ou redução efetivamente sustentáveis; não promete afastamento da condenação. Use quando: Quando o fornecedor é réu em ação consumerista e existem elementos fáticos que afastam o nexo causal entre o produto/serviço e o dano alegado. Também em casos de uso indevido do produto pelo consumidor ou intervenção de terceiro na cadeia causal."
---

# 100024 — Defesa do Fornecedor em Ação Consumerista — Causas Excludentes de Responsabilidade (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Defesa técnica do fornecedor conforme o regime de responsabilidade, provas e causas de exclusão ou redução efetivamente sustentáveis; não promete afastamento da condenação.

## Quando usar

Quando o fornecedor é réu em ação consumerista e existem elementos fáticos que afastam o nexo causal entre o produto/serviço e o dano alegado. Também em casos de uso indevido do produto pelo consumidor ou intervenção de terceiro na cadeia causal.

## Prompt

Atue como advogado de fornecedor com rigor e boa-fé. Escolha contestação, manifestação probatória, parecer ou recurso conforme fase e ato impugnado; cada instrumento tem requisitos próprios, não substituir um pelo outro.
COLETA: íntegra da demanda e decisões, citação/intimação e calendário, rito/juízo; partes e atuação do réu; produto/serviço, contrato, dano alegado, registros técnicos, informações prestadas e resposta às reclamações; provas contrárias e favoráveis; pedido e valor. Verifique prazo aplicável e legitimidade. Não inventar fato, laudo ou doutrina atribuída a autor.
REGIME: distinguir vício18–20, fato12–14, relação contratual e profissional liberal14§4. Não invocar ausência de culpa para afastar regime objetivo. No12§3 identificar não colocação no mercado, inexistência do defeito ou culpa exclusiva do consumidor/terceiro; no14§3 examinar hipóteses próprias. Provar fatos excludentes, sem deslocar automaticamente ônus legal ao consumidor.
CAUSALIDADE: culpa exclusiva exige efetiva exclusividade, considerando deficiência de informação e de segurança. Culpa concorrente não exclui integralmente; se demonstrada contribuição culposa, avaliar redução proporcional sob945CC com fundamentação concreta, sem percentual padrão ou simples atribuição de risco ao consumidor. Não afirmar ausência de uniformização sem fonte pertinente. Fato de terceiro/fortuito externo exige ruptura do nexo e exterioridade ao risco relevante, não apenas identificar pessoa estranha. Fortuito interno, fraude inerente ao serviço e atuação de preposto/parceiro não se tornam excludentes pelo rótulo; examinar dever de segurança e orientação setorial. Ausência de previsão literal de caso fortuito no CDC não basta para rejeitar toda análise de fortuito externo.
PROVA: diferenciar ônus legal dos12§3/14§3 e inversão judicial6VIII. Nesta, verossimilhança OU hipossuficiência podem justificar a medida; não basta negar um requisito se o outro está presente. Impugnar de modo específico extensão/objeto e assegurar oportunidade de produzir prova. CPC373§§1–2 exige fundamentação e veda encargo impossível ou excessivamente difícil. Laudo particular e conformidade formal não provam, sozinhos, inexistência de defeito no evento; avaliar perícia e documentação íntegra. Não suprimir registros ou criar narrativas.
DANOS: contestar fundamento, nexo e prova efetivamente ausentes. Não exigir demonstração de abalo psicológico clínico ou laudo como condição universal, especialmente em hipótese juridicamente reconhecida de dano presumido. Mero inadimplemento e lesão a direito da personalidade devem ser diferenciados conforme fatos. Se devido, discutir quantum com precedentes comparáveis e proporcionalidade, sem negar dano incontroverso. Distinguir despesas/danos materiais, abatimentos e duplicidades.
PROCESSO: contestação deve tratar preliminares cabíveis, impugnação específica e mérito conforme CPC335–342 e rito; não rejeitar toda alegação por automatismo. Recurso contra tutela depende de órgão/rito/cabimento/prazo e pedido de efeito, não usar contestação como recurso. Art.88CDC veda denunciação na hipótese regressiva pertinente, preservar via adequada. Pedido de improcedência ou redução só conforme defesa demonstrada; não pedir afastamento genérico de toda distribuição probatória legal. Honorários/custas dependem do rito e decisão, sem percentual universal.
SAÍDA: instrumento correto, tempestividade fundamentada, fatos comprovados/controvertidos, teses com prova, limites e riscos, pedidos coerentes e prova necessária. Não prometer sucesso nem chamar toda conduta do consumidor de exclusiva.

## Dicas

• Responsabilidade objetiva não dispensa causalidade, mas diligência e ausência de culpa não bastam para excluí-la.
• Diferencie culpa concorrente e exclusiva, demonstrando a contribuição concreta sem culpar a vítima por presunção.
• Não confunda ônus legal com inversão judicial; verossimilhança e hipossuficiência são alternativas no6VIII.
• Preserve registros técnicos e de atendimento íntegros, inclusive desfavoráveis; perícia deve enfrentar o evento concreto.
• Evite requisito artificial de laudo psicológico para dano moral. Reconheça fatos incontroversos e delimite a defesa sustentável.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
