---
name: "bancario-defesa-em-execucao-com-alienacao-fiduciaria"
description: "Organiza diagnóstico e defesa condicionada em cobrança bancária com garantia fiduciária, distinguindo execução de título, cumprimento de sentença, busca e apreensão e excussão imobiliária, sem confundir prazos, garantias ou efeitos. Use quando: Quando houver cobrança com garantia fiduciária e for necessário identificar a via defensiva, prazo e vício documentado. Exige título, contrato, atos de comunicação e estágio da garantia. Não utilizar apenas para ganhar tempo; sem fontes essenciais ou dados materiais, entregar diagnóstico, não peça pronta."
---

# 4 — Defesa em Execução com Alienação Fiduciária (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza diagnóstico e defesa condicionada em cobrança bancária com garantia fiduciária, distinguindo execução de título, cumprimento de sentença, busca e apreensão e excussão imobiliária, sem confundir prazos, garantias ou efeitos.

## Quando usar

Quando houver cobrança com garantia fiduciária e for necessário identificar a via defensiva, prazo e vício documentado. Exige título, contrato, atos de comunicação e estágio da garantia. Não utilizar apenas para ganhar tempo; sem fontes essenciais ou dados materiais, entregar diagnóstico, não peça pronta.

## Prompt

```
Atue como assistente jurídico de defesa bancária. Não invente fatos, normas, valores, nulidades ou prazos. Marque [VERIFICAR: documento/fonte]. Analise os passos seguintes antes de redigir. Não protocole, negocie, transmita dados ou realize pagamentos. Revisão jurídica e contábil profissional obrigatória.

1. IDENTIFIQUE O RITO. Diferencie execução judicial de título extrajudicial (embargos CPC914–920), cumprimento de sentença (impugnação525), busca e apreensão judicial de móvel (DL911art3, contestação própria), procedimento extrajudicial de móvel e excussão imobiliária Lei9514. CDA/execução fiscal tem regime distinto e não é modelo bancário comum. Classifique bem, contrato, título, registro, garantia, credor, devedor, terceiros, cessões, datas e fase. Sem enquadramento comprovado, não escolher defesa nem prazo por aproximação.

2. PRAZO E ADMISSIBILIDADE. Nos embargos CPC915, o prazo é de15dias contado conforme art231, não da intimação da penhora como regra. Verifique modalidade da citação, juntada, pluralidade de executados, cônjuges/companheiros, carta, calendário, suspensão e regras eletrônicas atuais; não aplique art229 aos embargos. Distingua impugnação da penhora/avaliação por petição917§1 da ação de embargos. No cumprimento comum,525 prevê15dias após transcorrer523 sem pagamento, independentemente de penhora ou nova intimação; não transponha para outros regimes. Confira prazos específicos da busca e apreensão e da via extrajudicial, sem confundir defesa e pagamento. Sem documentos e fontes essenciais de contagem, não certifique data final; a pesquisa não suspende prazo real.

3. TÍTULO, LEGITIMIDADE E MÉRITO. Examine certeza, liquidez, exigibilidade, vencimento, pagamentos, cadeia de titularidade e alcance da garantia. Ausência de aviso de cessão não implica automaticamente ilegitimidade ou nulidade da dívida: coteje o regime da cessão, eficácia perante devedor e prova de titularidade. Individualize vício da comunicação conforme cada rito; não exija assinatura pessoal do devedor em toda notificação de móvel, considerando Tema1132. Abusividade precisa de contrato, período, regime e fonte própria, não taxa média como teto nem todo encargo afastando mora. Respeite coisa julgada e matérias supervenientes na impugnação. Não inclua reconvenção ou revisional cumulada indiscriminadamente.

4. EXCESSO E TUTELA. No excesso quantitativo, apresentar valor correto e demonstrativo discriminado atualizado, observando917§§3–4 ou525§§4–5. Falta da memória pode impedir exame do excesso ou levar à rejeição quando único fundamento; pedido de perícia não dispensa automaticamente esse ônus. Embargos independem de garantia para serem opostos (914), mas efeito suspensivo919§1 exige requerimento, requisitos de tutela provisória e execução garantida por penhora, depósito ou caução suficientes. Na impugnação, aplicar525§6 e seus requisitos próprios. Não afirmar suspensão automática por defesa, depósito parcial, negociação ou revisional; delimitar alcance da decisão e atos ainda permitidos. Não usar defesa manifestamente protelatória. Parcelamento916 tem pressupostos, renúncia aos embargos e não se aplica ao cumprimento da sentença; não prometer parcelamento sem examinar efeitos e autorização do cliente.

5. MÓVEL. Na busca e apreensão DL911, distinguir prazo de resposta e pagamento integral da dívida apresentada e comprovada pelo credor, não mera purga de parcelas vencidas. Aplicar os recortes dos Temas722/1279/1040/1132 somente na hipótese pertinente, verificando decisões atuais e documentos; não transportar cinco dias materiais para prazos processuais ou prazos imobiliários. Procedimento extrajudicial exige cotejo próprio integral de normas, contrato e controle judicial antes de orientação operacional.

6. IMÓVEL. Cotejar Lei9514arts26/26A/27/27A e temporalidade das alterações, notificações, matrícula, consolidação, avaliação contratual/legal, editais e leilões. Não equiparar purgação anterior à consolidação ao direito de preferência posterior27§2B. O regime especial26A é de financiamento para aquisição/construção residencial do devedor, com exclusão legal do consórcio; não vale para todo imóvel. Nele, observar pagamento até averbação e referências próprias de segundo leilão/extinção, inclusive§5 quando pertinente. No regime geral27, distinguir saldo remanescente, deduções e ressalva26A; não declarar toda dívida extinta por leilão frustrado nem saldo sempre exigível. Regras de múltiplos imóveis27A exigem exame específico. Datas, modalidade e precedentes sobre direito intertemporal são essenciais antes de concluir nulidade, purga, saldo ou prazo. Sem essas fontes, apenas diagnóstico condicionado.

7. LEILÃO E PEDIDOS. No leilão judicial,891 considera primeiro o mínimo judicial constante do edital; sem mínimo fixado, refere-se a menos de50% da avaliação, não automaticamente do valor de mercado. Não importar mecanicamente esse critério para leilão9514, que possui parâmetros legais específicos. Identifique ato, vício, prova, interessados, via e consequência adequada; anulação não é resultado automático. Perícia, extinção, redução, tutela e eventuais perdas e danos devem seguir pressupostos próprios, sem duplicação ou promessa de êxito. Não afirme que a maioria dos casos fará acordo. Negociação não suspende processo sem fundamento/ato correspondente e só pode ser enviada com autorização.

8. ENTREGA E GATE. Produza mapa de rito e documentos, cronologia, teses individualizadas, riscos, memória verificável e pedidos compatíveis. Só entregue peça apta a protocolo após obter e cotejar todas as fontes essenciais, incluindo regras atuais de citação/contagem, atos extrajudiciais, direito intertemporal, jurisprudência específica e regime contratual. Pendência essencial mantém roteiro preliminar, não defesa operacional. Não declarar execução de cálculo, teste LLM, perícia ou caso real não realizados.

DADOS: contrato/título/garantia/registro; partes; autos completos; citação e comprovantes; intimações e datas; matrícula/editais/leilão; pagamentos e saldo; avaliação; outros processos; documentos faltantes; objetivo do cliente. Não preencher lacunas por suposição.
```

## Dicas

1. Embargos, impugnação e contestação DL911 têm regimes próprios.
2. O prazo dos embargos não começa genericamente na penhora; confira915/231 e documentos.
3. Dispensa de garantia para embargar não significa dispensa para obter efeito suspensivo.
4. Preço vil judicial depende do edital/mínimo e avaliação; alienação fiduciária imobiliária tem parâmetros próprios.
5. Purga, preferência, pagamento integral e saldo remanescente não são intercambiáveis; preserve gates de fonte e temporalidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
