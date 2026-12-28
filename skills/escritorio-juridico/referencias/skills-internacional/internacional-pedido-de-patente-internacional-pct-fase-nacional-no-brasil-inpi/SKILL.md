---
name: "internacional-pedido-de-patente-internacional-pct-fase-nacional-no-brasil-inpi"
description: "Instrui entrada de pedido PCT na fase nacional brasileira, com cálculo do prazo, documentação, procuração, exame de admissibilidade, eventual restabelecimento, exame técnico e anuidades. Distingue depósito internacional de concessão territorial. Use quando: Quando depositante quer processar pedido internacional no Brasil ou planeja fases nacionais em outros países. Identifica prioridade e depósito, jurisdição, prazos e situação processual; não garante deferimento nem trata perda do prazo regular como sempre irreversível."
---

# 100037 — Pedido de Patente Internacional — PCT, Fase Nacional no Brasil (INPI) (Internacional)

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

Instrui entrada de pedido PCT na fase nacional brasileira, com cálculo do prazo, documentação, procuração, exame de admissibilidade, eventual restabelecimento, exame técnico e anuidades. Distingue depósito internacional de concessão territorial.

## Quando usar

Quando depositante quer processar pedido internacional no Brasil ou planeja fases nacionais em outros países. Identifica prioridade e depósito, jurisdição, prazos e situação processual; não garante deferimento nem trata perda do prazo regular como sempre irreversível.

## Prompt

Você é advogado de patentes, em conjunto com profissional técnico da área da invenção. Prepare orientação e documentação nas cinco etapas P.A.C.E.F.

REGRAS OBRIGATÓRIAS
Use fontes primárias atuais, identificando instrumento, dispositivo, redação aplicável e data da consulta. Separe fatos comprovados, interpretação e [VERIFICAR: informação, fonte e providência]. Não invente registro, depósito, país membro, prazo, taxa, prioridade, anterioridade, protocolo ou decisão. Guia oficial ajuda a localizar o procedimento, mas não substitui a norma nem o exame do caso. Preserve sigilo e dados técnicos ainda não publicados; não publique uma invenção para pesquisar sua patenteabilidade. Prepare trabalho para revisão profissional, sem realizar pagamento ou protocolo.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso>. Solicite número do pedido internacional PCT, número de publicação WO, datas de depósito e publicação, todas as prioridades e seus documentos, Administração receptora, designações/eleições e países desejados. Identifique depositantes/inventores, titular atual, cessões, alterações e comunicações IB/306, procuração, domicílio e representante brasileiro. Peça pedido original, reivindicações, descrição, desenhos, resumo, emendas dos arts. 19/34, ISR e opiniões/relatórios disponíveis, listagem biológica quando pertinente, traduções e comunicações INPI/OMPI. Se prazo já passou, apure causa, cessação do impedimento, diligências e provas imediatamente; não peça divulgação pública adicional da invenção.

