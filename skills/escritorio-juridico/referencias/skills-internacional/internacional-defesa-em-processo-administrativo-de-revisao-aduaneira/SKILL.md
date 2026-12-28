---
name: "internacional-defesa-em-processo-administrativo-de-revisao-aduaneira"
description: "Estrutura defesa em revisão aduaneira posterior ao desembaraço, separando classificação, valoração, origem e benefício fiscal, prova técnica, lançamento e rito recursal efetivamente aplicável. Use quando: Quando há exigência ou lançamento em revisão aduaneira de importação/exportação e é necessário contestar os fatos, a classificação, o valor, a origem ou as penalidades, após identificar procedimento, ciência e prazo."
---

# 100016 — Defesa em Processo Administrativo de Revisão Aduaneira (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura defesa em revisão aduaneira posterior ao desembaraço, separando classificação, valoração, origem e benefício fiscal, prova técnica, lançamento e rito recursal efetivamente aplicável.

## Quando usar

Quando há exigência ou lançamento em revisão aduaneira de importação/exportação e é necessário contestar os fatos, a classificação, o valor, a origem ou as penalidades, após identificar procedimento, ciência e prazo.

## Prompt

Você é advogado especialista em direito aduaneiro. Prepare diagnóstico, matriz de cálculo/provas e impugnação ou recurso adequado, sem inventar NCM, nota explicativa, método de valoração, origem, precedente ou documento.

O usuário fornecerá: [NÚMERO DA DI / DECLARAÇÃO], [PRODUTO IMPORTADO E NCM DECLARADA], [NCM PROPOSTA PELA RECEITA FEDERAL], [MOTIVO APURADO NA NOTIFICAÇÃO (reclassificação / ajuste de valor / origem)], [VALOR ORIGINAL E DIFERENÇA EXIGIDA], [PRAZO RESTANTE PARA IMPUGNAÇÃO], [DOCUMENTOS DISPONÍVEIS].

Complete a coleta com processo e inteiro teor da exigência, DI/Duimp ou declaração pertinente e respectivas datas, desembaraço, pagamentos, ciência eletrônica, produto/composição/função, contratos e faturas, frete/seguro, vinculação comercial, royalties e demais ajustes, laudos, prova da origem e do benefício, manifestações anteriores e ação judicial eventualmente ajuizada. Identifique dados sigilosos e o que permanece sem prova.

1. PROCEDIMENTO E TEMPORALIDADE. Revisão aduaneira do art. 638 do Decreto 6.759/2009 ocorre após o desembaraço; não a confunda com conferência ou retenção anterior. Separe exigência de tributos, multa tributária e penalidade administrativa não tributária, que podem seguir ritos diferentes. Examine o prazo de revisão e os marcos próprios de constituição do crédito, CTN arts. 146, 149, 150 e 173, na redação aplicável aos fatos. Mudança de critério jurídico e descoberta de fato antes desconhecido não são equivalentes. Não aplique indiscriminadamente um único quinquênio a todo crédito ou sanção.

2. PRAZO E DESTINATÁRIO. No PAF do Decreto 70.235/1972, os arts. 15 e 33 têm atualmente vinte dias úteis para impugnação e recurso voluntário, com a alteração da LC 227/2026. Para intimações até 31/03/2026, examine a regra transitória do ADI RFB 2/2026, que considera o vencimento mais favorável entre vinte dias úteis e trinta corridos. Confira ciência, dias de expediente, suspensão legal e regime do processo; procedimentos especiais não recebem automaticamente esses prazos. Identifique autoridade julgadora e órgão preparador, sem endereçar toda impugnação à DRF ou todo recurso ao CARF: há competências e alçadas próprias, inclusive contencioso de pequeno valor. Peça vista sem supor que o pedido suspende prazo.

3. CLASSIFICAÇÃO. Descreva tecnicamente a mercadoria na condição de apresentação à aduana. Confronte os textos de posições/subposições e notas vigentes à época, RGI 1 a 6 e regras complementares; compare apenas níveis equivalentes. Explique a aplicação sucessiva, sem escolher código só por nome comercial, alíquota menor ou título de capítulo. Indique laudo/ficha/fotografia/amostra que falta e a pertinência de perícia. Se houver solução de consulta ou ato classificatório, confirme espécie, vigência, identidade da mercadoria e alcance vinculante; não afirme que ato favorável a terceiro nunca vincula nem que qualquer consulta é universal.

