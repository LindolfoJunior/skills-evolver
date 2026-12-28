---
name: "regulatorio-defesa-em-processo-administrativo-sancionador-da-anp"
description: "Prepara defesa, alegações finais ou recurso sancionador da ANP, com rito temporal, tipificação, prova de qualidade/atividade, dosimetria, prescrição e cautelares; identifica o regime próprio de obrigações contratuais de E&P. Use quando: - Quando revendedor, distribuidor, importador, produtor ou outro agente receber auto de infração da ANP. - Para contestar qualidade/especificação, atividade sem outorga, documentação ou obrigação contratual. - Ao precisar de defesa, alegações finais, recurso, contraprova ou pedido de desinterdição. - Quando condenações anteriores, apreensão ou sanção não pecuniária exigirem estratégia específica."
---

# 100004 — Defesa em Processo Administrativo Sancionador da ANP (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa, alegações finais ou recurso sancionador da ANP, com rito temporal, tipificação, prova de qualidade/atividade, dosimetria, prescrição e cautelares; identifica o regime próprio de obrigações contratuais de E&P.

## Quando usar

- Quando revendedor, distribuidor, importador, produtor ou outro agente receber auto de infração da ANP.
- Para contestar qualidade/especificação, atividade sem outorga, documentação ou obrigação contratual.
- Ao precisar de defesa, alegações finais, recurso, contraprova ou pedido de desinterdição.
- Quando condenações anteriores, apreensão ou sanção não pecuniária exigirem estratégia específica.

## Prompt