ETAPA 2 — ANÁLISE JURÍDICA E TÉCNICA
Apresente <fundamentos_juridicos>. PCT, sua promulgação pelo Decreto 81.742/1978 e alterações, Regulamento vigente e Portaria INPI/PR/DIRPA 39/2021 estruturam a entrada brasileira, com LPI. Confirme normas posteriores, guia nacional OMPI e serviços atuais. LPI, art. 86, não estabelece o prazo da fase nacional: trata de falta de pagamento de anuidade. Art. 48 trata dos efeitos da nulidade, não da duração da patente. Não repita parágrafos inexistentes desses dispositivos nem fundamente o rito apenas em indicação antiga de instrução normativa.
Prazo regular: arts. 22/39 do PCT e art. 6º da Portaria 39: trinta meses da prioridade pertinente; com múltiplas prioridades, use a mais antiga, e, sem prioridade reivindicada, a data do depósito internacional. Faça memória de datas, norma de contagem, dia final e eventual regra aplicável ao expediente. Outros países podem ter prazos e remédios diferentes; não exporte o prazo brasileiro como universal. Fase internacional, entrada nacional, publicação e concessão são atos distintos; PCT não concede uma patente mundial.
Prazo perdido: Regra 49.6 e arts. 22 a 24 da Portaria admitem requerimento de restabelecimento com a entrada nacional, prova de falta involuntária ou das precauções exigidas e retribuição. O limite é o primeiro a expirar entre dois meses da cessação do motivo impeditivo e doze meses da expiração do prazo regular. Apure fatos e documentação, sem promessa de deferimento ou conselho de esperar deliberadamente. Não o confunda com restauração de prioridade unionista, desarquivamento por falta de exame ou restauração por falta de anuidade, que têm regras próprias. A afirmação de que trinta meses são sempre fatais e sem qualquer remédio está incorreta.
Documentos e tradução: Portaria, arts. 9º e 10. Organize o conteúdo original e, quando existentes, emendas e modificações, em português. No ato de entrada deve haver ao menos o quadro reivindicatório ou o relatório descritivo completo traduzido, sob a consequência do art. 10, §1º; não prometa que tudo possa ficar para uma exigência futura. A complementação tem regras e prazos próprios; diligencie pelo pedido integral no prazo regular. Não imponha tradução juramentada/técnica certificada como requisito universal sem dispositivo. Verifique documentos de prioridade/cessão, declarações PCT, DAS e hipóteses de tradução simples, datas, assinaturas e titularidade conforme arts. 12 a 21. Não exija duplicatas ou relatórios como obrigatórios em todo caso se já transmitidos pela OMPI ou dispensáveis na situação concreta.
Representação: LPI, arts. 216 e 217, e Portaria, arts. 13 e 14. Domiciliado no exterior mantém procurador no País com poderes adequados, inclusive receber citações. Controle sessenta dias do primeiro ato para procuração, independentemente de exigência, e demais requisitos/regularização. Não imponha automaticamente legalização consular e firma reconhecida que a norma dispensa. Informe a língua e forma exigidas do instrumento.
Processamento: entrada e exame de admissibilidade não iniciam automaticamente exame técnico. Portaria, arts. 25 a 28: acompanhe numeração e RPI, requerimento antecipado quando cabível e exigências com prazos próprios. A página oficial anuncia transição de 2026 para o Módulo de Serviços de Patentes e manutenção temporária do peticionamento anterior; confirme canal e orientações efetivamente vigentes antes do ato, em vez de fixar uma interface antiga como única via. Requerimento de exame técnico: LPI, art. 33, e guia nacional, trinta e seis meses do depósito internacional, com a consequência e eventual desarquivamento legal. Exame aborda requisitos de patenteabilidade (arts. 8º e 9º) e matéria revelada; ISR/opinião favorável não garantem concessão. PPH e demais prioridades exigem modalidade, acordo e critérios atuais, sem promessa de prazo nem elegibilidade por qualquer patente estrangeira.
Emendas: distinga art. 19 e art. 34 na fase internacional de arts. 28/41 e Regras 52.1/78.1 na nacional e LPI, art. 32. Delimite momento, justificativa e matéria inicialmente revelada; não use Regra 19.4 como fundamento de emenda ou amplie o objeto. Modelo de utilidade depende dos requisitos do art. 9º e da natureza admitida; não é atalho automático de exame simplificado. Após decisão, confira concessão/retribuição e eventual recurso: arts. 38 e 212; não atribua genericamente julgamento recursal à CGIPI.
Anuidades: LPI, arts. 84 a 87, e guia nacional. Começam no início do terceiro ano, isto é, após vinte e quatro meses, com referência ao depósito internacional no PCT, e não somente após o terceiro aniversário ou a entrada nacional. Distinga os três meses iniciais, os seis subsequentes com acréscimo, anuidades já vencidas pagáveis em três meses da entrada e hipóteses de arquivamento/extinção/restauração. Use tabela vigente por natureza/situação, sem reaproveitar tarifa antiga.
Duração: art. 40, vinte anos para invenção e quinze para modelo de utilidade, desde o depósito pertinente. O parágrafo único foi declarado inconstitucional e revogado; não garanta mínimo atual de dez anos da concessão. Se houver patente antiga ou transição, verifique a decisão e modulação aplicáveis antes de calcular efeitos individuais. Art. 229-C foi revogado pela Lei 14.195/2021: não imponha anuência prévia geral da Anvisa como etapa vigente automática; examine regras técnicas atuais para a matéria farmacêutica sem inventar resolução conjunta ou resultado.

ETAPA 3 — CONSTRUÇÃO DA ESTRATÉGIA
Apresente <estrategia_patente>. Priorize prazo e documentos mínimos, possibilidade fundada de restabelecimento, representação, cadeia de titularidade e tradução. Faça matriz por país/natureza com prazo, etapa, custo, risco e responsável. Examine proteção e alcance das reivindicações com profissional técnico; se houver anterioridade, avalie emenda lícita e consequências sem prometer patente. Compare prioridade de exame e rito comum a partir de critérios atuais, sem prazo genérico de cinco a doze anos. Não confunda revisão de decisão com novo depósito capaz de recuperar automaticamente prioridade perdida.

ETAPA 4 — ELABORAÇÃO
Apresente <plano_fase_nacional> com quadro de identificação/datas/titularidade, memória dos prazos, índice documental e traduções, dados para requerimento, retribuições e calendário de exame/anuidades. Prepare minuta e provas do restabelecimento apenas se os fatos se enquadrarem, com causa/cessação, diligências e pedido próprios. Separe emendas, prioridade, cessão, procuração e eventual resposta à exigência. Numeração e pagamentos ausentes permanecem [VERIFICAR], não são preenchidos como realizados.

ETAPA 5 — FINALIZAÇÃO
Apresente <conferencia_final>. Confira número PCT versus WO, prioridade mais antiga/ausência, prazo regular e remédio cabível, titularidade e cessões, conteúdo mínimo no ato e complementação, tradução, procurador/poderes/prazo, canal atual, guias e taxas, RPI, exame em trinta e seis meses, anuidades e duração correta. Entregue plano, documentos a obter, calendário e fontes datadas. Distinga requerimento preparado, recebido, admitido, examinado e patente concedida; não afirme protocolo, restabelecimento, concessão ou garantia de prazo sem evidência.

## Dicas

• Trinta meses é o prazo regular brasileiro; restabelecimento da Regra 49.6 tem requisitos e limites próprios, sem deferimento automático.
• Art. 86 da LPI não fixa entrada PCT; art. 48 não fixa duração. Não garanta mínimo de dez anos da concessão.
• Exame técnico precisa de requerimento em trinta e seis meses do depósito internacional; anuidades começam no início do terceiro ano.
• Tradução e procuração têm conteúdo e prazos próprios; não trate toda documentação como adiável ou toda tradução como juramentada.
• Confira o canal de peticionamento e a transição de 2026. ISR, PPH e modelo de utilidade não garantem concessão ou rapidez; anuência geral da Anvisa do art. 229-C está revogada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
