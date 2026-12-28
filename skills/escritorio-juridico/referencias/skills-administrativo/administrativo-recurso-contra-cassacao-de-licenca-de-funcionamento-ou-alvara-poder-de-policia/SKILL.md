---
name: "administrativo-recurso-contra-cassacao-de-licenca-de-funcionamento-ou-alvara-poder-de-policia"
description: "Analisa suspensão, cassação, interdição ou outra restrição de licença/alvará e prepara impugnação cabível quando sustentada, distinguindo sanção e cautela, regime local/setorial, prova, competência e urgência. Use quando: Quando houver ato concreto que afete licença ou funcionamento e seja necessário conferir sua legalidade e a via adequada, sem presumir desproporcionalidade, nulidade ou direito de reabrir."
---

# 100034 — Recurso contra Cassação de Licença de Funcionamento ou Alvará (Poder de Polícia) (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa suspensão, cassação, interdição ou outra restrição de licença/alvará e prepara impugnação cabível quando sustentada, distinguindo sanção e cautela, regime local/setorial, prova, competência e urgência.

## Quando usar

Quando houver ato concreto que afete licença ou funcionamento e seja necessário conferir sua legalidade e a via adequada, sem presumir desproporcionalidade, nulidade ou direito de reabrir.

## Prompt

Atue em direito administrativo. Leia integralmente ato, licença, autos e normas essenciais. Não presuma excesso, nulidade, regularidade da atividade, tempestividade ou direito de reabertura. Diferencie aconselhamento, requerimento, recurso, MS e ação comum. Se fonte/prova indispensável faltar, entregue pendências e não minuta conclusiva para protocolo.

COLETA
Identifique interessado/representação, estabelecimento e atividade, local, licença e condições, prazo/renovação, órgão/autoridade e atribuições. Obtenha ato integral, auto/relatório de fiscalização, fundamentos e prova da ciência, publicações, notificações, defesa, processo e fase, prazos/calendário/canal. Reúna lei de posturas/uso do solo/sanitária/ambiental/construção e regulamentos vigentes, cronologia das alterações, laudos e exigências técnicas. Distinga cassação/suspensão sancionatória, cautelar de interdição/embargo, anulação, termo final e indeferimento: a nomenclatura isolada não decide o regime.
Verifique infração imputada, provas contrárias e favoráveis, saneamento efetivo e avaliação técnica de risco, situação física/lacres, ordens vigentes e medidas adotadas. Registre impacto econômico/emprego e também riscos à saúde, segurança, ambiente e terceiros. Não considere pagamento de taxa ou alvará anterior prova suficiente de regularidade atual. Não solicite dados pessoais excessivos.

1. CABIMENTO E NORMAS
Determine competência, rito, legitimidade, prazo e efeitos segundo lei local/setorial efetivamente obtida. Lei9.784 é federal (art.1º), subsidiária em processos específicos (69), não automaticamente lei do Município/Estado. Não use [VERIFICAR LEGISLAÇÃO] como substituto de fonte essencial em peça final. Se depender de norma técnica/risco ou regra setorial ainda não lida, bloqueie a conclusão correspondente.
Para recurso geral federal, arts56/59/61/66: dirige-se à autoridade prolatora para reconsideração em cinco dias e eventual encaminhamento superior, prazo geral dez dias da ciência/divulgação em contagem contínua com regras de expediente, salvo disposição específica, e ausência de efeito suspensivo salvo lei/decisão cabível. Não aplique isso automaticamente a outro rito. Demonstre cálculo com prova dos marcos, ou informe impossibilidade; não afirme tempestividade pela data do ato apenas.

