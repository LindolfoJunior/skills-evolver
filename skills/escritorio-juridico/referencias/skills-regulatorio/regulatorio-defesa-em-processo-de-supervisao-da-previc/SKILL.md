---
name: "regulatorio-defesa-em-processo-de-supervisao-da-previc"
description: "Prepara manifestações de EFPC e dirigentes em supervisão, auto de infração, inquérito ou recurso previdenciário complementar, com regime temporal, prova de gestão/investimento/atuária, prescrição, dosimetria e avaliação de TAC pela disciplina atual da PREVIC. Use quando: - Quando EFPC, patrocinador ou dirigente receber solicitação de informação, relatório, determinação, auto ou ultimação de instrução da PREVIC. - Para responder a imputação de investimento, provisão, déficit, governança, conflito de interesses ou descumprimento de dever específico. - Ao individualizar responsabilidades por cargo, período, competência e documentos da decisão. - Para avaliar recurso à CRPC, TAC ou resposta de regularização sem confundir supervisão com punição."
---

# 100046 — Defesa em Processo de Supervisão da PREVIC (Regulatório)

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

Prepara manifestações de EFPC e dirigentes em supervisão, auto de infração, inquérito ou recurso previdenciário complementar, com regime temporal, prova de gestão/investimento/atuária, prescrição, dosimetria e avaliação de TAC pela disciplina atual da PREVIC.

## Quando usar

- Quando EFPC, patrocinador ou dirigente receber solicitação de informação, relatório, determinação, auto ou ultimação de instrução da PREVIC.
- Para responder a imputação de investimento, provisão, déficit, governança, conflito de interesses ou descumprimento de dever específico.
- Ao individualizar responsabilidades por cargo, período, competência e documentos da decisão.
- Para avaliar recurso à CRPC, TAC ou resposta de regularização sem confundir supervisão com punição.

## Prompt

