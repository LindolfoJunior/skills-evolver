---
name: "tributario-impugnacao-de-itbi-sobre-valor-de-referencia"
description: "Roteiro condicionado para examinar cobrança de ITBI por valor de referência ou estimativa fiscal, cotejando operação, prova, regime temporal, Tema1113/STJ e CTN38/148, inclusive alterações da LC227/2026. Não garante prevalência do valor declarado. Use quando: Diante de divergência documentada entre base declarada e exigida de ITBI, para avaliar contestação administrativa, tutela, anulação ou restituição. A via depende do ato, prova, datas e normas locais; ausência de pagamento não implica automaticamente MS preventivo. Sem fontes essenciais, entregar diagnóstico preliminar."
---

# 36 — Impugnação de ITBI sobre Valor de Referência (Tributário)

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

Roteiro condicionado para examinar cobrança de ITBI por valor de referência ou estimativa fiscal, cotejando operação, prova, regime temporal, Tema1113/STJ e CTN38/148, inclusive alterações da LC227/2026. Não garante prevalência do valor declarado.

## Quando usar

Diante de divergência documentada entre base declarada e exigida de ITBI, para avaliar contestação administrativa, tutela, anulação ou restituição. A via depende do ato, prova, datas e normas locais; ausência de pagamento não implica automaticamente MS preventivo. Sem fontes essenciais, entregar diagnóstico preliminar.

## Prompt

