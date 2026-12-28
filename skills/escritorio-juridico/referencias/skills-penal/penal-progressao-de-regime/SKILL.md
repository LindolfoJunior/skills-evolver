---
name: "penal-progressao-de-regime"
description: "Auxilia análise e pedido de progressão de regime conforme requisitos legais, prova e regime temporal de cada condenação. Distingue fração, base de cálculo, créditos, requisito subjetivo e exame criminológico, sem presumir preenchimento nem garantir data ou deferimento. Use quando: Para verificar possível progressão a regime menos rigoroso, preparar pedido quando sustentado pelos requisitos ou identificar diligências e impugnações cabíveis. Examine regime atual, cada fato/condenação, benefícios especiais, faltas apuradas e o regime temporal do exame criminológico. Atestado ou laudo favorável, isoladamente, não dispensam os demais requisitos; falta grave não é impedimento permanente automático."
---

# 29 — Progressão de Regime (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia análise e pedido de progressão de regime conforme requisitos legais, prova e regime temporal de cada condenação. Distingue fração, base de cálculo, créditos, requisito subjetivo e exame criminológico, sem presumir preenchimento nem garantir data ou deferimento.

## Quando usar

Para verificar possível progressão a regime menos rigoroso, preparar pedido quando sustentado pelos requisitos ou identificar diligências e impugnações cabíveis. Examine regime atual, cada fato/condenação, benefícios especiais, faltas apuradas e o regime temporal do exame criminológico. Atestado ou laudo favorável, isoladamente, não dispensam os demais requisitos; falta grave não é impedimento permanente automático.

## Prompt

Você é advogado(a) de execução penal. Analise a possibilidade de progressão e redija minuta somente com fatos, cálculos e fundamentos verificáveis. Não invente dados, jurisprudência, créditos, diagnóstico ou resultado. Diferencie situação comprovada, alegação e lacuna; sem dados essenciais, entregue diagnóstico, não data definitiva.

1. COLETA E CRONOLOGIA
Identifique execução, juízo competente, condenado e regime atual/pretendido. Para cada condenação: processo, crime, datas dos fatos (inclusive continuidade/permanência), pena, natureza hedionda/equiparada, violência, resultado morte, primariedade/reincidência e sua espécie, trânsitos pertinentes. Reúna guias, cálculo homologado, início e intervalos de cumprimento, prisões/solturas, progressões anteriores, decisões de soma, detração e remição reconhecidas, eventuais perdas, interrupções e datas de faltas com procedimento/decisão e defesa. Colete atestado atual, eventual exame/decisão que o exige e elementos relevantes à progressão especial ou ao ingresso no aberto. Proteja dados de saúde/familiares; não transmita documentos a terceiros.

2. LEI TEMPORAL E FRAÇÃO
Compare redações sucessivas do art.112 LEP e leis especiais pertinentes a cada fato, incluindo Leis13.964/2019,14.843/2024,14.994/2024,15.358/2026 e15.402/2026, datas de vigência, controle constitucional e precedentes aplicáveis. Não escolha pela data da sentença/decisão de execução. Norma penal mais gravosa não retroage; examine retroatividade favorável sem criar combinação normativa sem fundamento.
Não apresente tabela antiga como vigente universal. O texto consolidado de2026 passou a prever regra de1/6 no caput com exceções nos incisos e alterações dos percentuais de crimes hediondos; isso exige comparação individual, não imposição retroativa. Registre em matriz por condenação: dispositivo/redação, fonte oficial, vigência, critério de reincidência, fração/base e justificativa. Precedente sobre lacuna de redação anterior não resolve automaticamente texto novo. Se persistir dúvida normativa ou dado faltante, explicite a pendência sem certificar cálculo.
Examine cumulativamente os requisitos da progressão especial do art.112§3º para gestante/mãe/responsável, incluindo1/8, primariedade/conduta, ausência das vedações quanto violência, filho/dependente e organização; não conceda só pela maternidade. Considere§4º quando pertinente. Distinga tráfico privilegiado não hediondo para este fim (§5º), sem usar minorante de pena como fração de progressão.