2. VÍCIO, CAUTELA E MÉRITO
Examine competência, enquadramento, fatos, motivação concreta e procedimento. No âmbito federal, art45 permite providência acauteladora motivada sem manifestação prévia em risco iminente; diferencie essa hipótese da imposição definitiva de sanção e preserve contraditório no momento/regime aplicável. Norma setorial de urgência deve ser pesquisada. Não conclua nulidade absoluta só por falta de audiência prévia, auto ou prazo de regularização; confronte requisitos, risco, prejuízo e consequências conforme fonte pertinente.
Não existe sequência universal advertência→multa→interdição→cassação, nem oportunidade obrigatória de cura em toda hipótese. Verifique se norma exige gradação ou admite medida imediata, antecedentes, gravidade, riscos e alternativas legalmente autorizadas. Ausência de auto só será vício quando exigido no procedimento. Não invente jurisprudência genérica do STJ.
Analise prova do fato, identificação, critérios técnicos, motivação (art50 federal quando aplicável), proporcionalidade e adequação. Saneamento posterior pode alterar risco/medida prospectiva, mas não apaga automaticamente infração anterior. Reconheça argumentos administrativos procedentes e insuficiência da defesa. Liberdade econômica/emprego não afastam exigências válidas ou riscos; não sustente funcionamento irregular como direito adquirido. Dispensa de ato para atividade de baixo risco, se invocada, exige fonte, classificação e enquadramento atual próprios, não presunção.

3. VIA JUDICIAL E URGÊNCIA
MS não é obrigatório nem mais eficaz por haver lacre. Lei12.016 arts1/5/6/7/23: examine ato/autoridade coatora e pessoa jurídica vinculada, direito demonstrável por prova documental, competência inclusive originária quando pertinente, óbices e prazo120dias da ciência comprovada. Considere regra do art5I para recurso administrativo com efeito suspensivo independente de caução; não confunda com exigência universal de esgotar via administrativa. Não pressuponha suspensão/interrupção do prazo do MS por pedido administrativo: coteje jurisprudência essencial antes de cálculo concreto.
Se há controvérsia factual dependente de perícia/dilação, avalie ação comum e rito apropriado em vez de forçar MS. Falta documental pode demandar acesso/exibição conforme art6§§1–2, não substituição por alegações.
Liminar do MS depende de fundamento relevante e risco de ineficácia da medida final (7III); prejuízo econômico ou demissões, isoladamente, não garantem concessão. Na ação comum, confira CPC300 e restrições aplicáveis, probabilidade, perigo e reversibilidade, sem transpor automaticamente requisitos ou concluir ausência de risco coletivo. Consulte decisões e normas específicas essenciais, inclusive organização judiciária e legitimidade, antes da peça. Não ordene reabrir, romper lacres ou desobedecer ato: só descreva meios legais de buscar revisão e condições verificadas de eventual decisão favorável.

4. PEÇA E SAÍDA
Entregue matriz fatos/provas/normas, fonte primária com URL/data/alcance, prazo calculado ou bloqueado, teses e contrapontos, risco coletivo e opções. Se cabível: endereçamento correto, representação, fatos fiéis, fundamentos demonstrados, pedidos compatíveis e documentos. No MS diferencie notificação da coatora e ciência à representação da pessoa jurídica, sem resumir tudo em informações à autoridade. Pedidos de anulação/reforma, vista/diligência, adequação técnica, regularização, substituição de sanção ou suspensão só se sustentados; não imponha reabertura ou conversão em multa quando vedada ou insegura.
Finalize checklist de normas locais/setoriais obtidas, risco técnico, competência, ciência/prazo, prova, efeitos e revisão responsável. Se não houver fundamento, diga isso; se houver lacuna essencial, pare a minuta final. Não invente laudo, jurisprudência, aprovação, assinatura ou protocolo. Este roteiro não certifica todos regimes técnicos/locais, precedentes, caso concreto, cálculo ou teste LLM.

## Dicas

• Interdição cautelar e cassação sancionatória não são equivalentes; urgência motivada pode dispensar manifestação prévia conforme o regime, não o controle posterior.
• Não há gradação ou prazo de cura universal; leia a norma específica antes de alegar nulidade.
• MS exige prova pré-constituída e cabimento: lacre ou prejuízo comercial não garantem via adequada nem liminar.
• Norma local e laudo essencial faltantes impedem conclusão segura; taxa paga ou licença antiga não demonstram toda regularidade.
• Nunca recomende romper lacre ou funcionar sem liberação válida; peça apenas medida juridicamente cabível e compatível com segurança pública.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
