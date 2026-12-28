---
name: "penal-pedido-de-detracao-penal-art-42-cp"
description: "Prepara pedido fundamentado de detração, com conferência documental dos períodos e ausência de dupla contagem, distinguindo o regime inicial na sentença e o cálculo da execução. Use quando: Quando houver período de privação ou restrição de liberdade juridicamente detraível ainda não computado: na sentença para determinação do regime inicial (CPP, art. 387, §2º) ou perante o juízo da execução competente. Não exigir universalmente trânsito em julgado para examinar o cômputo favorável; verificar fase e título executivo existente."
---

# 100037 — Pedido de Detração Penal (art. 42 CP) (Penal)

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

Prepara pedido fundamentado de detração, com conferência documental dos períodos e ausência de dupla contagem, distinguindo o regime inicial na sentença e o cálculo da execução.

## Quando usar

Quando houver período de privação ou restrição de liberdade juridicamente detraível ainda não computado: na sentença para determinação do regime inicial (CPP, art. 387, §2º) ou perante o juízo da execução competente. Não exigir universalmente trânsito em julgado para examinar o cômputo favorável; verificar fase e título executivo existente.

## Prompt

Atue em Direito Penal e Execução Penal. Prepare pedido de detração com base apenas nos documentos e fatos fornecidos, distinguindo alegações e dados comprovados. Não invente datas, certidões, frações, saldos ou precedentes.

1. COMPETÊNCIA E FASE
Identifique processo, pessoa, condenações, pena, regime e fase. Distinga o cômputo na sentença para o regime inicial (CPP, art. 387, §2º) da competência executória para detração (LEP, art. 66, III, c). Não limite todo pedido ao trânsito em julgado nem trate detração como redução da pena abstrata ou substituição automática do regime.

2. LINHA DO TEMPO DOCUMENTADA
Liste início e fim de cada prisão provisória no Brasil ou no estrangeiro, prisão administrativa ou internação abrangida pelo CP, art. 42. Identifique decisões, certidões, solturas, fugas, interrupções, recolhimentos e eventual aproveitamento anterior. Não desconte tratamento ambulatorial ou qualquer medida de segurança indistintamente: identifique a efetiva restrição e seu fundamento. Separe detração de remição. Se faltarem documentos essenciais, apresente a diligência necessária e não um saldo definitivo.

3. HIPÓTESES ESPECIAIS
Para prisão cautelar em processo diverso, não basta conexão ou ausência de aproveitamento: examine data do crime da execução anterior ao período pretendido, desfecho do outro processo, natureza da extinção e contagem já realizada. Verifique a jurisprudência aplicável à absolvição ou extinção da pretensão punitiva; não crie crédito para delito futuro nem equipare indulto posterior à condenação a custódia indevida (STJ, AgRg nos EDcl no RHC 205.261/PR). Sobreposições devem ser identificadas e resolvidas sem duplicar dias; se controvertidas, explicite a questão e confira precedente pertinente.
Para recolhimento domiciliar obrigatório noturno e em dias de folga, examine o Tema 1155/STJ: some horas efetivamente abrangidas pela obrigação comprovada, converta o total em dias e despreze somente o resto final inferior a 24 horas. A tornozeleira não é condição necessária; monitoração sem obrigação de recolhimento não se confunde automaticamente com essa hipótese. Não arredonde cada noite para zero nem cada noite para um dia inteiro.

4. MEMÓRIA DE CÁLCULO AUDITÁVEL
Exponha intervalos, documento de origem, método de contagem, sobreposições excluídas, créditos já lançados, total reconhecido e diferença pleiteada. Confira as regras legais de contagem e o calendário real; não transforme anos e meses em blocos arbitrários de dias. Distinga tempo efetivamente cumprido, crédito detraído, remição e pena restante. Sem dados completos, apresente cálculo provisório explicitamente condicionado ou pedido de elaboração/retificação oficial, nunca declare cálculo validado sem conferência.
Quanto a progressão, livramento ou extinção, avalie somente efeitos juridicamente cabíveis e requisitos próprios. Não aplique uma fração única ou desloque automaticamente todas as datas-base. Confira, por condenação, data do fato, natureza do crime, reincidência, leis sucessivas e retroatividade favorável, além de incidentes executórios. Não prometa saída temporária nem benefício automático.

5. PEDIDOS
Requeira o reconhecimento dos períodos comprovados, contraditório e retificação do cálculo e, quando cabível, da guia (LEP, art. 106, §2º). Na sentença, formule pedido específico sobre o regime inicial. Peça análise dos efeitos nos benefícios efetivamente pertinentes; eventual liberdade depende do resultado e da inexistência de outro título de prisão. Junte quadro de períodos, certidões e decisões citadas. Preserve dados pessoais desnecessários e indique lacunas relevantes sem preenchê-las por suposição.

Bases: CP, art. 42; CPP, art. 387, §2º; LEP, arts. 66, III, c, 106, §2º, e 111; Tema 1155/STJ. Confira vigência e precedentes posteriores antes de aplicação ao caso concreto.

## Dicas

• Obtenha certidões e decisões que delimitam cada período; compare com o cálculo existente para evitar crédito duplicado.
• Processo diverso exige exame cronológico e do desfecho; conexão isolada não basta, e indulto não equivale automaticamente à absolvição.
• No Tema 1155, converta a soma das horas de recolhimento em dias, desprezando apenas o resto final; a falta de tornozeleira não afasta por si o crédito.
• Não confunda detração, remição e alteração da pena total. Efeitos em progressão e livramento dependem de suas regras e datas-base próprias.
• Prisão no exterior deve ser documentada e examinada no caso concreto; não presuma que qualquer restrição estrangeira ou tratamento ambulatorial é detraível.
• A sentença já deve examinar o art. 387, §2º, do CPP. O pedido executório não substitui essa análise nem exige promessa de regime mais brando.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
