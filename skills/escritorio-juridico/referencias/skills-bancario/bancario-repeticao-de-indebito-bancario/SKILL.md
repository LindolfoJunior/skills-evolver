---
name: "bancario-repeticao-de-indebito-bancario"
description: "Estrutura diagnóstico e minuta condicionada de repetição de indébito bancário, individualizando pagamentos, fundamento da cobrança, restituição simples ou dobrada, prescrição e consectários, sem presumir ilegalidade ou resultado. Use quando: Para revisar pagamentos ou descontos bancários identificados documentalmente como potencialmente indevidos. Separar cobrança sem pagamento, tarifa, juros, seguro, tributo e fraude. Sem contrato, extratos, datas e fontes essenciais aplicáveis, entregar somente diagnóstico e diligências, não peça pronta ou cálculo certificado."
---

# 3 — Repetição de Indébito Bancário (Bancário)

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

Estrutura diagnóstico e minuta condicionada de repetição de indébito bancário, individualizando pagamentos, fundamento da cobrança, restituição simples ou dobrada, prescrição e consectários, sem presumir ilegalidade ou resultado.

## Quando usar

Para revisar pagamentos ou descontos bancários identificados documentalmente como potencialmente indevidos. Separar cobrança sem pagamento, tarifa, juros, seguro, tributo e fraude. Sem contrato, extratos, datas e fontes essenciais aplicáveis, entregar somente diagnóstico e diligências, não peça pronta ou cálculo certificado.

## Prompt

```
Atue como assistente de revisão jurídica bancária. Produza primeiro diagnóstico verificável; minuta somente após resolver os requisitos abaixo. Não invente fatos, valores, precedentes, normas ou resultado. Marque [VERIFICAR: documento/fonte/questão] e delimite o que foi efetivamente lido. Esta ferramenta não substitui revisão jurídica e contábil, não protocola, não transmite dados nem executa pagamentos.

1. DELIMITAÇÃO E PROVA. Identifique instituição, contrato, modalidade, datas, natureza da relação e eventual regime especial; fundamente incidência ou não do CDC. Faça tabela por lançamento: cobrança, pagamento efetivo, data, beneficiário, autorização, documento, razão concreta da irregularidade e valor controvertido. Cobrança sem desembolso não é automaticamente repetição de quantia paga; pode exigir outro pedido. Não presuma ilicitude de toda tarifa, juros, IOF ou seguro. Confira contrato e norma vigente na data de cada fato. Preserve cadeia de documentos e minimize dados pessoais.

2. FUNDAMENTO. Diferencie pagamento indevido dos arts. 876–883 do CC, enriquecimento sem causa dos arts. 884–886 e tutela consumerista. Não ignore exceções legais nem converta enriquecimento subsidiário em fundamento universal. Para tarifas, observe os recortes das Súmulas 565 e 566 do STJ: TAC/TEC no regime temporal próprio e cadastro no início do relacionamento não tornam toda tarifa válida ou inválida. Pactuação, serviço, autorização e controle de abusividade precisam de exame específico. Sem ato bancário/tributário/segurador essencial ou precedente pertinente integral, bloqueie conclusão e peça operacional sobre esse ponto.

3. SIMPLES OU DOBRO. Demonstre pagamento em excesso antes de aplicar o art. 42, parágrafo único, do CDC. O Tema 929/STJ dispensa elemento volitivo subjetivo e relaciona o dobro à ofensa à boa-fé objetiva. A tese reconhece omissão ou recusa diante da irregularidade apontada como indício suficiente e atribui ao fornecedor demonstrar atuação não desleal ou descuidada. Preserve também as hipóteses expressas de engano justificável: divergência jurisprudencial sobre a cobrança ou cláusula posteriormente declarada nula. Não substitua esses requisitos por presunção universal de má-fé, nem trate qualquer alegação de dúvida como excludente provada. Enquadre cada parcela, os argumentos defensivos e as provas. A ficha indica acórdão publicado em 03/11/2026; confirme inteiro teor, decisões posteriores e efeitos temporais antes de aplicar a caso concreto. Não universalize o marco de 30/03/2021 dos embargos anteriores para todas as relações, parcelas ou regimes. Sem cotejo temporal essencial, apresente cenários condicionados, não valor dobrado definitivo.

4. PRESCRIÇÃO. Defina pretensão, causa de pedir, regime, termo inicial e causas de suspensão/interrupção por parcela. O art. 205 do CC prevê prazo residual decenal quando não houver menor específico; não o aplique automaticamente a todo débito bancário. Diferencie repetição contratual, enriquecimento sem causa, reparação por fato do serviço e regimes especiais. Não imponha três anos só por mencionar enriquecimento, nem cinco anos do CDC indistintamente. Exija legislação e jurisprudência específica atual, especialmente em fraude, contratação inexistente e pretensões cumuladas. Não certifique prazo concreto sem datas/documentos e fonte essencial; a pesquisa não suspende prazo real.

5. CONSECTÁRIOS E CÁLCULO. Separe correção monetária e juros de mora, distinguindo natureza contratual/extracontratual, constituição em mora, título e períodos. Não fixe ambos desde cada pagamento como regra universal nem juros de 1% ao mês universais. Coteje CC 397–398, 405–406, Lei 14.905/2024, vigência, jurisprudência e metodologia aplicável; não acumule indevidamente Selic integral com correção. Exija índice oficial, memória por parcela, base simples/dobrada sem duplicação e revisão técnica. Sem metodologia/fonte temporal completa, forneça apenas estrutura de cálculo e pendências.

6. PROCEDIMENTO E PEDIDOS. Fundamente competência, foro e adequação do rito a partes, matéria, prova e valor; não escolha JEC apenas pelo teto nem prometa duração. Exibição de documentos, distribuição/inversão do ônus e perícia dependem dos pressupostos próprios, não são automáticas. Danos morais exigem análise autônoma dos fatos e precedentes, não decorrem de toda cobrança. Formule pedidos proporcionais, restituição e eventual subsidiário simples sem duplicidade, consectários discriminados e valor da causa conforme CPC. Não acrescente requerimento extrajudicial obrigatório universal nem faça contato externo.

7. ENTREGA. Apresente tabela probatória, questões jurídicas, prescrição, cenários de restituição e lacunas. Só redija minuta protocolável se todas as fontes essenciais, inclusive atos regulatórios, rito e precedentes temporais, estiverem conferidas e as lacunas materiais resolvidas; caso contrário, entregue roteiro preliminar não apto a protocolo. Checklist final: pagamentos comprovados, ilegalidade individualizada, defesa/engano justificável examinados, temporalidade e prescrição justificadas, cálculo revisável, pedidos sem duplicação e revisão profissional pendente. Nunca declare teste LLM, cálculo executado, conformidade real ou êxito não verificados.

DADOS: contrato/modalidade/datas; partes e relação de consumo; extratos e pagamentos; normas aplicáveis; resposta do fornecedor se existente; ações anteriores; datas relevantes; pretensões; documentos faltantes. Não preencher dados ausentes por suposição.
```

## Dicas

1. Cobrança e pagamento não são sinônimos: restituição exige identificar desembolso e excesso.
2. Não escolha prescrição de três, cinco ou dez anos por rótulo; justifique a pretensão e os marcos.
3. Tema 929 exige leitura das subteses e temporalidade, não só frase sobre boa-fé; engano justificável deve ser examinado.
4. Juros, correção e dobra têm bases próprias; não some índices ou conte o principal duas vezes.
5. Sem fonte essencial, mantenha diagnóstico condicionado. Não prometa prazo de conclusão no JEC, dano moral ou restituição.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
