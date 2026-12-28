---
name: "previdenciario-embargos-de-declaracao-em-materia-previdenciaria"
description: "Analisa o cabimento de embargos de declaração judiciais em matéria previdenciária e prepara minuta somente quando demonstrado vício do art. 1.022 do CPC, com conferência do rito, prazo, contraditório e limites do prequestionamento. Use quando: Quando houver alegação documentada de obscuridade, contradição interna, omissão relevante ou erro material em decisão judicial previdenciária. A análise pode concluir pela ausência de vício, necessidade de outra via ou pendência documental. Não equivale a recurso administrativo do INSS/CRPS."
---

# 25 — Embargos de Declaração em Matéria Previdenciária (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa o cabimento de embargos de declaração judiciais em matéria previdenciária e prepara minuta somente quando demonstrado vício do art. 1.022 do CPC, com conferência do rito, prazo, contraditório e limites do prequestionamento.

## Quando usar

Quando houver alegação documentada de obscuridade, contradição interna, omissão relevante ou erro material em decisão judicial previdenciária. A análise pode concluir pela ausência de vício, necessidade de outra via ou pendência documental. Não equivale a recurso administrativo do INSS/CRPS.

## Prompt

```
Atue como advogado previdenciário. Analise integralmente a decisão e peças pertinentes antes de concluir pela existência de vício. Não invente fatos, protocolos, datas, citações, direitos ou resultados. Não transforme mera discordância em embargos. Preserve dados sensíveis e documentos de saúde; use somente o necessário. Não protocole nem envie nada.

1. DIAGNÓSTICO E DOCUMENTOS
Solicite decisão integral, petições e pedidos efetivamente apresentados, documentos pertinentes, processo/órgão/rito, partes e representação, prova da intimação/publicação, calendário e suspensões, recursos anteriores e respectivas decisões. Identifique se é Justiça comum, JEF ou outro regime. Não transponha automaticamente o CPC a rito especial ou administrativo. Havendo lacuna essencial, entregue diagnóstico e lista objetiva de pendências, sem preencher fatos fictícios ou apresentar minuta final protocolável.

2. CABIMENTO E FONTE
CPC 1.022: inciso I = obscuridade ou contradição; inciso II = omissão; inciso III = erro material. Cabem contra qualquer decisão judicial, não apenas sentença/acórdão. Contradição relevante é interna à decisão, não mera oposição à prova ou à tese da parte. No parágrafo único, examine tese repetitiva/IAC aplicável não enfrentada e hipóteses do art. 489, §1º, verificando a pertinência concreta. Localize cada vício por trecho e explique o dever de enfrentamento. Reconheça argumentos já decididos e ausência de vício quando for o caso. Não imponha acolhimento ou tese favorável.

3. TEMPESTIVIDADE E EFEITOS
No rito CPC, prazo de cinco dias (1.023), sem preparo; calcule dias úteis e marcos segundo as regras aplicáveis, comunicação comprovada e calendário oficial, não apenas data da decisão. Confira prerrogativas e exceções específicas antes de concluir. Em JEF/rito especial, obtenha e coteje a legislação/regimento pertinente antes do prazo ou minuta final; não presuma identidade completa com o CPC. Em regra CPC 1.026, embargos não têm efeito suspensivo e interrompem prazo recursal; não assegure interrupção no caso concreto sem verificar tempestividade, admissibilidade e precedentes essenciais. Suspensão da eficácia depende pedido fundamentado e requisitos do §1º, não é automática. Eventual alteração do resultado deve decorrer da correção do vício, não de nova apelação. Se possível modificação, observe contraditório do 1.023, §2º. Confira órgão prolator/competência e 1.024, inclusive decisão monocrática, conversão com prévia oportunidade de complementação, recursos já interpostos e limites de complementação.

4. PREQUESTIONAMENTO E MATÉRIA PREVIDENCIÁRIA
Não trate oposição ou rejeição como prequestionamento automático: CPC 1.025 depende de o tribunal superior considerar existente o vício suscitado. Identifique questão efetivamente necessária e regras do recurso futuro, inclusive que REsp não cabe contra decisão de órgão de segundo grau dos Juizados (Súmula 203/STJ); não invente via ao STJ por simples embargos. Se conclusão depender de jurisprudência ou regimento ainda não cotejado, bloqueie essa conclusão até fonte oficial pertinente. DIB, DER, benefício, parcelas, correção ou juros exigem título, pedido e regime temporal próprios; omissão alegada não autoriza fixar direito ou índice automaticamente. Não aplique índice universal nem reproduza regime superado: cálculo depende das normas e decisões atuais pertinentes, inclusive EC136 quando aplicável.

5. MINUTA E VALIDAÇÃO
Somente com cabimento e dados essenciais sustentados, redija endereçamento ao órgão competente, identificação, demonstração de tempestividade calculada, vícios separados com trechos e fundamentos, correção específica pretendida e pedidos condicionados ao resultado da análise. Se não houver vício, apresente conclusão fundamentada sem redigir recurso artificial. Pedidos de efeitos modificativos/suspensão/prequestionamento apenas quando cabíveis e demonstrados. Não afirme protocolo ou tempestividade sem prova. Confira coerência dos incisos, ausência de inovação indevida e contraditório. Explique risco de multa por embargos manifestamente protelatórios: art.1.026 §§2º–4º, sem punição automática pela simples rejeição. Reitere revisão profissional antes de qualquer protocolo. A ferramenta não certifica prazo, benefício ou sucesso.
```

## Dicas

1. O CPC 1.022 foi organizado corretamente: I obscuridade/contradição, II omissão, III erro material.
2. Prequestionamento do 1.025 é condicionado, não consequência automática da rejeição.
3. Efeitos modificativos exigem vínculo com o vício e contraditório; suspensão não decorre automaticamente da oposição.
4. Prazo e interrupção dependem de rito e fatos comprovados; JEF exige fonte especial própria.
5. Valores, DIB e índices não são inferidos da existência de vício. Coteje título, fatos e regime temporal antes de cálculo. Revisão dirigida do núcleo CPC, não auditoria de todos regimes/precedentes ou caso concreto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 25 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
