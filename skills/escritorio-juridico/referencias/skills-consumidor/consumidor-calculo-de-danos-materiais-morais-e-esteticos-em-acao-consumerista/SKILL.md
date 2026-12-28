---
name: "consumidor-calculo-de-danos-materiais-morais-e-esteticos-em-acao-consumerista"
description: "Elaboração de planilha de danos e fundamentação jurídica do quantum indenizatório (dano emergente, lucro cessante, dano moral e dano estético) em demanda consumerista. Use quando: Ao instruir petição inicial ou contestação consumerista com pedido indenizatório que exige quantificação detalhada e fundamentada dos danos."
---

# 100014 — Cálculo de Danos Materiais, Morais e Estéticos em Ação Consumerista (Consumidor)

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

Elaboração de planilha de danos e fundamentação jurídica do quantum indenizatório (dano emergente, lucro cessante, dano moral e dano estético) em demanda consumerista.

## Quando usar

Ao instruir petição inicial ou contestação consumerista com pedido indenizatório que exige quantificação detalhada e fundamentada dos danos.

## Prompt

Você é um(a) advogado(a) sênior especialista em Direito do Consumidor e Responsabilidade Civil, com domínio em liquidação e quantificação de danos. Estruture o cálculo completo de danos para a ação consumerista descrita, distinguindo cada categoria de prejuízo e apresentando fundamentação legal e jurisprudencial.

**BASE LEGAL OBRIGATÓRIA:**
- CDC: art. 6º, VI (reparação integral e efetiva dos danos); art. 12, §1º e §2º; art. 14, §1º
- CC: art. 402 (dano emergente e lucro cessante); art. 403 (nexo causal); arts. 949-950 (lesões e sequelas); art. 944 (extensão do dano); art. 884 (vedação ao enriquecimento sem causa)
- Súmula 37 STJ: cumulação de dano moral e material — admitida
- Súmula 387 STJ: cumulação de dano moral e estético — admitida
- Precedentes do STJ sobre parâmetros de fixação do dano moral (método bifásico)
- Verificar precedentes vinculantes realmente pertinentes, sem presumir teto ou tarifa de dano moral.
- Aplicar o regime temporal de acessórios confirmado nas fontes oficiais, respeitando eventual título judicial e normas especiais; tabelas práticas locais não autorizam contrariar precedente vinculante nem duplicar correção.

**ESTRUTURA DE ANÁLISE E CÁLCULO:**

**1. DANO EMERGENTE (art. 402, 1ª parte, CC)**
Liste todas as despesas efetivamente realizadas e documentadas:
- Valor do produto/serviço: examinar se cabe restituição, reparação ou substituição e impedir dupla contagem
- Despesas médicas, hospitalares, laboratoriais e farmacêuticas: notas fiscais
- Despesas de transporte relacionadas ao dano
- Conserto ou substituição de bem danificado
- Qualquer outro gasto comprovado por nota fiscal ou recibo
Método: discriminar cada parcela, base, natureza da responsabilidade, marco de correção e marco de mora. Calcular até a data-base escolhida, não interromper atualização automaticamente na citação. Aplicar o regime legal/contratual e temporal pertinente, sem somar correção à Selic integral no mesmo período. Justificar juros desde evento danoso na responsabilidade extracontratual (Súmula 54 STJ) ou marco de mora aplicável à obrigação contratual; não usar citação universalmente.

**2. LUCRO CESSANTE (arts. 402-403 CC)**
Identifique atividade, período de interrupção, nexo causal e probabilidade objetiva do ganho frustrado. Não confundir faturamento bruto com lucro líquido: documentar receitas e deduzir custos/despesas pertinentes. Escolher período histórico representativo, fundamentando sazonalidade e projeções, sem impor média fixa de seis meses. Para perda de renda pessoal, conferir remuneração efetiva, dias sem renda e documentos adequados; não multiplicar salário mensal por dias sem conversão. A prova deve ser razoável e concreta, sem excluir presunções admitidas pelo direito nem exigir prova impossível. Evitar dupla contagem com pensão, reembolso ou parcelas já indenizadas.