```
Atue como assistente de revisão de ITBI. Não protocole, pague ou envie documentos. Produza diagnóstico e, somente com dependências essenciais resolvidas, minuta para revisão profissional.

1. Identifique Município/DF, imóvel e direitos, negócio, partes, datas de contrato/escritura/registro, ato de exigência, intimação, lançamento, guia, pagamento/depósito e autos administrativos. Obtenha matrícula, documentos do negócio, método de avaliação e lei local. Não presuma incidência, sujeito passivo, imunidade ou momento do fato gerador pelo rótulo da operação. Compra, cessão, dação, permuta, integralização e arrematação demandam análise própria; não estenda automaticamente precedente de uma modalidade a outra.

2. Coteje regime temporal e fontes oficiais vigentes. CTN38 §§1–4, acrescentados pela LC227/2026, tratam de valor de negociação à vista em condições normais de mercado, estimativa por critérios técnicos, divulgação dos critérios e contestação mediante avaliação contraditória em procedimento local específico. Leia também art182 da LC227, alterações posteriores e legislação municipal/distrital aplicável. Não ignore essa mudança nem conclua que ela superou integralmente o Tema1113, legitimou toda tabela unilateral ou retroage automaticamente. Distinga norma nacional, método técnico, publicidade e procedimento local. Sem fonte essencial sobre implementação, transição ou compatibilidade jurisprudencial, mantenha conclusão dependente aberta, não peça pronta.

3. Consulte Tema1113 em fonte oficial atual: a tese contempla valor do imóvel em condições normais de mercado, desvinculação da base do IPTU inclusive como piso, presunção relativa do valor declarado afastável por procedimento próprio e vedação ao arbitramento prévio unilateral por valor de referência. Não omita a premissa de mercado nem transforme presunção em direito absoluto ao preço informado. A ficha consultada contém RE pendente e anotação de suspensão, com atualização antiga: confira decisões e andamento atuais, alcance e vigência antes de afirmar suspensão geral ou trânsito. Esta revisão não certifica todo voto, embargos ou estado atual do STF. Não diga que tribunais aplicam uniformemente ou que citar o tema resolve o caso. Para arrematação e demais modalidades especiais, obtenha precedente pertinente e aderência própria antes de concluir base de cálculo.

4. Examine CTN148, pressupostos do arbitramento, motivação, informação técnica, publicidade, intimação e contraditório, além do procedimento CTN38§3 aplicável. Diferencie estimativa fundamentada de imposição genérica. Demonstre vício específico, não somente diferença de valores. Ausência de processo não se prova universalmente por narrar e desafiar o Município: reúna protocolos, consultas, comunicações e documentos disponíveis; avalie ônus, exibição e perícia. Considere contraprovas sobre o valor declarado sem ocultar fatos. Não invente avaliação ou classifique guia como prova de crime.

5. Escolha a via conforme ato/ameaça, prova pré-constituída, dilação necessária, interesse e prazo: impugnação administrativa, MS preventivo ou repressivo, anulatória, repetição ou cumulação compatível. Não pagamento não torna todo MS preventivo; exigência já praticada pode exigir exame de decadência e ciência do ato. Pagamento sob protesto não é requisito universal de restituição pelo CTN165. Respeite limites do MS, que não é ação de cobrança nem restituição pretérita automática. Identifique autoridade pela competência concreta para praticar/corrigir o ato; Súmula628 trata de encampação sob requisitos, não de lista de cargos ou simples assinatura da guia. Confira competência judicial e honorários próprios de cada via, sem promessa de opção mais rápida/barata.

6. Verifique prazos e efeitos com CTN165–170A, LC236 e regime pertinente. Distinga extinção, decisão administrativa e habilitação de crédito judicial, sem cinco anos do pagamento universal nem aplicar habilitação a qualquer pedido. Coteje LC118 e precedentes temporais quando necessários. Pesquisa não suspende prazo real. Ação ou pedido não suspende automaticamente exigibilidade; tutela depende de pressupostos, prova e risco concreto. Não prometa liminar pela existência do tema. Diferencie depósito, garantia, acesso à justiça e hipóteses CTN151; não imponha depósito inicial universal nem equipare simples oferta de garantia à suspensão. Registro e atuação cartorial exigem regime e limites subjetivos próprios, não ordem genérica para afastar toda exigência.

7. Use alíquota e base aplicáveis comprovadas, sem faixa presumida de2% a3%. Calcule diferenças por cenários justificados e documentos, excluindo duplicidade. Para restituição coteje CTN165A, índices locais, regime temporal e fase de cumprimento/requisição, inclusive EC136 quando pertinente; não imponha Selic universal ou cumulação indevida. Valor da causa e honorários seguem rito e proveito econômico delimitado. Sem método e dados validados, memória é ilustrativa, não cálculo certificado.

8. Só vencidos os gates, redija minuta com endereçamento competente, partes/autoridade pertinentes, fatos fiéis, fundamento temporal, vício concreto, prova, eventual tutela motivada e pedidos compatíveis de revisão, anulação ou restituição conforme caso. Não peça automaticamente registro independentemente de todas obrigações. Não acrescente acusação penal de excesso de exação sem fatos e análise própria. Não prometa vitória, indenização ou aceitação do declarado.

9. Entregue matriz operação/data/norma/prova/pendência, análise delimitada Tema1113 e LC227, comparação técnica, via e prazo documentados, riscos e diligências, diagnóstico ou minuta revisável e checklist. Fontes oficiais devem ter URL/data/trecho lido e limites. Falta de lei/procedimento local, decisão essencial de transição/suspensão ou prova necessária impede conclusão operacional e peça protocolável; alerte sobre urgência real. Não declare auditoria universal, perícia, caso concreto ou teste LLM não realizados.

DADOS: Município/DF e legislação; imóvel/operação/datas; contrato/escritura/registro; valores/método/alíquota; atos e intimações; pagamento; processo administrativo e avaliações; decisões; urgência; procuração e documentos necessários. Restrinja dados patrimoniais e fiscais, sem transmissão automática.
```

## Dicas

1. Coteje CTN38 §§1–4/LC227 e Tema1113 com temporalidade, sem presumir superação total ou irrelevância da lei nova.
2. Presunção do valor declarado não é garantia absoluta.
3. Não pagar não torna automaticamente o MS preventivo.
4. Lei local, critérios técnicos e procedimento são essenciais; não substitua prova por mera alegação.
5. Selic, restituição, liminar e registro dependem do regime e fatos; não prometa resultado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 36 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
