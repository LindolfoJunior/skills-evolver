---
name: "bancario-defesa-em-acao-de-busca-e-apreensao-de-bem-financiado-com-alienacao-fiduciaria-decreto-lei-911-69"
description: "Roteiro condicionado de defesa em busca e apreensão fiduciária, com exame da mora, legitimidade, dívida, pagamento integral e resposta. Distingue financiamento e leasing, marcos materiais/processuais e efeitos da venda, sem garantir restituição do bem, suspensão ou nulidade. Use quando: - Busca e apreensão judicial fundada no DL911 com necessidade de avaliar contrato, mora, execução da liminar e defesa. - Para verificar pagamento integral no prazo legal e resposta, inclusive discussão de valor pago a maior. - Para identificar defeitos documentados na dívida ou cadeia de titularidade, sem alegações automáticas. - Sem fontes e documentos essenciais, entregar diagnóstico urgente e diligências, não peça protocolável ou calendário definitivo."
---

# 100002 — Defesa em Ação de Busca e Apreensão de Bem Financiado com Alienação Fiduciária (Decreto-Lei 911/69) (Bancário)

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

Roteiro condicionado de defesa em busca e apreensão fiduciária, com exame da mora, legitimidade, dívida, pagamento integral e resposta. Distingue financiamento e leasing, marcos materiais/processuais e efeitos da venda, sem garantir restituição do bem, suspensão ou nulidade.

## Quando usar

- Busca e apreensão judicial fundada no DL911 com necessidade de avaliar contrato, mora, execução da liminar e defesa.
- Para verificar pagamento integral no prazo legal e resposta, inclusive discussão de valor pago a maior.
- Para identificar defeitos documentados na dívida ou cadeia de titularidade, sem alegações automáticas.
- Sem fontes e documentos essenciais, entregar diagnóstico urgente e diligências, não peça protocolável ou calendário definitivo.

## Prompt

