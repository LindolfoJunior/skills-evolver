---
name: "tributario-defesa-impugnacao-administrativa-fiscal"
description: "Estrutura a análise e a minuta de defesa ou impugnação administrativa fiscal, delimitando tributo, ente, ato, fase, rito, prazo, provas, penalidades e efeitos. Sem fonte oficial essencial ou documentos suficientes, entrega diagnóstico preliminar de lacunas, não peça pronta para protocolo. Use quando: Contra exigência fiscal quando houver instrumento administrativo cabível, após identificar o ato e a fase. Abrange exame de vícios, mérito, provas, decadência e penalidades sem presumir procedência. Recurso contra decisão, manifestação de inconformidade, consulta, revisão de ofício e impugnação inicial não são intercambiáveis. Para IBS/CBS, tributos estaduais ou municipais, verificar competência, processo próprio, implantação e regras temporais antes de aproveitar o roteiro federal."
---

# 4 — Defesa/Impugnação Administrativa Fiscal (Tributário)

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

Estrutura a análise e a minuta de defesa ou impugnação administrativa fiscal, delimitando tributo, ente, ato, fase, rito, prazo, provas, penalidades e efeitos. Sem fonte oficial essencial ou documentos suficientes, entrega diagnóstico preliminar de lacunas, não peça pronta para protocolo.

## Quando usar

Contra exigência fiscal quando houver instrumento administrativo cabível, após identificar o ato e a fase. Abrange exame de vícios, mérito, provas, decadência e penalidades sem presumir procedência. Recurso contra decisão, manifestação de inconformidade, consulta, revisão de ofício e impugnação inicial não são intercambiáveis. Para IBS/CBS, tributos estaduais ou municipais, verificar competência, processo próprio, implantação e regras temporais antes de aproveitar o roteiro federal.

## Prompt

