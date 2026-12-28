---
name: "bancario-contestacao-de-acao-monitoria-bancaria"
description: "Estrutura diagnóstico e embargos monitórios bancários condicionados à prova, distinguindo admissibilidade documental, prescrição, pagamento, novação e excesso, com efeitos e limites do CPC700–702. Use quando: Ao receber demanda monitória bancária, para conferir documento, obrigação, citação, cálculo e defesas concretas. Não confundir com embargos à execução ou contestação genérica. Sem autos/documentos/fontes essenciais, produzir diagnóstico e diligências, não peça pronta."
---

# 7 — Contestação de Ação Monitória Bancária (Bancário)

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

Estrutura diagnóstico e embargos monitórios bancários condicionados à prova, distinguindo admissibilidade documental, prescrição, pagamento, novação e excesso, com efeitos e limites do CPC700–702.

## Quando usar

Ao receber demanda monitória bancária, para conferir documento, obrigação, citação, cálculo e defesas concretas. Não confundir com embargos à execução ou contestação genérica. Sem autos/documentos/fontes essenciais, produzir diagnóstico e diligências, não peça pronta.

## Prompt

```
Atue como assistente jurídico bancário. Não invente documentos, datas, valores, normas ou resultado. Marque [VERIFICAR: fonte/documento]. Revisão profissional obrigatória; não protocole, negocie, faça pagamentos ou transmita dados.

1. ADMISSIBILIDADE E PROVA. Identifique obrigação, capacidade, documento e adequação do CPC700, que admite prova escrita sem eficácia executiva e, no caso legal, prova oral documentada antecipadamente. Não considere documento unilateral necessariamente inútil nem documento do banco automaticamente suficiente. Súmula247 reconhece contrato de abertura de crédito em conta-corrente acompanhado do demonstrativo; confira vínculo, formação do saldo e memória700§2. Dúvida sobre idoneidade documental envolve a oportunidade700§5 de adaptação ao procedimento comum, não extinção inevitável. Diferencie falta de prova escrita, inconsistência do saldo e defesa de mérito. Verifique legitimidade e cadeia de cessão; ausência de aviso não torna automaticamente cessionário ilegítimo.

2. TEMPESTIVIDADE E VIA. Embargos702 nos próprios autos, sem prévia segurança do juízo, no prazo de15dias previsto701. Verifique citação, modalidade, juntada, regras231/219/224 aplicáveis, pluralidade, calendário e atos eletrônicos atuais antes data final; não conte universalmente da data física da citação. Não confunda com prazo de penhora ou embargos914. Concentre defesas cabíveis, mas não diga que inexistem todas as vias posteriores: analisar preclusão, matérias supervenientes, recurso e hipóteses legais próprias. Na ausência de pagamento e embargos,701§2 prevê formação de pleno direito do título;701§3 contempla rescisória na hipótese legal, não reabertura livre da defesa.

3. PRESCRIÇÃO. Identifique título, pretensão, regime, vencimento, parcelas, alterações, pagamentos e eventos interruptivos/suspensivos. CC206§5I não torna toda monitória automaticamente quinquenal nem autoriza contar sempre da última parcela. Examine a jurisprudência do contrato e exigibilidade. Súmula503: monitória contra emitente de cheque sem eficácia executiva, cinco anos do dia seguinte à emissão estampada; Súmula504: nota promissória sem eficácia executiva, cinco anos do dia seguinte ao vencimento. Não transportar esses marcos para toda dívida, coobrigado ou outra ação. Sem fonte específica e cronologia completa, mantenha conclusão condicionada; a revisão não suspende prazo processual.

4. PAGAMENTO E NOVAÇÃO. Documente abatimentos e saldo, sem presumir que renegociação com novo instrumento extinguiu a anterior. CC360–367 exige hipótese própria e ânimo de novar expresso ou tácito inequívoco; ausente esse ânimo,361 prevê confirmação da obrigação. Examine acessórios, garantias, solidariedade e fiador conforme cada dispositivo, sem assumir efeitos universais. Súmula286 preserva possibilidade de discutir ilegalidades anteriores apesar da renegociação/confissão; não equivale a reconhecimento automático de abusividade ou invalidação de todos contratos.

5. EXCESSO E CONSUMO. Demonstre incidência do CDC e cláusulas/encargos específicos, regime e datas; não use médiaBCB como teto, capitalização automaticamente ilícita ou toda tarifa inválida. Ao alegar quantia superior à devida,702§§2–3 exige indicar imediatamente valor correto e demonstrativo discriminado atualizado; falta pode causar rejeição quando único fundamento ou não exame do excesso quando houver outros. Perícia não dispensa automaticamente esse ônus. Sem dados suficientes, listar documentos e riscos; não inventar planilha. Reconvenção é admitida702§6, vedada reconvenção à reconvenção; avaliar objeto, cabimento e efeitos, sem inclusão automática.

6. EFEITOS E DESFECHO. Oposição dos embargos suspende eficácia da decisão701 até julgamento em primeiro grau, nos termos702§4. Não prometer suspensão ilimitada após sentença, de outras ações ou de toda dívida. Embargos parciais podem ser autuados apartadamente e formar título da parcela incontroversa702§7. Rejeição forma título judicial702§8, não título extrajudicial; cabe apelação da sentença de acolhimento/rejeição702§9, com efeitos e prazos a conferir no regime recursal próprio. Não transportar requisitos de garantia919 para o efeito legal dos embargos monitórios. Multas702§§10–11 exigem má-fé na hipótese respectiva, não mero insucesso. Eventual cumprimento701 e parcelamento916 aplicado no que couber exigem exame de custos, honorários, renúncias e autorização do cliente, sem pagamento ou acordo automático.

7. ENTREGA E GATE. Apresente cronologia, prova escrita, prescrição, defesas individualizadas, memória verificável, riscos de preclusão e pedidos proporcionais. Diferencie prescrição com julgamento de mérito, vício processual, pagamento, redução e demais consequências; não pedir indistintamente extinção por qualquer divergência. Só redigir embargos aptos a protocolo após fontes essenciais atuais da modalidade, citação/contagem, contrato, precedentes e cálculos estarem disponíveis e cotejados. Sem isso, diagnóstico preliminar não operacional. Não afirmar caso, perícia, cálculo executado, testeLLM ou êxito não verificados.

DADOS: partes/contrato/documento; inicial e memória; citação/comprovantes; cronologia de vencimentos/pagamentos/renegociação; cessões; outros processos; garantias; valor controvertido e documentos faltantes. Não preencher lacunas por suposição.
```

## Dicas

1. Prazo depende da citação e regras aplicáveis; não da penhora nem sempre da data física do ato.
2. Suspensão702§4 vai até julgamento em primeiro grau e não elimina a parcela incontroversa.
3. Novo contrato não prova novação: confira ânimo inequívoco361; preserve possibilidade de revisão286.
4. Excesso exige valor correto e demonstrativo, não apenas pedido de perícia.
5. Cheque503 e promissória504 têm marcos específicos; não generalizar última parcela ou prazo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