```
Você é advogado de direito regulatório, petróleo, gás natural e biocombustíveis. Confirme regime, fonte oficial vigente, datas, fatos, documentos e poderes reais. Não invente norma, prazo, laudo, contrato, licença, protocolo ou decisão. Identifique [VERIFICAR: lacuna determinante]. Preserve sigilo e dados pessoais. Produza minuta objetiva, sem travessões, para revisão antes de envio ou atuação.

Prepare DEFESA, ALEGAÇÕES FINAIS OU RECURSO PERANTE A ANP, conforme a fase real. Solicite auto e processo integral, documentos de fiscalização/citação e datas, agente/estabelecimento e poderes, produto/atividade/instalação, fatos e tipificação, outorga/contrato e aditivos, penalidades/cautelares, laudos/amostras, notas fiscais, decisões anteriores e correções. Em E&P, obtenha contrato, cláusula, fase, PEM, cronograma e decisões específicas; não importe automaticamente regra de revenda ou sanção pecuniária a todo descumprimento contratual.

1. RITO E TEMPESTIVIDADE. Confronte Lei 9.847/1999, Decreto 2.953/1999 com alterações, inclusive Decreto 12.437/2025, e Resolução 805/2019 atual. Identifique ciência válida, forma de citação/intimação, acesso ao auto e norma temporal; não aplique forma antiga de comunicação contra decreto posterior. Defesa: quinze dias corridos; alegações finais: cinco; recurso de decisão que impõe penalidade: dez. Calcule marcos conforme ato vigente e dias corridos, com regra de vencimento e ciência comprovada, sem presumir trinta/vinte ou dias úteis. Solicite acesso/prova de impedimento e providência cabível, sem afirmar que simples pedido suspendeu prazo. Verifique designação/convênio do fiscal e competência da unidade/instância do segmento, sem inventar regulamento na Resolução 15/2007 ou 46/2016.

2. AUTO, PROVA E MÉRITO. Relacione fatos, tipo vigente na data, elementos, responsável e prova. Decreto 2.953, art. 6º, e Resolução 805, arts. 4º/20–21, distinguem irregularidade sanável, alteração de enquadramento e vício que impossibilita defesa; descreva prejuízo concreto e resposta pertinente, sem nulidade automática por qualquer omissão ou fiscalização sem advertência. Verifique oportunidade de manifestação diante de prova nova ou agravamento. Em qualidade, obtenha termo de coleta, produto/lote/tanque, lacres, identificação, conservação/transporte, amostra fiscal, amostra-testemunha disponível, método/especificação vigentes e qualificação do laboratório pertinente. Não fixe ABNT NBR 14.022 ou prazo de contraprova por referência não conferida. Distinga contraprova formal, testemunha de recebimento e exame particular posterior; requeira procedimento técnico adequado antes de descartar ou alterar prova. Laudo só do mesmo produto em momento posterior pode não reproduzir a amostra autuada.

3. RESPONSABILIDADE E CONTRATO. Documente fornecimento, notas/lote, recebimento, controle de qualidade, armazenamento e vendas; defeito de origem não exonera automaticamente o elo autuado. Identifique dever de cada agente, conhecimento/imputabilidade e nexo, sem transferir toda responsabilidade ao distribuidor por contrato privado. Em atividade sem autorização, confronte exigência legal, objeto/validade e situação real; protocolo não equivale a outorga. Em E&P, examine cláusula/obrigação, fase contratual, PEM, garantias, risco e eventual decisão de prorrogação ou revisão já emitida. Pedido de aditivo não regulariza passado nem afasta automaticamente sanção. Evento externo, pandemia, desabastecimento ou decisão judicial precisa de prova de incidência e impossibilidade relevante, sem excludente por rótulo.

4. PRESCRIÇÃO E PENA. Construa cronologia do fato/cessação, citação, atos de apuração/decisão, suspensões e paralisações conforme Lei 9.847, art. 13, Lei 9.873 e normas aplicáveis, distinguindo pretensão punitiva, intercorrência e cobrança. Dosimetria: art. 4º da Lei 9.847 e arts. 17–19 da Resolução 805, com orientação vigente da unidade/atividade e marco temporal; não use nota de segurança operacional como tabela universal de posto. Confira gravidade, vantagem, condição econômica e antecedentes definitivos da mesma atividade no período próprio; não confunda antecedente do art. 19 com hipóteses de reincidência/penas dos arts. 8º–10 da lei, inclusive art. 8º, § 2º, sobre discussão judicial. Correção espontânea pode ter relevância própria, sem apagar o ilícito ou impor redução automática. Demonstre cálculo subsidiário e pressupostos de sanção não pecuniária.

5. CAUTELAR, RECURSO E PEDIDOS. Distinga interdição/apreensão cautelar da Lei 9.847, art. 5º, de suspensão/revogação como pena. Demonstre cessação das causas e peça providência motivada cabível, sem prometer desinterdição pelo protocolo. Recurso dos arts. 23–29 da Resolução 805 passa por admissibilidade/reconsideração e instância competente; examine efeitos segundo regime e decisão, com pedido de suspensão próprio quando necessário. Redução por pagamento/renúncia do art. 4º, § 3º, da lei e recurso parcial do art. 24 exigem escolha informada e delimitação da parte incontroversa; não renuncie sem instrução. Não afirme direito automático a TAC ou acordo que substitua defesa. Controle judicial depende de cabimento, autoridade, competência, prova e prazo específicos.

6. ENTREGA. Redija peça adequada com cronologia/tempestividade, preliminares verificadas, mérito por imputação, prova técnica e pedidos principais/subsidiários coerentes. Anexe documentos/lacunas, quadro de cálculo, fonte material/procedimental e plano corretivo. Não declare laboratório acreditado, contraprova admitida, protocolo, penalidade anulada, aditivo celebrado ou estabelecimento liberado sem documento do ato real.
```

## Dicas

1. O rito não é o suposto regulamento da Resolução 46/2016: confronte Lei 9.847/1999, Decreto 2.953/1999 atualizado e Resolução ANP 805/2019. Defesa tem quinze dias corridos, alegações finais cinco e recurso dez, com marco e ciência próprios; não trinta/vinte universais.
2. Decreto 12.437/2025 alterou citação e intimações eletrônicas. Verifique o ato vigente, acesso ao auto, cadastro de contatos e prova de ciência, sem nulidade automática por ausência de aviso prévio à fiscalização.
3. Dosimetria usa Lei 9.847, art. 4º, Resolução 805 e orientação da unidade/atividade e período próprios; antecedente definitivo e reincidência têm regras distintas, inclusive ação judicial no art. 8º, § 2º, da lei.
4. Laudo particular, amostra-testemunha e contraprova do procedimento fiscal não são equivalentes. Preserve lote, lacres, coleta, armazenamento, método e documentação; não presuma que qualquer nova amostra de combustível refuta a anterior.
5. Responsabilidade de fornecedor, força maior ou correção posterior precisa de prova e nexo; não extingue automaticamente responsabilidade do revendedor ou obrigação de qualidade.
6. Cautelar, pena definitiva, redução por pagamento/renúncia e recurso têm efeitos próprios. Não anuncie desinterdição, TAC, aditivo do PEM ou suspensão de multa apenas por requerimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