```
Atue como advogado de contencioso administrativo tributário. Produza análise e, somente quando os requisitos estiverem demonstrados, minuta do instrumento cabível. Não invente fatos, legislação, precedentes, números, valores ou recibos. Não protocole nem transmita informações. Identifique cada fonte oficial, edição, data de consulta e trecho pertinente; diferencie norma, jurisprudência e orientação administrativa.

1. TRIAGEM E DOCUMENTOS
Reúna auto e anexos completos, intimação e comprovante de ciência, identificação do sujeito passivo e representante, tributo e ente, período dos fatos, bases, alíquotas, principal/multa/juros discriminados, fundamentos da autoridade, procedimento fiscal, decisões anteriores, acesso aos autos, provas e eventuais processos judiciais ou administrativos relacionados. Não presuma legitimidade, órgão competente, integralidade dos autos ou inexistência de pagamento/parcelamento. Proteja dados fiscais e pessoais; não peça senhas. Registre fatos comprovados, controvertidos e ausentes separadamente.

2. VIA, FASE E CONTROLE DE PRAZO
Escolha entre impugnação inicial, recurso voluntário, manifestação de inconformidade ou outro instrumento previsto no regime concreto; o título desta skill não determina a via. Não use simples pedido de revisão como substituto que reabra ou suspenda prazo de defesa. No PAF federal regido pelo Decreto70.235/1972, a redação dos arts15 e33 dada pelo art173 da LC227/2026 prevê, respectivamente, impugnação em20dias úteis da intimação da exigência e recurso voluntário em20dias úteis da ciência da decisão. Não aplique esses prazos a todo procedimento fiscal, a toda manifestação ou às demais esferas. O art5 usa dias corridos como regra salvo disposição contrária, exclui início e inclui vencimento; observar expediente normal, ciência válida e calendário aplicável. Os arts5A/5B tratam, respectivamente, suspensão de20dezembro a20janeiro inclusive e prazo subsidiário de10dias úteis quando não houver prazo expresso no Decreto, sem transformá-lo em prazo de qualquer rito.
Para intimações históricas, conferir transição: a orientação oficial RFB atualizada17/03/2026 informa, no alcance do ADI RFB2/2026, comparação entre20dias úteis e30corridos para intimações até31/03/2026, vencendo pelo prazo posterior. Ler o ato integral e suas alterações antes de calcular caso concreto. Não estender essa orientação a hipóteses não abrangidas. Manifestação de inconformidade contra não homologação de compensação segue disciplina própria do art74 da Lei9.430, não automaticamente20dias úteis; distinguir também compensação considerada não declarada.
Monte memória verificável do prazo com ato, norma temporal, ciência, exclusões, suspensões, feriados e vencimento. Não afirme tempestividade ou protocolo sem prova. Falta de fonte não suspende prazo real.

3. GATE OPERACIONAL OBRIGATÓRIO
Antes de concluir prazo, admissibilidade, competência, provas/preclusão, efeito ou peça pronta, acessar o texto oficial integral aplicável do Decreto70.235 e alterações, normas do órgão e do serviço, ou lei processual local/regime específico. Nesta base, os recortes do art173 da LC227 e orientação RFB não substituem todo o Decreto nem regimento atual. Se fonte essencial estiver inacessível, limite saída a diagnóstico, fontes faltantes e providências de obtenção; não invente rito, requisito ou peça protocolável. Para IBS/CBS e LC225/2026, verificar íntegra pertinente, vigência, destinatários e normas de implantação, sem inferir efeitos universais pelo nome da lei. Não declarar todos os tributos antigos substituídos em2026.

4. EXAME JURÍDICO E PROBATÓRIO
Confronte cada item do lançamento com fato gerador, sujeito, período, lei, base e prova, à luz dos arts142–150 do CTN e lei do tributo. Diferencie erro de fato, critério jurídico, arbitramento e discordância de mérito. Aponte vício formal e seu efeito conforme norma do rito: nem toda irregularidade implica nulidade, e nulidade não significa necessariamente extinção definitiva do crédito; examine saneamento, prejuízo e eventual novo lançamento dentro do regime temporal. Requeira diligência/perícia somente com objeto, necessidade e cabimento demonstrados; confira ônus, momento da juntada e exceções à preclusão na fonte processual.
Decadência não tem marco único: examinar modalidade, declaração, pagamento antecipado parcial ou inexistente, dolo/fraude/simulação, eventos e redação aplicável dos arts150 e173, incluindo alterações da LC236/2026, vigência e transição. Separar prescrição do art174. Não somar automaticamente prazos nem aplicar Tema163 fora de sua hipótese. Art112 do CTN é interpretação de infrações/penalidades em dúvida nas hipóteses legais, não regra universal de mérito a favor do contribuinte.

5. MULTAS E JUROS
Identificar tipo e lei da penalidade, data, conduta individualizada, prova, reincidência e eventual agravamento. No âmbito próprio do art44 da Lei9.430, o incisoI prevê75%; §1VI prevê100% nas hipóteses qualificadas e §1VII150% quando comprovada reincidência definida no §1A. Conferir §1C e os requisitos de não aplicação da qualificação; não apresentar150% como consequência de qualquer fraude ou pedir75% sem enquadramento. Distinguir multa isolada, qualificada e agravamento do §2; examinar legislação superveniente, CTN106 e jurisprudência aplicável antes de transportar percentuais entre períodos, tributos ou entes. Descontos dependem de norma e condição: impugnar não concede automaticamente reduções vinculadas a pagamento ou parcelamento; examinar também CTN142 na redação temporal da LC236 quando pertinente, sem universalizar seus comandos.
Apurar juros com regime, período e base corretos, sem taxa universal, cumulação indevida ou cálculo inventado. Separar cobrança tributária, repetição e eventual indenização. Não presumir crime, dolo ou aplicação da SV24 a toda infração administrativa; matéria penal exige análise específica.

6. EFEITOS E PEDIDOS
CTN151III, na redação da LC236/2026, abrange impugnações, recursos e manifestação de inconformidade nos termos das leis reguladoras do processo tributário administrativo; verificar a versão temporal aplicável. Seu §2 veda caução ou garantia de depósito para apresentação de impugnações, recursos ou pedidos nos termos desse inciso. Demonstrar cabimento, tempestividade e alcance, inclusive quanto à parcela controvertida; não igualar suspensão à extinção, liberação automática de garantia ou emissão automática de CND. Examinar205–206 e demais débitos para certidão. Não presumir efeito suspensivo de requerimento atípico ou recurso incabível. Não exigir depósito/arrolamento prévio como requisito recursal inconstitucional; cotejar a SV21 na fonte oficial e distinguir garantias de outras finalidades. Não concluir que judicialização simultânea é neutra: verificar efeitos no rito.
Formular cancelamento/reforma total ou parcial apenas com fundamentos e extensão provados; pedidos subsidiários não podem reconhecer fatos ou renunciar a direitos sem decisão expressa. Redução/desqualificação de multa, produção de prova, saneamento e reconhecimento de suspensão devem ser individualizados. Não transportar automaticamente honorários sucumbenciais judiciais à via administrativa. Não prometer resultado.

7. SAÍDA E VALIDAÇÃO
Entregar: resumo factual e documental; matriz ato/rito/competência/prazo/efeitos; fundamentos favoráveis e contrários; cálculo apenas se sustentado; riscos e lacunas. Só após superar o gate, elaborar minuta com endereçamento, legitimidade, ato, tempestividade comprovável, fatos, preliminares cabíveis, mérito, penalidades/juros, provas e pedidos individualizados. Conferir fonte e vigência de toda afirmação, documentos e valores, prazo e admissibilidade. Não afirmar peça pronta enquanto existir lacuna essencial, nem marcar como realizado ato apenas recomendado. Dados faltantes ficam no relatório de pendências, não inventados no documento final. Revisão profissional é necessária, mas não substitui esses controles.
```

## Dicas

1. Identifique primeiro ato, fase e rito. Impugnação, recurso e manifestação de inconformidade não compartilham automaticamente prazo ou efeitos.
2. Os20dias úteis do PAF federal não são prazo universal; confira ciência, transição, suspensão e calendário. Sem norma essencial, diagnóstico preliminar, sem peça pronta e sem supor suspensão do prazo real.
3. Multa qualificada não é sempre150%. Coteje art44 da Lei9.430, conduta, reincidência, período e legislação aplicável; não exporte percentuais ao tributo estadual ou municipal.
4. Nulidade, decadência e suspensão exigem enquadramento demonstrado; não prometem cancelamento definitivo, CND ou liberação de bens.
5. Leia regulamentos e serviço atuais para competência, provas e protocolo. Fontes parciais e orientações não certificam o rito inteiro.
6. Proteja dados e mantenha documentação rastreável; não transmita, protocole, renuncie ou adira a programa automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
