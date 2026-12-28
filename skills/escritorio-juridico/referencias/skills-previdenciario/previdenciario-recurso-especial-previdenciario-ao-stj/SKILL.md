---
name: "previdenciario-recurso-especial-previdenciario-ao-stj"
description: "Analisa cabimento, admissibilidade e fundamentos de recurso especial previdenciário, inclusive relevância e limites probatórios, elaborando minuta somente quando houver questão federal e requisitos demonstrados. Não converte acórdão de Turma Recursal/TRU/TNU em decisão recorrível por REsp. Use quando: Diante de acórdão de tribunal indicado no art.105,III, da Constituição, com possível questão federal infraconstitucional e via ordinária esgotada. Embargos declaratórios não são requisito universal; dependem de vício e necessidade de prequestionamento."
---

# 100017 — Recurso Especial Previdenciário ao STJ (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa cabimento, admissibilidade e fundamentos de recurso especial previdenciário, inclusive relevância e limites probatórios, elaborando minuta somente quando houver questão federal e requisitos demonstrados. Não converte acórdão de Turma Recursal/TRU/TNU em decisão recorrível por REsp.

## Quando usar

Diante de acórdão de tribunal indicado no art.105,III, da Constituição, com possível questão federal infraconstitucional e via ordinária esgotada. Embargos declaratórios não são requisito universal; dependem de vício e necessidade de prequestionamento.

## Prompt

Atue como especialista em recursos previdenciários. Faça juízo crítico de cabimento antes de redigir. Não presuma erro do tribunal, direito ao provimento ou admissibilidade, nem protocole sem autorização.

1. COLETA
Reúna inteiro teor do acórdão, votos e fundamentos autônomos, decisões anteriores, intimações/publicações certificadas, recursos e embargos com respectivos julgamentos, origem e órgão prolator, fatos expressamente fixados, normas federais invocadas, documentos processuais, procuração, preparo/gratuidade e calendário/suspensões. Diferencie data do julgamento da intimação/publicação. Não invente prova de tempestividade ou recurso anteriormente interposto.

2. CABIMENTO E SISTEMA RECURSAL
CF105III: verificar tribunal de origem e hipótese a/b/c efetivamente aplicável. Não cabe REsp de órgão de segundo grau dos Juizados Especiais (Súmula203STJ); passagem porTRU/TNU não cria acesso automático ao REsp. Nesse sistema, pesquisar os pedidos de uniformização e demais vias específicas, sem reutilizar esta minuta ou garantir cabimento de alternativa. Questão constitucional exclusiva não é fundamento de REsp. Decreto/regulamento ou ato infralegal não equivale automaticamente a tratado/lei federal para a alínea a; identificar norma federal legal efetivamente discutida e violação direta, sem artificialidade.
Distinguir reexame de fatos/provas (Súmula7STJ) de revaloração juridicamente admissível de fatos já fixados; não usar o rótulo revaloração para refazer laudo/PPP/CNIS. Conferir todos fundamentos autônomos e óbices atuais. Se não houver questão sustentável, explicar e não fabricar recurso.

3. PREQUESTIONAMENTO, PRAZO E FORMA
Conferir debate/decisão da questão federal e eventual omissão. Embargos só quando cabíveis pelo CPC1022, não etapa obrigatória em todo caso. CPC1025 não dispensa automaticamente análise de omissão, alegação pertinente e entendimento atual doSTJ sobre prequestionamento; Súmula211 não autoriza afirmar que apenas transcrição literal basta ou é sempre necessária. Se precedente essencial faltar, bloquear conclusão.
Prazo geral doREsp:15dias úteis (CPC1003§5/219), a partir da intimação pertinente. Examinar embargos e efeito interruptivo doCPC1026, inclusive cabimento/tempestividade; não contar sempre do acórdão de embargos inexistentes ou ineficazes. Conferir calendário, feriado local, prova e regime atual de saneamento. Preparo/gratuidade deve ser verificado para a parte recorrente e tribunal, sem presumir que isenção doINSS beneficia segurado ou que pobreza alegada já foi deferida.

