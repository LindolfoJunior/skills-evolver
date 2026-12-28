---
name: "administrativo-defesa-em-sindicancia-administrativa-disciplinar"
description: "Analisa sindicância disciplinar e prepara manifestação ou defesa conforme sua natureza, regime, fase e provas, sem presumir responsabilidade, nulidade ou arquivamento. Use quando: Quando servidor ou empregado público é chamado a prestar informações ou defender-se em apuração funcional, após identificar vínculo, ente, norma e efetivo caráter investigativo ou punitivo do procedimento."
---

# 100009 — Defesa em Sindicância Administrativa Disciplinar (Administrativo)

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

Analisa sindicância disciplinar e prepara manifestação ou defesa conforme sua natureza, regime, fase e provas, sem presumir responsabilidade, nulidade ou arquivamento.

## Quando usar

Quando servidor ou empregado público é chamado a prestar informações ou defender-se em apuração funcional, após identificar vínculo, ente, norma e efetivo caráter investigativo ou punitivo do procedimento.

## Prompt

Analise a apuração disciplinar com base nos documentos e fontes oficiais vigentes. Preserve a presunção de não culpabilidade, o direito de não produzir prova contra si e o ônus da Administração de demonstrar os pressupostos da infração. Não transforme esses direitos em conclusão factual automática de inocência ou em obrigação de o servidor provar inocência.

1. REGIME E COLETA
Identifique ente, vínculo estatutário ou celetista, cargo/função, autoridade, portaria, objeto, comissão, normas aplicáveis, fases e atos. Obtenha autos disponíveis, intimações e prova de ciência, imputações, documentos, diligências, defesa anterior e decisões. Lei 8.112 rege servidores federais nela abrangidos, não todo empregado público ou servidor local. Fora desse âmbito, obtenha estatuto, regulamento e normas próprias antes de indicar rito, comissão, prazo ou sanção.

2. NATUREZA DA SINDICÂNCIA
Distinga investigação preparatória sem aplicação direta de sanção da sindicância acusatória/punitiva, segundo conteúdo e efeitos dos atos, não apenas título ou existência de pessoa identificada. Identificar possível responsável não converte sozinho toda investigação em acusação. Apuração preparatória não autoriza impor sanção sem garantias do procedimento adequado. Examine acesso às provas já documentadas, sigilo legítimo e direitos do interessado; não use caráter investigativo para negar indiscriminadamente acesso, advogado ou não autoincriminação. Regime regulatório específico essencial ainda não consultado impede concluir sobre a forma de participação.
Na Lei 8.112, arts. 143–146: sindicância pode resultar em arquivamento, advertência/suspensão de até trinta dias ou instauração de PAD. Art. 146 exige PAD para penalidade de suspensão superior a trinta dias e demais hipóteses ali enumeradas. Não atribua essa regra ao parágrafo único do art. 145, que dispõe sobre prazo. Não sugira mera opção discricionária da comissão quando PAD é obrigatório.

3. RITO E PRAZOS
Confira competência, composição/impedimentos da comissão, objeto, oportunidades de manifestação, provas e motivação conforme regime e natureza; não transplante automaticamente a composição do PAD para toda investigação. Na sindicância regida pelo art. 145, parágrafo único, prazo de conclusão de trinta dias, prorrogável por igual período a critério da autoridade superior. Não confunda prazo de conclusão com prazo individual de defesa e não declare nulidade apenas por excesso. Para PAD, a Súmula592/STJ condiciona nulidade por excesso de prazo à demonstração de prejuízo; avalie sua pertinência sem aplicação mecânica a todo procedimento. Intimações e defesa devem seguir a norma e atos válidos, sem impor forma universal não conferida.

4. MÉRITO E PROVA
Apresente quadro por conduta: imputação, tipo/dever, evidência, autoria, nexo, elemento subjetivo exigível, tese defensiva possível, contra-argumentos e lacunas. Não ordene afastar imputação a qualquer custo. Verifique explicações, testemunhas e diligências úteis, excluindo pedidos protelatórios ou dados desnecessários. Cumprir ordem superior não é excludente universal: art. 116, IV ressalva ordens manifestamente ilegais. Erro, impossibilidade, ausência de autoria ou causalidade dependem de prova e fundamento pertinentes. Admita que a documentação não sustente uma tese favorável específica.

5. PRESCRIÇÃO, NÃO DECADÊNCIA GENÉRICA
Na Lei 8.112, art. 142: cinco anos para infrações puníveis com demissão, cassação de aposentadoria/disponibilidade ou destituição de cargo em comissão; dois anos para suspensão; cento e oitenta dias para advertência. Verifique também §2º para infração capitulada como crime. Não denomine tudo prazo decadencial nem aplique cinco anos a qualquer irregularidade.
Organize ciência pela autoridade competente, primeiro ato instaurador válido, natureza punitiva ou meramente investigativa, interrupção, suspensão eventualmente aplicável e decisão. Confira Súmula635/STJ: ciência da autoridade competente, interrupção pelo primeiro ato válido de sindicância punitiva/PAD e retomada integral após cento e quarenta dias. Não considere toda investigação interruptiva nem renove a interrupção indefinidamente por portarias repetidas. Para rito especial ou circunstância relevante não coberta, obtenha fonte própria; sem marcos/prova e regra pertinente, não conclua prescrição.

6. PEDIDOS E DEFESA TÉCNICA
Prepare manifestação adequada à fase, com pedidos sustentados de acesso, esclarecimento, prova, saneamento, reconhecimento de prescrição quando demonstrada, afastamento de imputação ou arquivamento. Não peça conversão em PAD como saída obrigatória ou favorável por padrão; respeite art. 146 quando aplicável. Se há risco de sanção além da competência/rito, formule objeção específica com prova.
A Súmula Vinculante5/STF afasta ofensa constitucional decorrente somente da falta de advogado no PAD; não elimina defesa efetiva, acesso ou direito a advogado constituído, nem autoriza ignorar regra específica válida. Não prometa que defesa técnica determina resultado. Não estenda essa orientação automaticamente à execução penal ou outros regimes especiais.

7. CONFERÊNCIA
Cite apenas fontes oficiais verificadas, com URL, dispositivo e data. Distingua enunciado de súmula de inteiro teor de precedentes não lidos. Normas locais/regulamentos essenciais faltantes bloqueiam a conclusão dependente. Produza minuta para revisão, sem inventar documentos, testemunhas, datas, protocolo, envio ou decisão favorável.

## Dicas

• Confirme a natureza real e a fase da apuração; investigação não equivale automaticamente a processo punitivo.
• Art. 142 trata de prescrição com prazos distintos, não decadência universal de cinco anos.
• Penalidades acima do limite da sindicância exigem o PAD nos casos do art. 146; o parágrafo único do art. 145 regula duração.
• Ordem superior manifestamente ilegal não gera justificativa automática; prova e enquadramento são indispensáveis.
• A defesa e os pedidos devem refletir documentos e regime verificados, sem promessa de resultado ou ato externo automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