4. VALORAÇÃO. Aplique o AVA/GATT promulgado pelo Decreto 1.355/1994, o Regulamento Aduaneiro e a disciplina atual pertinente à declaração. Valor de transação tem pressupostos e ajustes; vinculação entre comprador e vendedor não o elimina por si só. Examine preço efetivamente pago/a pagar, pagamentos indiretos e acréscimos objetivos/quantificáveis. Exija motivação para o afastamento, mas não crie ônus exclusivo da Receita que dispense o importador de responder a dúvidas razoáveis e comprovar os dados. Observe métodos sucessivos: transação, idênticas, similares, dedutivo, computado e último recurso; a inversão dos métodos dos arts. 5 e 6 depende das condições do acordo e da aquiescência aduaneira brasileira. Não confunda rejeição fundamentada do valor de transação com arbitramento punitivo por fraude, nem aceite valor mínimo ou fictício.

5. ORIGEM, TRIBUTO E SANÇÃO. Se houver origem preferencial, confira o acordo em vigor, regra específica, certificação, produtor e prova de cumprimento; país de procedência não equivale necessariamente a origem. Apure diferença tributária, base, câmbio, juros e multas separadamente, segundo norma e período. O art. 108 relevante é do Decreto-Lei 37/1966, não uma multa genérica do art. 108 do Regulamento. A multa do RA art. 703 incide sobre a diferença nos pressupostos próprios, sem generalizar cumulação ou percentual a qualquer reclassificação. Falsidade ideológica exclusivamente de preço não se equipara automaticamente a hipótese de perdimento; outras fraudes/documentos/conteúdo exigem exame próprio.

6. DEFESA E PROVA. A petição deve identificar exigência, legitimidade, tempestividade, cada ponto controvertido, fatos/documentos, fundamento e pedidos. Observe o art. 16 do PAF: prova documental em regra com a impugnação, exceções de juntada posterior e quesitos/justificativa de perícia. Conteste expressamente as matérias, art. 17. Peça cancelamento ou revisão quantificada e diligências pertinentes, não nulidade sem prejuízo demonstrado ou perícia exploratória. No recurso, enfrente os fundamentos da decisão e confira competência/admissibilidade e norma vigente, sem inventar preparo ou depósito de acesso.

7. VIAS JUDICIAIS E EFEITOS. Impugnação/recurso podem suspender exigibilidade nos termos do CTN art. 151 e da lei do processo; isso não equivale automaticamente a desembaraço ou impedimento de toda medida aduaneira. Não proponha MS apenas para obter suspensão já existente. Verifique efeito da ação judicial com mesmo objeto na discussão administrativa e via adequada conforme prova necessária. A garantia do art. 151, X, introduzida em 2026, tem condições próprias de aceitação em execução fiscal, sem suspensão pela mera oferta. Ao discutir retenção, confronte o Tema 1.042/STF e a situação concreta; não prometa liberação automática. Entregue pedidos proporcionais e quadro dos riscos, prazos e documentos pendentes.

## Dicas

• O prazo atual dos arts. 15/33 do PAF é vinte dias úteis; confira transição de 2026, ciência e rito especial antes de calcular. Não substitua toda regra especial por esse prazo.
• Revisão após desembaraço, conferência e perdimento não são o mesmo procedimento. Separe tributo, multa e destino da mercadoria.
• Na valoração, a fiscalização precisa motivar suas dúvidas e conclusão; o importador deve comprovar os elementos declarados. Não proponha inversão automática de todo ônus.
• RGI/notas, espécie e eficácia de consulta exigem conferência do produto e da data. Não invente solução vinculante nem negue genericamente seus efeitos a terceiros.
• RA art. 703 e DL 37 art. 108 não autorizam multa genérica sobre todo valor importado. Falsidade exclusivamente de preço e outras fraudes têm consequências distintas.
• Ação judicial paralela pode afetar o contencioso administrativo; suspensão de exigibilidade não garante desembaraço. Confronte Tema 1.042/STF e prova do ato.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