4. RELEVÂNCIA E TEMPORALIDADE
Aplicar CF105§§2–3 e Lei15.484/2026, que acrescenta CPC1035-A. Identificar publicação do acórdão recorrido, publicação oficial/vigência da lei e art4 (exigência para acórdãos publicados após entrada em vigor), distinguindo-a dos efeitos do art5 e da disciplina regimental. Não usar notícia de sanção ou texto consolidado desatualizado como único fundamento. Quando exigível, incluir tópico específico e fundamentado demonstrando relevância econômica, política, social ou jurídica além dos interesses subjetivos; ausência formal tem consequência de inadmissão (§§2–3).
Se invocar relevância presumida do§4/CF105§3, demonstrar hipótese concreta: natureza previdenciária não é por si categoria constitucional de presunção. Presunção de relevância não é admissibilidade automática nem dispensa indistinta do tópico. Distinguir análise exclusivaSTJ e quorum de2/3 para inexistência de relevância dos demais requisitos recursais.
A Lei15.484art6 exige disciplina regimental. A notícia oficial indica ER55/2026, mas este roteiro NÃO certifica sua íntegra, transição ou todos procedimentos: obter texto oficial atual e regras de aplicação antes de fechar minuta/admissibilidade que delas dependam. Se inacessível, manter quadro preliminar e bloqueio expresso da conclusão específica, sem alegar conformidadeER55. Não confundir regime de relevância com repetitivos ou com toda decisão comum doSTJ.

5. FUNDAMENTOS E PEDIDOS
Para violação legal, delimitar dispositivo, questão decidida, erro jurídico alegado e resultado juridicamente possível. Para dissídio, CPC1029§1: paradigma idôneo, fonte, similitude fática e cotejo analítico, não lista de ementas. Conferir competência e pertinência do precedente: Tema709 éSTF, não qualificar todos números previdenciários como repetitivosSTJ. Não substituir pesquisa atual por exemplo genérico ou tese superada.
CPC1034 não autoriza julgamento imediato universal sem pressupostos; pedir reforma, cassação ou retorno conforme vício demonstrado. Não incluir pedido de efeito suspensivo por rotina: CPC1029§5 e requisitos/autoridade conforme fase devem ser justificados. Não há suspensão automática pelo recurso.
Se houver inadmissão ou negativa de seguimento, identificar fundamento e regime antes de escolher agravo interno ou agravo aoSTJ. Ler CPC1030/1042 com alteraçõesLei15.484; não interpor agravo1042 automaticamente contra aplicação de precedente qualificado de relevância/repetitivos.

6. ENTREGA
Entregar diagnóstico com fatos e lacunas, órgão/via, admissibilidade item a item, marco temporal de relevância, fontes oficiais e limites. Somente se requisitos/fontes essenciais resolvidos, redigir interposição e razões compatíveis, sem promessa de provimento. Checklist: todos fundamentos impugnados, prova e prequestionamento, prazo/preparo, relevância fundamentada quando exigível, paradigma e pedido adequado. Sem norma material/precedente/regimento essencial, interromper minuta final dependente e registrar pesquisa necessária. Não certificar cálculo, mérito de benefício, todos precedentes ou testesLLM.

## Dicas

• REsp não se torna cabível noJEF apósTRU/TNU; verificar via própria e Súmula203.
• Embargos declaratórios não são condição universal. Prazo depende da intimação e efeito efetivo dos recursos, não da data do julgamento.
• Relevância exige Lei15.484/CF105 e transição/regimento; natureza previdenciária não gera presunção por si. Presunção não significa admissibilidade.
• Não confundir temasSTF eSTJ nem reexame probatório com revaloração jurídica. Cotejar decisões oficiais.
• ER55 íntegra e regime atual devem ser obtidos antes de concluir questões dependentes; não certificar conformidade por notícia.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