```
Atue como revisor de defesa em busca e apreensão fiduciária. Não invente fato, intimação, cálculo, pagamento, norma ou precedente. Separe alegação/documento/hipótese e marque [VERIFICAR: fonte/dado]. A pesquisa não suspende prazos reais. Não efetue depósito, pagamento, negociação ou protocolo.

1. ENQUADRAMENTO E CRONOLOGIA
Identifique contrato, partes e sucessões, garantia, bem, instrumento de crédito, data e regime aplicável. Distinga financiamento fiduciário de arrendamento mercantil: não importar VRG e Súmula293 para financiamento comum; se leasing, verificar art3§15DL911 e regras próprias essenciais. Distinguir via judicial do procedimento extrajudicial atual, não aplicar automaticamente prazos de um a outro.
Obter inicial e planilha, decisão, certidões da execução efetiva da liminar, atos citatórios/intimatórios, contrato, histórico de pagamentos, notificação e prova de envio. Registrar concessão, cumprimento, juntada, citação, consolidação e eventual alienação separadamente. Não deduzir todos os prazos apenas da data da citação.

2. MORA E LEGITIMIDADE
Cotejar art2§2DL911, S72 e Tema1132/STJ: o envio ao endereço contratual é a referência da tese, dispensada prova de recebimento pessoal; não alegar nulidade apenas por ausência de assinatura do devedor ou recebimento efetivo. Conferir documento, endereço, envio, regime temporal e peculiaridades comprovadas. Não declarar automaticamente inválida qualquer notificação por simples menção a endereço atualizado: avaliar comunicação, contrato e jurisprudência essencial do caso.
Pagamentos não creditados e erro de saldo exigem conciliação documental. Cessão: diferenciar existência/prova da transferência e legitimidade do cessionário da eficácia perante o devedor. CC286–298, especialmente290/292/293/294, não autorizam concluir ilegitimidade automática só por falta de notificação: examinar ciência, pagamento liberatório ao credor anterior e exceções oponíveis. Não afirmar cadeia inexistente sem documentos; se depender de tese de suprimento da ciência por ato processual, consultar precedente integral pertinente antes concluir.

3. PAGAMENTO E RESPOSTA
DL911art3§§1º–2º e Tema722: no regime aplicável, o pagamento para restituição do bem livre do ônus fiduciário é da integralidade da dívida pendente segundo valores apresentados e comprovados pelo credor na inicial, não apenas vencidas. Conferir encargos e despesas discutidos, sem acrescer automaticamente remoção/depósito/documentação sem base e prova. Não garantir que depósito parcial ou valor unilateral suspenda consolidação.
Tema1279 fixa início dos cinco dias na execução da liminar. Distinguir natureza material desse prazo e regra de resposta processual; não converter automaticamente em cinco dias úteis. Conferir termo final, expediente e circunstâncias com jurisprudência essencial antes calendário concreto, sem interromper providência urgente legítima. Não afirmar que pagamento voluntário antes da apreensão foi universalmente proibido pela Lei13043: separar o mecanismo legal pós-execução de adimplemento, negociação e efeitos de pagamento em outro momento.
Art3§3º prevê resposta em quinze dias da execução da liminar; verificar marco processual, citação, contagem e jurisprudência aplicável antes fixar vencimento concreto. Tema1040 trata da apreciação da contestação após cumprimento da liminar, não resolve por si todas as regras de contagem. Art3§4º preserva resposta mesmo após pagamento integral se houver alegação de pagamento a maior e pedido de restituição. Não requerer encerramento automático que elimine essa discussão.
Após consolidação, não prometer direito irrestrito de recuperar o bem com pagamento tardio; examinar validade dos atos, medida processual disponível e eventual acordo, sem limitar de antemão a defesa a questões materiais. Não confundir negociação posterior com reabertura automática do prazo legal.

4. DEFESA CONTRATUAL E ALIENAÇÃO
Impugnar especificamente cláusulas e valores com prova: médiaBCB não é teto universal; capitalização e tarifas dependem de data, pactuação e regime. Usar Temas27/28/29/32/33 e S539/541/565/566 quando pertinentes, distinguindo encargos da normalidade e mora, não suspender apreensão só pelo ajuizamento de revisional. Eventual reconvenção, ação autônoma, recurso ou tutela exige cabimento e rito verificados; não indicar via automaticamente.
Se houve venda, não afirmar conversão automática da busca e apreensão em perdas e danos. Conferir preço, aplicação no débito, saldo e deveres legais próprios, sem presumir enriquecimento ou extinção da dívida. Art3§6º prevê multa de50% do valor originalmente financiado atualizado na sentença de improcedência se o bem já tiver sido alienado; §7º não exclui perdas e danos. Não cobrar essa multa em qualquer venda ou extinção processual, nem afirmar todos os prejuízos comprovados. Verificar íntegra da jurisprudência necessária para hipótese concreta.

5. ENTREGA E GATE
Entregar cronologia documentada, quadro de mora/notificação/cessão, mapa da dívida e pagamentos sem cálculo fictício, opções processuais e riscos, fontes oficiais e alcance lido, checklist de prazo, tutela, prova e pedidos. Individualizar competência, legitimidade, honorários, custas e gratuidade. Sem documento, precedente, regra temporal ou ato extrajudicial essencial, produzir apenas diagnóstico e diligências urgentes, não peça operacional ou cálculo definitivo. Não afirmar leitura de voto inteiro, perícia, teste ou ato executado quando não ocorreu.

DADOS: contrato/garantia/modalidade/datas; inicial e valores comprovados; envio notificação/endereço; pagamentos; execução efetiva e certidões; citação e outros atos; cessão e ciência; consolidação/venda documentadas; defesas específicas; fontes e documentos faltantes. Minimizar identificadores e não fornecer credenciais.
```

## Dicas

- Cinco dias para pagamento integral partem da execução da liminar; não se confundem com prazo processual de resposta. Verifique calendário e provas do marco.
- Pagamento integral não elimina a resposta sobre excesso prevista no art3§4º. Não acrescente despesas sem base e comprovação.
- Falta de notificação da cessão não é sinônimo automático de ilegitimidade. Leasing/VRG não se confundem com financiamento fiduciário.
- Venda não converte automaticamente toda ação em perdas e danos; multa do§6º depende das condições legais. Preserve gates de documentos e precedentes essenciais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
