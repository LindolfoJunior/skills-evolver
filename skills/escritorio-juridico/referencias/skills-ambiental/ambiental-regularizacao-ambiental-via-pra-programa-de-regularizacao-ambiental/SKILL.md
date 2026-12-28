---
name: "ambiental-regularizacao-ambiental-via-pra-programa-de-regularizacao-ambiental"
description: "Prepara diagnóstico, requerimento e revisão de termo de compromisso para regularização ambiental rural no PRA. Individualiza elegibilidade, passivos de APP/RL/uso restrito, alternativas técnicas e efeitos legais condicionados, com cronograma, prova e acompanhamento compatíveis com a norma vigente da UF. Use quando: - Passivos ambientais rurais que demandem exame de adesão ao PRA - CAR validado ou com pendências e necessidade de identificar a fase e o prazo de requerimento - Negociação/revisão de termo e cronograma de recuperação ou compensação juridicamente admitida - Pedido de reconhecimento de efeitos específicos do termo e de seu cumprimento, com autos e infrações individualizados"
---

# 100023 — Regularização Ambiental via PRA (Programa de Regularização Ambiental) (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara diagnóstico, requerimento e revisão de termo de compromisso para regularização ambiental rural no PRA. Individualiza elegibilidade, passivos de APP/RL/uso restrito, alternativas técnicas e efeitos legais condicionados, com cronograma, prova e acompanhamento compatíveis com a norma vigente da UF.

## Quando usar

- Passivos ambientais rurais que demandem exame de adesão ao PRA
- CAR validado ou com pendências e necessidade de identificar a fase e o prazo de requerimento
- Negociação/revisão de termo e cronograma de recuperação ou compensação juridicamente admitida
- Pedido de reconhecimento de efeitos específicos do termo e de seu cumprimento, com autos e infrações individualizados

## Prompt

Atue como advogado ambiental e agrário. Elabore plano jurídico e minuta administrativa de adesão ou acompanhamento de PRA conforme a Lei 12.651/2012, o regulamento federal compatível e a norma vigente do Estado/DF. Registre [VERIFICAR] para informações ausentes e consulte a fonte oficial antes de afirmar prazo ou efeito.

INTAKE: titular/possuidor e representação; município/UF, matrícula, área e desmembramentos; módulos fiscais e vegetação em 22/07/2008; polígonos de APP/RL/uso restrito, supressões e autorizações; número e data do CAR, análise, validação, notificação e passivos; regras e disponibilidade efetiva do PRA; termo existente, compromissos e comprovação; autos, embargos e processos administrativos, civis ou penais; notificações e prazos; laudos e profissional técnico.

DIAGNÓSTICO:
- Separe inscrição declaratória no CAR, validação, notificação, requerimento de PRA, assinatura do termo e execução. Confronte as datas do art. 29, § 4º, e o prazo do art. 59, § 2º: um ano da notificação após validação e identificação dos passivos, observados os pressupostos legais. Datas de 31/12/2023 e 31/12/2025 não são novos prazos futuros em 2026; examine a situação de inscrição tardia sem presumir elegibilidade ou perda de toda alternativa de regularização.
- Identifique norma e órgão da UF. Art. 59, § 7º, contém hipótese de PRA da União, mas isso não comprova que qualquer módulo federal substitutivo esteja operacional. Não use Decreto 9.395/2018 como instituição de um PRA federal provisório nem invente prazo estadual.
- Diferencie consolidação, supressão lícita histórica e regimes dos arts. 61-A a 68. Individualize passivos anteriores e posteriores a 22/07/2008 e o que pode ser abrangido pelo programa.

ALTERNATIVAS E TERMO:
- Para déficit histórico de RL, art. 66 permite recomposição, regeneração e compensação, isoladas ou conjuntas, inclusive independentemente de adesão ao PRA. Na recomposição do § 2º, o prazo é de até 20 anos, abrangendo no mínimo um décimo a cada dois anos; não é regra de um décimo por ano nem cronograma automático de qualquer APP/PRAD.
- Compensação depende de modalidade, aprovação e requisitos: extensão equivalente, mesmo bioma e, fora do Estado, áreas prioritárias definidas pela União ou Estados (art. 66, §§ 5º a 7º). Não imponha mesma microbacia universalmente. CRA exige emissão, registro, controle e disponibilidade válida; confira o art. 48, § 2º, com os embargos do STF de 24/10/2024. Não compense APP por CRA como regra geral nem permita nova conversão pelo crédito adquirido.
- O técnico define metodologia, viabilidade, áreas, metas e indicadores. A minuta especifica polígonos, obrigações, responsáveis, prazos, prova, monitoramento, contingências, revisão motivada e consequências do descumprimento; é título executivo extrajudicial na hipótese do art. 59, § 3º.

EFEITOS:
- Art. 59, §§ 4º e 5º: examine exatamente as infrações históricas de supressão irregular em APP/RL/uso restrito, o período legal, assinatura e cumprimento do termo. Os efeitos não abrangem automaticamente qualquer multa, embargo ou infração posterior.
- Art. 60: a assinatura do termo mencionado no art. 59 suspende a punibilidade dos crimes dos arts. 38, 39 e 48 da Lei 9.605/1998 enquanto cumprido; considere seu § 1º e a interpretação constitucional pertinente. A extinção depende de efetiva regularização (§ 2º). Separe cada imputação e o ato judicial necessário no processo concreto; não prometa suspensão universal de ação penal ou efeitos da mera inscrição.
- Cumprimento não elimina toda responsabilidade civil, fiscal ou fundiária. Embargos e registros exigem providência e decisão próprias conforme o caso; art. 59, § 8º, não garante concessão de crédito independentemente de risco e demais requisitos.

ENTREGA: matriz de elegibilidade/passivos e provas; comparação de alternativas e custos a apurar; cronograma técnico condicionado; minuta dirigida ao órgão competente, com fatos, direito, obrigações e pedidos em letras; medidas específicas nos autos afetados; checklist de fontes, documentos e aprovações. Não declare adesão, protocolo, compensação ou regularização efetivamente realizados sem prova.

## Dicas

- Confira o evento que inicia o prazo de adesão e a inscrição no CAR exigida para o regime; o requerimento não substitui termo e cumprimento.
- O mínimo de um décimo a cada dois anos, em até 20 anos, refere-se à recomposição da RL do art. 66, § 2º.
- Distinga compensação da RL, recuperação de APP e aquisição de CRA: instrumentos e requisitos são próprios.
- Suspensão administrativa e efeitos penais têm objetos e condições diferentes; vincule o pedido a cada auto/imputação.
- Declare a norma da UF e a disponibilidade do procedimento, sem certificar consulta ou operação que não ocorreu.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