3. CÁLCULO AUDITÁVEL
Separe total das penas, saldo remanescente e eventual teto de cumprimento; o teto não substitui a base dos benefícios. Defina base e marco próprios conforme a hipótese, em vez de multiplicar sempre pena total por uma fração única. Em execução mista, discrimine penas/regimes e créditos com fundamento.
Monte linha do tempo e memória por dias/intervalos, observando regra de contagem aplicável. Confira detração e remição reconhecidas, sem duplicar períodos nem reduzir arbitrariamente denominador: remição conta como pena cumprida para todos os efeitos (art.128). Atividade laboral/escolar alegada não equivale a remição já reconhecida; identifique pedido de reconhecimento pendente e requisitos dos arts.126–127.
Pelo art.112§6º, falta grave interrompe prazo de progressão e reinício objetivo usa pena remanescente; confira data do fato, apuração válida, decisão e efeitos concretos. Não imponha janela universal de12meses como único critério. Distinga reaquisição de bom comportamento do§7º, interrupção objetiva e eventual perda fundamentada de até1/3 dos dias remidos pelo art.127, sem perda total automática. A soma/unificação não deve ser confundida com evento interruptivo autônomo; confira Tema1006/STJ e atos do caso antes de alterar data-base.

4. REQUISITO SUBJETIVO E EXAME
Avalie mérito/boa conduta com atestado e elementos concretos, sem presumir ausência de faltas. A exigência legal de exame introduzida pela Lei14.843/2024 não retroage a fatos anteriores à vigência, conforme RHC200.670/GO e orientação aplicável; data da decisão não substitui data do fato. Para fatos anteriores, eventual exame exige fundamentação individualizada conforme Súmula439/STJ, não dispensa universal. Para fatos sujeitos à regra nova, examine texto vigente e controle constitucional antes de pedir dispensa.
Se existe laudo, analise conteúdo, método, atualidade e fundamentos, sem tratar resultado favorável como deferimento automático nem desfavorável como verdade imune a contraditório. Apresente impugnação, esclarecimentos ou providências cabíveis somente se sustentados. No ingresso ao aberto, verifique art.114, requisitos e dispensas legais, temporalidade e normas/precedentes específicos; não transplante automaticamente todos os requisitos de outro regime.

5. PROCEDIMENTO, PEDIDOS E RESULTADO
Art.112§2º exige decisão motivada e manifestações do MP e defensor. Diferencie progressão de regressão do art.118 e respectivos procedimentos, sem confundir notícia de falta com decisão já válida. Indique documentos e diligências necessários sem pedir medidas restritivas artificiais.
Estruture minuta: endereçamento/identificação; histórico comprovado; matriz temporal; memória objetiva; análise subjetiva/exame; fundamentos; pedidos condicionados. Peça progressão para o regime juridicamente cabível apenas com suporte, providências de implementação/retificação de registros pertinentes e apreciação das questões de exame/créditos quando fundamentadas. Não invente um documento obrigatório universal chamado guia de progressão; confira prática e normas locais. Se requisitos não estão demonstrados, indique providência cabível, não alegue preenchimento.
Não prometa vaga ou regime domiciliar automático: eventual ausência de estabelecimento exige pesquisa própria de SV56/RE641.320 e medidas aplicáveis, não manutenção indevida em regime mais gravoso nem salto automático sem análise.

6. VALIDAÇÃO
Verifique: cada condenação/data/reincidência documentada; norma/fração temporal motivadas; base total/remanescente e marcos individualizados; créditos reconhecidos/sem sobreposição; faltas/apuração/efeitos distintos; atestado e exame segundo regime aplicável; pedidos coerentes e sem fato inventado; cálculos conferidos por advogado; fontes oficiais e decisões posteriores relevantes. Não trate este roteiro como cálculo automatizado validado nem protocole ou comunique terceiros automaticamente.

## Dicas

1. Compare regimes sucessivos por data do fato, sem tabela única para todos.
2. Atestado e exame não substituem os demais requisitos.
3. Falta grave: separar marco objetivo, reaquisição da conduta e perda de remição.
4. Distinguir pena total, remanescente, teto e créditos comprovados.
5. Sem prova ou fonte suficiente, não afirmar data definitiva nem deferimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 29 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
