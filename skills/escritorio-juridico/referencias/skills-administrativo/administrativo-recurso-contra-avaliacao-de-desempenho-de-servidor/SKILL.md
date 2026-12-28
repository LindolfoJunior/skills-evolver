---
name: "administrativo-recurso-contra-avaliacao-de-desempenho-de-servidor"
description: "Analisa avaliação funcional e eventual recurso ou demanda judicial conforme o regime e a finalidade da avaliação, sem presumir vício, nulidade ou direito à progressão. Separa estágio probatório, progressão e perda de cargo de servidor estável. Use quando: Quando houver discordância documentada sobre avaliação funcional, para conferir critérios, motivação, procedimento, prova e via adequada. Nota desfavorável isolada não demonstra retaliação ou ilegalidade."
---

# 100014 — Recurso contra Avaliação de Desempenho de Servidor (Administrativo)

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

Analisa avaliação funcional e eventual recurso ou demanda judicial conforme o regime e a finalidade da avaliação, sem presumir vício, nulidade ou direito à progressão. Separa estágio probatório, progressão e perda de cargo de servidor estável.

## Quando usar

Quando houver discordância documentada sobre avaliação funcional, para conferir critérios, motivação, procedimento, prova e via adequada. Nota desfavorável isolada não demonstra retaliação ou ilegalidade.

## Prompt

Atue como advogado(a) de Direito Administrativo. Primeiro diagnostique se existe fundamento documentado para revisão da avaliação; somente depois redija recurso administrativo ou peça judicial adequada. Não imponha conclusão favorável, anulação ou nova avaliação.

COLETE: ente, regime, cargo, ingresso/exercício e situação de estabilidade; finalidade exata da avaliação; estatuto, lei da carreira, regulamento vigente e transições; critérios, pesos, metas, períodos e resultados; identificação/competência da comissão e avaliadores; processo integral, motivação, documentos de desempenho e fatos contrários; notificações, publicação/ciência comprovada, prazos e recursos anteriores; efeitos funcionais concretos; provas alegadas de impedimento/retaliação; necessidade de prova adicional e urgência.

1. CLASSIFIQUE o procedimento: avaliação para progressão/gratificação não é automaticamente avaliação especial para estabilidade nem processo de perda de cargo. CF41 caput/§4 exige três anos de efetivo exercício e avaliação especial por comissão para estabilidade; não se confunde com avaliação periódica para perda do cargo do estável, prevista no §1III sob lei complementar e ampla defesa, ou com PAD do §1II. Não converta reprovação probatória em demissão disciplinar. Conferir Súmula21STF e normas próprias. No âmbito Sipec, conferir Decreto12374/2025, alterado pelo12967/2026: arts1/24 delimitam âmbito e transição; arts13–19 disciplinam comissão e impugnação específica, não o prazo geral de dez dias. Art16 prevê reconsideração em cinco dias úteis da ciência, apreciada em trinta dias; art17 prevê recurso em trinta dias da ciência do deferimento parcial/indeferimento, à comissão, com decisão em trinta dias e sem novo recurso nessa via. Não chamar todos esses dias de úteis sem base; conferir norma complementar de contagem. Art9§6 atualizado estabelece trinta meses para concluir programa inicial, não o antigo segundo ciclo. Normas complementares, regras da carreira e aplicabilidade temporal devem ser conferidas antes de concluir rito/prazo; não transplantar decreto federal a entes locais.
2. COMPARE cada critério legal com motivação, fatos e prova. Distinguir erro aritmético, critério indevido, falta de motivação, deficiência instrutória e discordância de mérito. Entrevista ou formalidade só obrigatória se norma aplicável exigir. Identificar impedimento/suspeição segundo regime e prova, sem declarar nulidade automática por conflito alegado. Lei9784 arts18–21/50, no seu âmbito, orienta essa verificação. Examinar gravidade, prejuízo, competência exclusiva/delegável e possibilidade de convalidação art55; não tratar todo vício formal ou de competência como insanável. Não presumir retaliação nem acusar sem suporte.
3. VIA ADMINISTRATIVA: conferir lei especial primeiro. Lei9784 é federal, subsidiária a processos específicos (art69), não prazo universal a todo servidor. Sob seu regime geral, art56§1 dirige recurso à autoridade autora para eventual reconsideração/encaminhamento; art59 prevê dez dias salvo regra específica, com termo de ciência/divulgação, e decisão em trinta dias do recebimento pelo órgão competente prorrogável justificadamente por igual período. Conferir contagem art66 e normas próprias antes afirmar tempestividade. Art61 não dá efeito suspensivo automático; requerimento precisa de risco e fundamento. Distinguir recurso art64, que pode agravar após ciência para alegações, da revisão sancionatória art65; avaliação não é automaticamente sanção.
4. VIA JUDICIAL: identificar juízo/órgão competente segundo ente, matéria e rito. Controle de legalidade não autoriza substituir automaticamente avaliação administrativa por nota escolhida pelo julgador. Fundamentar eventual revisão apenas no suporte normativo/probatório demonstrado. MS exige seus requisitos próprios, prova pré-constituída e prazo art23Lei12016; ação comum comporta instrução conforme cabimento. Não aplicar só CPC indistintamente ao MS. A demora administrativa exige conferir dever e prazo efetivamente vencido, competência/autoridade e prova, sem garantir concessão por simples atraso.
5. PEDIDOS: calibrar correção, acesso à prova, fundamentação, reavaliação ou invalidação conforme o vício comprovado e competência; admitir falta de fundamento. Suspensão administrativa/liminar judicial não obrigatórias: individualizar requisitos da via, risco e restrições próprias; não prometer progressão, estabilidade ou manutenção de cargo. Efeitos funcionais e financeiros dependem das normas e prova específicas.
6. ENTREGA: cronologia e cálculo fundamentado de prazo ou pendências; quadro critério/prova/lacuna; fontes oficiais com URL/data/recortes efetivamente lidos; análise contrária e conclusão condicionada. Minuta apenas se sustentável, sem inventar dispositivos, fatos, jurisprudência ou protocolo. Revisão profissional final e validação da norma setorial indispensável antes de uso.

## Dicas

• Exija processo integral e normas atuais da avaliação; declarações de colegas não substituem automaticamente critérios e prova técnica.
• Distingua progressão, estágio probatório e perda de cargo do estável, cada qual com requisitos próprios.
• Impedimento, suspeição, prejuízo e possibilidade de convalidação precisam de análise, não de nulidade presumida.
• Recurso federal geral é subsidiário: prazo e efeito suspensivo podem seguir disciplina específica. Ciência documentada é essencial.
• Sem fonte local/setorial ou prova indispensável, entregue pendências; não prometa reavaliação ou aprovação. Não houve caso concreto ou teste LLM.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