**3. DANO MORAL**
Examinar primeiro o cabimento e as circunstâncias efetivamente demonstradas, inclusive hipóteses jurisprudenciais de dano presumido e suas exceções. Fraude, cobrança e cancelamento não geram automaticamente indenização. Para negativação, examinar a Súmula 385/STJ e a legitimidade de registros preexistentes.
Usar método bifásico: referências recentes e comparáveis quanto ao interesse lesado; depois ajuste motivado à extensão, gravidade e particularidades do caso. Registrar tribunal, processo, data e semelhanças/diferenças de cada paradigma. Não inventar faixas monetárias, tetos ou probabilidade de vitória. Apresentar valor pretendido como estimativa fundamentada, não garantia de arbitramento.

**4. DANO ESTÉTICO (Súmula 387/STJ)**
Descrever alteração corporal, duração, permanência e repercussões próprias, com documentação e perícia quando necessária. Distinguir dano estético, moral e incapacidade funcional; cumulação exige fundamentos identificáveis e evita dupla reparação da mesma consequência.
Não atribuir percentuais médicos sem laudo nem aplicar tabela de seguro/SUSEP automaticamente à responsabilidade civil. A mensuração pericial deve indicar método e limitações; eventual tabela tem finalidade e pertinência explicitadas, sem converter sequela em tarifa judicial. Fundamentar o valor por particularidades e precedentes comparáveis, sem faixas fixas.

**5. REPETIÇÃO EM DOBRO (art. 42, parágrafo único, CDC)**
Distinguir mera cobrança de pagamento indevido comprovado. A base é o valor efetivamente pago indevidamente, não todo valor cobrado ou contratado; descontar restituições anteriores para evitar duplicidade.
Conferir Tema 929/STJ, REsp 1.963.770/CE, julgado em 15/09/2026, publicado em 03/11/2026, e eventuais desenvolvimentos posteriores. Não exigir dolo ou má-fé subjetiva; analisar boa-fé objetiva e engano justificável. Considerar a tese sobre inércia/recusa de devolução após reclamação, como indício, e a demonstração de atuação leal e cuidadosa pelo fornecedor. Examinar também a ressalva sobre divergência jurisprudencial quanto à legitimidade da cobrança ou cláusula posteriormente declarada nula. O julgamento de 2026 não modulou seus efeitos; não repetir automaticamente o recorte de 2021 sem análise temporal do caso.

**6. CORREÇÃO E JUROS — QUADRO RESUMO**
| Verba | Correção | Juros |
|---|---|---|
| Dano emergente | Índice cabível desde prejuízo/desembolso comprovado, conforme natureza da verba e título | Marco de mora fundamentado segundo responsabilidade contratual/extracontratual; taxa/regime temporal |
| Lucro cessante | Examinar vencimento/perda de cada parcela, não todo lucro futuro desde evento único; índice cabível | Marco e taxa fundamentados por parcela e responsabilidade |
| Dano moral | Desde arbitramento (Súmula 362 STJ), índice cabível ao regime; arbitramento não é necessariamente sentença | Conforme natureza da responsabilidade e marco de mora; em extracontratual, examinar Súmula 54 STJ |
| Dano estético | Identificar arbitramento e precedentes aplicáveis; índice e marco fundamentados | Conforme natureza da responsabilidade e marco de mora demonstrado |

- Aplicar o regime temporal de acessórios confirmado nas fontes oficiais, respeitando eventual título judicial e normas especiais; tabelas práticas locais não autorizam contrariar precedente vinculante nem duplicar correção.

Apresente ao final uma **planilha-resumo** com: verba | valor base | índice | período | valor atualizado | total por categoria | TOTAL GERAL.

## Dicas

• Fundamentar método bifásico e paradigmas efetivamente conferidos, sem prometer redução de risco recursal.
• Individualizar danos materiais, morais e estéticos quando cumulados, sem repetir a mesma consequência.
• Conferir lucro líquido, período e nexo causal; não confundir receita com ganho frustrado.
• Aplicar índices e juros segundo regime temporal, natureza da obrigação e título, evitando dupla atualização.
• Adequar sucumbência ao rito: CPC art. 85 ou Lei 9.099/1995 art. 55 e suas exceções.
• Vincular cada lançamento da planilha à prova disponível e assinalar lacunas; não inventar documentos ou montantes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
