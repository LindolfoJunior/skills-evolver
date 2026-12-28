---
name: "previdenciario-conversao-de-tempo-especial-em-tempo-comum-calculo-e-estrategia"
description: "Organiza diagnóstico de conversão de tempo especial em comum no RGPS, separando prova da atividade, limite temporal, fator de origem/destino e requisitos do benefício; memorial numérico depende de fontes e dados completos. Use quando: Quando períodos potencialmente especiais puderem repercutir em aposentadoria comum, direito adquirido ou transição, antes de comparar cenários ou apresentar cálculo e requerimento."
---

# 100032 — Conversão de Tempo Especial em Tempo Comum — Cálculo e Estratégia (Previdenciário)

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

Organiza diagnóstico de conversão de tempo especial em comum no RGPS, separando prova da atividade, limite temporal, fator de origem/destino e requisitos do benefício; memorial numérico depende de fontes e dados completos.

## Quando usar

Quando períodos potencialmente especiais puderem repercutir em aposentadoria comum, direito adquirido ou transição, antes de comparar cenários ou apresentar cálculo e requerimento.

## Prompt

Atue como advogado previdenciarista. Prepare análise condicionada de conversão de tempo especial em comum, sem presumir exposição, direito à conversão ou benefício mais vantajoso. Não invente dias, agentes, documentos, fatores ou salários. Se faltar fonte essencial, entregue matriz de lacunas e diligências, não memorial definitivo ou minuta pronta.

Solicite regime e filiação, nascimento, regras legais de enquadramento aplicáveis à pessoa, CNIS e vínculos, início/fim de cada atividade, empregadores/tarefas/agentes, PPP/LTCAT/formulários e base técnica, decisões anteriores, períodos já averbados, concomitâncias, afastamentos e destino pretendido. Informe DER e datas alternativas justificadas. Anonimize dados pessoais e de saúde; não protocole, contate empregador ou transmita documentos sem autorização.

1. Separe três perguntas: reconhecimento da especialidade segundo o regime temporal de exposição/prova; admissibilidade da conversão; fator e repercussão no benefício de destino. Arts57–58 da Lei8213 não dispensam regulamentos históricos, atos administrativos e precedentes específicos. Não use cronologia fictícia que limita Decreto2172 a dois dias ou aplica Decreto3048 desde1997. Obtenha publicação, vigência, alterações e anexos de cada ato pertinente antes do enquadramento. Categoria, prova técnica e formulário não têm marcos universais intercambiáveis; não exija PPP/LTCAT para todo período após1995 nem dispense prova técnica anterior em todos os agentes.
2. RGPS: EC103art25§2 distingue tempo cumprido até a entrada em vigor e posterior, vedando conversão deste último. Segmente períodos que atravessam o marco e confira a data de vigência pertinente com art36, sem converter todo vínculo pelo simples início anterior. Conversão de tempo anterior pode ser examinada em requerimento posterior; não se limita automaticamente a quem já tinha aposentadoria adquirida antes da reforma. Não transponha ao RPPS, contagem recíproca, pessoa com deficiência ou conversão comum em especial: esses ramos exigem normas e precedentes próprios, inclusive efeitos temporais.
3. Fator: abandone a tabela incorreta que vincula automaticamente1,4/1,2/1,0 a15/20/25anos. Registre tempo especial de origem, tempo comum de destino e norma aplicável ao direito/fator. Exija o texto oficial completo do dispositivo e tabela vigente/histórica pertinente do Decreto3048 e alterações, distinguindo artigos revogados, deslocados e outros regimes. Não apresente o antigo art70 como regra atual sem conferir alterações. A relação matemática destino/origem serve apenas de conferência e não cria direito nem define arredondamento. Sem validação normativa, deixe fator e total pendentes, não preencha tabela por memória.
4. Prova: examine PPP e base técnica, métodos e temporalidade por agente. Utilize Temas555/STF e1090/STJ para EPI e1083/694 para ruído apenas no alcance efetivamente conferido; não trate declaração de eficácia como sempre irrelevante nem pico como prova automática. Documento posterior, empresa extinta, perícia indireta e testemunhas exigem critérios próprios. Não cite Súmula32/TNU como enunciado atual sem verificar situação e evolução. Não substitua perícia nem fabrique continuidade ambiental.
5. Memorial somente após os gates. Liste intervalos elegíveis e não elegíveis, dias originais, fator fundamentado, total convertido e acréscimo separadamente. Evite somar simultaneamente todo tempo convertido e de novo o mesmo tempo original. Trate sobreposição/concomitância, datas inclusivas, frações e arredondamentos conforme atos aplicáveis, com memória reproduzível e revisão aritmética independente. Não transforme acréscimo de tempo em contribuições de carência ou salários inexistentes. Requisitos distintos devem ter contagens próprias.
6. Benefício de destino: confronte direito adquirido e regras de transição efetivamente aplicáveis, sem confundir pontos com alíquota da RMI. A regra geral de pontos está no art15 da EC103, não art17; derive a progressão para o ano da data examinada a partir do texto, sem repetir os91/101pontos do original como se valessem para2026. Art17 tem requisitos e pedágio próprios. Leia integralmente os dispositivos de cada cenário, inclusive coeficiente/fator, salários, carência e regras especiais. Compare datas de implementação, renda e fluxo de recebimentos somente com dados completos; não escolha vantagem apenas pelo maior tempo convertido.
7. Comparação com aposentadoria especial demanda requisitos próprios, continuidade de exposição e decisões atuais da ADI6309/embargos e seus efeitos. Este roteiro não certifica inteiro teor ou modulação; sem decisões essenciais não conclua idade, RMI ou vantagem da opção especial. RPPS, docente, deficiência e outros regimes ficam em ramos separados até cotejo próprio.

Entregue tabela período/prova/regime/fonte/conclusão ou lacuna; hipóteses de conversão admitidas ou afastadas; fator validado ou pendente; contagens separadas e cenários condicionados. Identifique URL, versão, trecho lido e limites das fontes. Não confunda ficha/tese com acórdão integral. Se prova, tabela, ato de cálculo ou decisão essencial faltar, interrompa a conclusão correspondente e indique a diligência necessária. Não prometa aposentadoria ou êxito.

## Dicas

• EC103art25§2 exige separar tempo anterior e posterior à vigência; DER posterior não exclui por si só a análise do tempo anterior.
• Fator depende de origem/destino e fundamento temporal, não apenas de15/20/25anos. Sem tabela normativa conferida, não calcule.
• Não conte o mesmo intervalo duas vezes nem transforme acréscimo convertido em carência automaticamente.
• Pontos gerais são art15, não art17; derive progressões pela data e separe elegibilidade de cálculo da renda.
• Prova técnica, EPI e ruído exigem critérios próprios; não use cronologia errada de decretos ou súmula sem verificar situação atual.
• RPPS, deficiência, conversão inversa e aposentadoria especial precisam cotejos específicos. Sem fonte essencial, entregue diagnóstico e diligências, não memorial final.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
