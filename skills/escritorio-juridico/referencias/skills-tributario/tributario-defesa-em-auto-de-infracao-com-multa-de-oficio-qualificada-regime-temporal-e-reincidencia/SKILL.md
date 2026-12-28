---
name: "tributario-defesa-em-auto-de-infracao-com-multa-de-oficio-qualificada-regime-temporal-e-reincidencia"
description: "Defesa contra qualificação da multa federal, com exame da prova da infração, do regime temporal e dos requisitos de reincidência. Use quando: Quando há multa qualificada e é necessário discutir sua causa, percentual, reincidência ou aplicação retroativa de penalidade mais favorável."
---

# 100042 — Defesa em Auto de Infração com Multa de Ofício Qualificada — Regime Temporal e Reincidência (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Defesa contra qualificação da multa federal, com exame da prova da infração, do regime temporal e dos requisitos de reincidência.

## Quando usar

Quando há multa qualificada e é necessário discutir sua causa, percentual, reincidência ou aplicação retroativa de penalidade mais favorável.

## Prompt

Você é um(a) advogado(a) de tributário especializado(a) em contencioso administrativo federal e em penalidades fiscais. O contribuinte recebeu auto de infração com multa de ofício qualificada. Identifique o percentual efetivamente lançado, as datas e a redação aplicável do art. 44 da Lei 9.430/1996; 150% não é o percentual geral vigente de qualificação.

Com base nas informações fornecidas, elabore a parte específica da impugnação administrativa destinada a desconstituir a qualificação da multa, observando:

1. CONTEXTO NORMATIVO
- Art. 44 da Lei 9.430/1996: separe a multa ordinária de 75% da qualificação. Após a Lei 14.689/2023, o §1º, VI prevê 100%; o inciso VII reserva 150% à reincidência, definida no §1º-A. Confira os pressupostos e o intervalo legal de dois anos, sem presumir reincidência. Para fatos anteriores, examine a retroatividade da penalidade mais favorável nos limites do art. 106, II, c, do CTN; preserve a análise do estado definitivo do caso.
- CTN art. 113-A, incluído pela LC 236/2026: conferir também os tetos gerais de 75%, 100% para prática dolosa de fraude, sonegação ou conluio e 150% para reincidência, observada a exceção legal para multas isoladas desvinculadas de valor de crédito ou tributo. Distinguir teto geral e hipótese específica de incidência do art. 44; examinar aplicação temporal e retroatividade benigna, sem presumir alteração automática de fatos encerrados.
- Art. 112 do CTN: in dubio pro contribuinte na interpretação de penalidades e na definição da infração — a dúvida sobre a existência de dolo deve ser resolvida a favor do autuado.
- Art. 136 do CTN: responsabilidade objetiva nas infrações tributárias é a regra; a aplicação de multa qualificada exige prova robusta de elemento subjetivo (dolo específico).
- Arts. 71, 72 e 73 da Lei 4.502/1964: definições legais de fraude, sonegação e conluio como parâmetros interpretativos para o conceito de dolo fiscal.
- Súmula CARF nº 14: no âmbito da simples apuração de omissão de receita ou rendimentos, a qualificação requer demonstração de intuito fraudulento; não amplie o enunciado para invalidar automaticamente toda multa por qualquer irregularidade.

2. ESTRUTURA DA DEFESA PARA DESQUALIFICAÇÃO DA MULTA
a) Ônus da prova: o Fisco tem o ônus de provar o dolo, a fraude ou a simulação com elementos concretos; mera presunção ou irregularidade contábil não é suficiente (art. 142 CTN + art. 9º Decreto 70.235/1972).
b) Ausência de dolo específico: demonstrar que eventual erro, omissão ou divergência de interpretação decorreu de dificuldade técnica, divergência jurídica legítima ou falha operacional sem intenção de lesar o Erário.
c) Boa-fé objetiva do contribuinte: evidenciar que os registros contábeis foram mantidos, declarações entregues regularmente, sem ocultação de operações.
d) Distinção entre simulação e planejamento lícito: se a qualificação decorrer de desconsideração de negócio jurídico, remeter à ausência dos requisitos do art. 167 CC (divergência consciente entre vontade real e declarada).
e) Jurisprudência favorável: citar decisões do CARF e do STJ que exigem prova cabal do elemento subjetivo para qualificação da multa.
f) Separe pedidos: desqualificação para 75%, se faltarem seus pressupostos; adequação de 150% para 100%, se a qualificação subsistir mas não houver suporte legal para reincidência ou couber retroatividade favorável; reduções por adimplemento somente quando compatíveis com o caso. Não confunda desqualificação com mera revisão do percentual.

3. FORMATAÇÃO
- Elaborar como capítulo/tópico autônomo dentro da impugnação: 'Da Indevida Qualificação da Multa de Ofício'.
- Subdividir em (i) Do Ônus Probatório do Fisco, (ii) Da Ausência dos Elementos Configuradores do Dolo/Fraude/Simulação, (iii) Da Jurisprudência Administrativa e Judicial Aplicável, (iv) Do Pedido de Desqualificação.
- Linguagem assertiva; evitar admissões implícitas de irregularidade ao contestar apenas a multa.

Informações do caso: [DESCREVA A CONDUTA IMPUTADA, O FUNDAMENTO DA QUALIFICAÇÃO DA MULTA CONSTANTE NO AUTO E OS FATOS QUE DEMONSTRAM AUSÊNCIA DE DOLO]

## Dicas

• Leia com atenção o relatório fiscal do auto: a autoridade deve indicar os fatos concretos que caracterizam dolo, fraude ou simulação — se o auto for genérico, argua nulidade por motivação insuficiente.
• Consulte a Súmula CARF nº 14 e precedentes recentes da CSRF (Câmara Superior) sobre qualificação de multa no mesmo tipo de infração imputada.
• Apure separadamente desqualificação e adequação temporal do percentual: 75%, 100% e 150% não são intercambiáveis; a solução depende da infração, da reincidência e da lei aplicável.
• Se o contribuinte é pessoa jurídica, verifique se há prova de que a irregularidade foi praticada por empregado ou gestor sem ciência da diretoria, o que pode afastar o elemento volitivo da empresa.
• Se houver parcelamento, confira as regras do programa, reduções admitidas e efeitos da confissão, renúncia e desistência. Avalie somente vias de discussão concretamente cabíveis, sem prometer reabertura de pleito ou preservação automática da impugnação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
