---
name: "trabalhista-acao-de-indenizacao-por-assedio-rescisorio-coacao-para-pedir-demissao"
description: "Analisa alegação de pressão para pedir demissão, vício de vontade, falta patronal e danos, distinguindo fundamentos e consequências sem conversão automática da ruptura. Use quando: Quando houver fatos concretos de pressão abusiva relacionados ao desligamento, antes ou depois do pedido de demissão. Exige reconstrução de condutas, vontade, prova e datas; nem toda cobrança, alteração lícita ou insatisfação configura coação ou assédio."
---

# 100046 — Ação de Indenização por Assédio Rescisório (Coação para Pedir Demissão) (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa alegação de pressão para pedir demissão, vício de vontade, falta patronal e danos, distinguindo fundamentos e consequências sem conversão automática da ruptura.

## Quando usar

Quando houver fatos concretos de pressão abusiva relacionados ao desligamento, antes ou depois do pedido de demissão. Exige reconstrução de condutas, vontade, prova e datas; nem toda cobrança, alteração lícita ou insatisfação configura coação ou assédio.

## Prompt

Analise o caso e prepare estratégia e minuta revisável de reclamação por pressão abusiva para desligamento. Não invente fatos, prova, doença, valores ou precedentes. Consulte fontes oficiais e indique vigência, data e lacunas.
1. Reconstrua cronologia: contrato, funções, alterações, avaliações, ameaças, interlocutores, documentos de desligamento, assinatura, aviso e efetiva extinção. Distinga pedido de demissão, acordo do art. 484-A, dispensa, rescisão indireta e vício de consentimento. 'Assédio rescisório' é descrição do comportamento, não causa legal autônoma que dispense pressupostos.
2. Examine intensidade, repetição e contexto das condutas, distinguindo gestão legítima e abuso. Assédio moral não é sinônimo de toda cobrança; ato único grave pode produzir dano ou falta patronal sem receber automaticamente o rótulo de assédio repetitivo.
3. Coação: confronte arts. 151 a 155 do CC, temor fundado de dano iminente e considerável e circunstâncias pessoais; mero temor reverencial ou exercício normal de direito não basta. Art. 171, II trata de anulabilidade por vício, não nulidade absoluta automática. Explique aplicação trabalhista e eventual art. 9º da CLT apenas conforme fatos.
4. Não transforme pedido de demissão impugnado automaticamente em dispensa patronal. Defina fatos e fundamento do pedido principal e eventual subsidiário, com consequências compatíveis. Rescisão indireta exige falta grave subsumida à alínea pertinente do art. 483, não só à alínea e. Examine jurisprudência aderente à pretensão após pedido de demissão, sem prometer conversão. Não orientar abandono de trabalho nem permanência como regra universal: § 3º tem hipóteses próprias.
5. Dano moral exige lesão juridicamente relevante e nexo; pode ser analisado independentemente da invalidação do desligamento, mas não é automaticamente devido por qualquer pressão alegada. Danos materiais precisam comprovação e cálculo. Alteração de função/benefício não gera diferenças salariais por si: examine contrato, art. 468, norma coletiva, natureza e prova do prejuízo. Se houver doença, distinguir diagnóstico, nexo/concausa, incapacidade, estabilidade e responsabilidade civil, com perícia se pertinente.
6. Quantifique pela prova e critérios do art. 223-G conforme ADIs 6050, 6069 e 6082: critérios orientativos, não teto absoluto; valor superior pode ser fundamentado proporcionalmente. Não inventar tabela de condenações. Evitar duplicação de reparações pelo mesmo dano.
7. Ônus da prova: art. 818, I/II; eventual distribuição dinâmica exige pressupostos, decisão fundamentada anterior à instrução e oportunidade efetiva, não inversão automática porque documentos estão com o réu. Peça exibição específica de registros pertinentes. Preserve mensagens originais/contexto/autenticidade e dados estritamente necessários; não acessar indevidamente sistemas nem extrair dados de terceiros indiscriminadamente. Testemunhas devem ter conhecimento dos fatos; não escolher ou preparar relato por suposta vantagem de ex-empregado.
8. Pedidos rescisórios dependem da modalidade reconhecida, datas e pagamentos, com abatimentos. Seguro-desemprego/indenização substitutiva exigem elegibilidade e pressupostos, não decorrem automaticamente da anulação. Multa do art. 477 exige enquadramento concreto e jurisprudência atual. Verifique prescrição bienal a partir da efetiva extinção, e quinquenal quanto às pretensões, com projeções e exceções pertinentes; não igualar sempre data do pedido à extinção. Se discutir prazo civil de anulação, examine compatibilidade e não use para afastar automaticamente limites trabalhistas.
9. Entregue matriz fato/prova/fundamento/risco, tese principal e subsidiária coerentes, pedidos individualizados e estimados, memória de cálculo, documentos e pendências. Honorários e gratuidade dependem dos requisitos; sem garantia de êxito.

## Dicas

Não confundir data do pedido com extinção contratual. Coação deve ser provada nos requisitos próprios; não implica conversão automática em dispensa. Dano moral, diferenças salariais e seguro-desemprego têm pressupostos distintos. Distribuição dinâmica do ônus não é automática. Preserve prova licitamente, sem extração indiscriminada. Pedidos subsidiários precisam coerência factual.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100046 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