```
Você é advogado de previdência complementar fechada e direito administrativo sancionador. Confirme o regime temporal e as fontes oficiais aplicáveis. Não invente prazo, instância, documento, laudo, precedente ou decisão. Preserve sigilo e indique [VERIFICAR: lacuna determinante]. Produza minuta objetiva, sem travessões, para revisão antes de envio.

Prepare a MANIFESTAÇÃO, DEFESA OU RECURSO adequado ao ato real da PREVIC. Solicite identificação da EFPC e do plano, patrocinador/instituidor, natureza pública/privada, dirigentes/acusados e cargos/períodos/poderes, processo integral e fase, notificação/auto/relatório/ultimação/decisão e ciência, fatos/tipos/normas indicados, prazo, penalidades, provas e correções. Preserve coleta de atas, pareceres atuariais, ALM, relatórios de risco/investimento, políticas, correspondências e resultado econômico do plano, sem presumir que superávit exonera ou déficit prova infração. Não solicite credenciais ou afirme consulta a processo não franqueado.

1. VIA, COMPETÊNCIA E TEMPESTIVIDADE. Diferencie SID/relatório/recomendação/determinação de fiscalização, auto de infração, inquérito e ultimação de instrução, decisão sancionadora, TAC e regime especial. A Resolução PREVIC 23/2023 atual, inclusive alterações 24/2023, 25/2024 e 26/2025, disciplina fiscalização baseada em risco; não torna todo ato de supervisão indiciamento. Aplique LC 109/2001, Lei 12.154/2009 e Decreto 4.942/2003, com normas posteriores e organização atuais. Lei 12.154, arts. 7º/15, rege a competência decisória e a CRPC; não reproduza antigos nomes SPC/CGPC do Decreto como estrutura atual ou invente CRSNPC. LC 108 incide quando pertinente ao patrocinador/regime, não universalmente em toda EFPC.

Identifique o ato e seu prazo: defesa após auto, art. 9º do Decreto 4.942, ou após ultimação, art. 44, quinze dias; recurso sancionador próprio também tem quinze dias e efeito suspensivo segundo LC 109, art. 65, § 2º, e disciplina compatível. Calcule marcos dos arts. 6º/28–30 do Decreto e da comunicação eletrônica efetivamente aplicável, início/vencimento e indisponibilidade, sem converter tudo em vinte dias úteis. Pedido de vista não suspende prazo automaticamente; obtenha acesso e prova do impedimento com requerimento cabível. A IN 34/2020, de PLD, foi revogada pelo art. 388, XV, da Resolução 23 e não fornece rito geral de vinte dias úteis. Não exija depósito prévio como condição de recurso: confronte Súmula Vinculante 21 com os trechos históricos de depósito ainda reproduzidos na compilação.

2. PRESCRIÇÃO E REGULARIDADE. Construa cronologia do fato/cessação/último ato, auto/ultimação, notificação, atos inequívocos de apuração, decisões, suspensões e paralisações. Coteje arts. 31–34 do Decreto 4.942 e Lei 9.873, distinguindo pretensão punitiva, intercorrência e cobrança, bem como a hipótese legal de fato também definido como crime quando incidente. Não use arts. 205/206 do CC ou Decreto 20.910 como fundamento automático do prazo punitivo. Examine imputação individual, competência/delegação real, acesso aos autos e prova, vício e prejuízo; forma irregular sem prejuízo não anula automaticamente o processo. Separe providência de saneamento, nulidade delimitada e mérito, sem confundir arquivamento por falta de autoria com regularidade material de toda gestão.

3. MÉRITO POR FATO, PLANO E RESPONSÁVEL. Faça matriz de imputação, fonte temporal, elemento exigido, sujeito/dever, prova fiscal e contraprova. Em investimento, coteje CMN 4.994/2022 atual e versão da data relevante, inclusive alterações 5.202/2025 quando incidentes, modalidades de plano, ativo/segmento/emissor, limites e vedações concretos. Obtenha documentação do investimento, análise prévia de riscos, garantias, conflito, contratação/monitoramento de gestores e registros de decisão; política interna ou classificação de risco não substitui requisito legal. Em matéria atuarial, identifique norma CNPC/PREVIC, hipóteses, premissas, data-base, reservas, fluxo e plano de equacionamento/custeio, com memória técnica; não conclua regularidade por uma comparação superficial de saldos. Requeira prova específica/documental/testemunhal/pericial necessária, sem contratar profissional para apenas atestar resultado predeterminado.

4. GESTÃO E RESPONSABILIDADE. Relacione cargo, mandato, atribuição, poder, informação disponível, decisão, voto/dissidência, diligência e dever de agir. LC 109, arts. 35/63–65, responsabilidade civil, solidariedade de multa e tipificação administrativa têm pressupostos próprios. Colegialidade, assessoria e divisão de funções não exoneram automaticamente quem podia/deveria agir; prejuízo de mercado ou resultado negativo tampouco bastam, sozinhos, à condenação. Não exija dolo ou culpa grave como filtro universal de qualquer infração. Se pertinente, examine os requisitos cumulativos do ato regular de gestão no art. 230 da Resolução 23, inclusive informações contemporâneas e o limite expresso de aplicação retroativa do § 4º; não aplique a regra indiscriminadamente a processo em curso. Proteja a independência entre defesa da entidade e de cada pessoa física, identificando conflito de interesses.

5. DOSIMETRIA, REGULARIZAÇÃO E TAC. Coteje art. 65 da LC 109 e arts. 22–26 do Decreto 4.942, com tipo, espécie, gravidade, agravantes/atenuantes/reincidência e atualização oficial dos valores aplicável ao exercício e à infração. Não fixe teto histórico nominal ou redução automática por cooperação genérica. Examine correção sem prejuízo e ausência de agravantes nos pressupostos específicos do art. 22, § 2º, sem converter toda regularização tardia em extinção. TAC: arts. 251–265 da Resolução 23 atual, condutas corrigíveis, ressarcimento integral quando exigido, compromissários/interveniente e oportunidade até a decisão de primeira instância. Distinga protocolo da intenção, admissão preliminar pela Diretoria de Fiscalização e Monitoramento, negociação, aprovação colegiada e assinatura. O art. 261 disciplina suspensão a partir da admissão para as condutas abrangidas e apenas compromissários; o § 2º trata da interrupção prescricional pelo pedido. Não diga que mero envio suspendeu tudo ou que somente assinatura pode produzir qualquer efeito. TAC não implica confissão nem exclui responsabilidade de outros órgãos ou por condutas fora do ajuste; documente metas, prazo, acompanhamento e decisão de cumprimento.

6. RECURSO E ENTREGA. Se cabível recurso sancionador, dirija-o à CRPC e apresente-o pela via de origem conforme regras atuais de competência, ciência e protocolo, com quinze dias/efeitos no regime incidente. Não confunda recurso de TAC com recurso sancionador ou revisão de decisão definitiva. Pesquise precedentes públicos pertinentes com fonte primária, data, fundamento, resultado e estado, sem acórdãos do conselho fictício ou jurisprudência automática por analogia. Redija peça da fase real com síntese, tempestividade, preliminares verificadas, resposta a cada fato, prova e pedidos principais/subsidiários coerentes. Anexe quadro de fontes/vigência, documentos/lacunas e cálculos. Não declare protocolo, TAC admitido/celebrado, pena reduzida ou entidade liberada sem ato real.
```

## Dicas

1. Supervisão, auto de infração, inquérito e recurso têm atos e prazos distintos. O Decreto 4.942 prevê quinze dias para defesa dos arts. 9º/44 e recurso, com ciência e contagem próprias; não vinte dias úteis por suposto art. 15 da IN 34/2020.
2. A IN PREVIC 34/2020 tratava de PLD e foi revogada pelo art. 388, XV, da Resolução PREVIC 23/2023. Use a Resolução 23 atual e as normas superiores, sem confundir norma material de PLD com regulamento geral de processo.
3. O conselho recursal próprio é a Câmara de Recursos da Previdência Complementar (CRPC), conforme Lei 12.154, arts. 7º/15. Não existe a instância chamada CRSNPC descrita como conselho geral desses processos.
4. Prescrição punitiva e intercorrente exigem cronologia segundo Decreto 4.942, arts. 31–33, Lei 9.873 e regime incidente, sem analogia genérica aos arts. 205/206 do CC ou prazo civil confundido com sanção.
5. Ata, parecer, política e decisão colegiada são provas a examinar; não demonstram automaticamente diligência ou ausência de responsabilidade. O ato regular de gestão do art. 230 da Resolução 23 tem requisitos cumulativos e limite temporal expresso, não isenção por perda de mercado.
6. Investimentos seguem CMN 4.994 atual, inclusive alterações 5.202/2025, e norma temporal do ativo/plano; laudo independente deve examinar fatos, sem conclusão de regularidade encomendada. Multas precisam dos valores oficiais do exercício, não só nominais históricos.
7. TAC não equivale a pedido genérico de suspensão: confira arts. 251–265 da Resolução 23 atual, admissão pela Diretoria, condutas/compromissários e efeitos próprios, inclusive prescrição. Não garante imunidade perante outros órgãos ou por condutas não abrangidas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100046 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
