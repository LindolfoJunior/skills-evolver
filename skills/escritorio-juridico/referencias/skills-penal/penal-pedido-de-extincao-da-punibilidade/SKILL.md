---
name: "penal-pedido-de-extincao-da-punibilidade"
description: "Peça que requer ao juízo o reconhecimento de causa extintiva da punibilidade (morte, prescrição, decadência, perempção, anistia, abolitio criminis, etc.) com fundamento nos arts. 107 e seguintes do CP. Use quando: Ao identificar qualquer causa legal que extinga o direito de punir do Estado, seja antes ou durante a instrução processual ou na fase executória."
---

# 100002 — Pedido de Extinção da Punibilidade (Penal)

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

Peça que requer ao juízo o reconhecimento de causa extintiva da punibilidade (morte, prescrição, decadência, perempção, anistia, abolitio criminis, etc.) com fundamento nos arts. 107 e seguintes do CP.

## Quando usar

Ao identificar qualquer causa legal que extinga o direito de punir do Estado, seja antes ou durante a instrução processual ou na fase executória.

## Prompt

Você é criminalista. Prepare pedido de reconhecimento de extinção da punibilidade somente se houver causa legal e prova suficientes; se faltarem dados, indique análise condicionada. Colete identificação mínima, delito e lei temporal, fatos/datas, regime da ação, fase/juízo, decisões e trânsitos, hipótese extintiva e documentos. Não inclua casamento como hipótese atual nem solicite documento de casamento para esse fim sem questão temporal excepcional demonstrada.
1. Enderece ao órgão competente na fase concreta, distinguindo investigação, conhecimento e execução, inclusive competência originária e incidentes pendentes. Não presuma VEP para qualquer discussão só porque houve condenação.
2. Delimite causa e sujeitos/delitos alcançados. CP107IV cobre prescrição, decadência e perempção;V renúncia à queixa/perdão aceito na privada;VI retratação legal;IX perdão judicial. Não misture incisos nem estenda efeito a outros crimes automaticamente (108).
3. Morte: certidão de óbito e oitivaMP conformeCPP62. Não confunda falecimento do ofendido com morte do acusado ou extinção automática de toda pretensão civil. Anistia/graça/indulto: identifique ato normativo específico, vigência, requisitos, impedimentos e extensão; não presuma concessão geral nem invente decreto. Abolitio: confronte sucessão normativa e continuidade típico-normativa; redução da pena ou migração do tipo não bastam.
4. Prescrição: faça memória por delito com pena pertinente, termo inicialCP111 ou regime executório próprio, marcos interruptivos/suspensivos, limites110§1, reduções/exceções115 e leis temporais. Não calcule universalmente desde o fato nem use pena hipotética. Verifique entendimento vigente e modulação quando houver, sem retroatividade prejudicial.
5. Decadência: identifique titular, ciência de autoria ou termo próprio da subsidiária e prazo legal. CPP38 regra6meses tem exceção12meses doméstica introduzida pelaLei15438/2026, observada temporalidade e vedação de reabrir prazo consumado/aplicar prejuízo retroativo. Decadência da queixa subsidiária não extingue a punibilidade da ação pública, apenas a possibilidade supletiva; inquérito/BO não preservam por si prazo de queixa.
6. Renúncia/perdão e perempção exigem regime privado e requisitos próprios, não atingem indistintamente ação pública. Para perempçãoCPP60 examine hipótese concreta, prazos, responsabilidade pelo andamento, intimação/dever de presença quando pertinentes e justificativas; não conte qualquer paralisação como abandono do querelante. Diferencie renúncia anterior à queixa e perdão aceito posterior, extensão e exceções legais específicas.
7. Retratação somente nos casos e marcos previstos: art143CP não abrange injúria por analogia;342§2 tem marco antes da sentença no processo em que ocorreu o ilícito, não no posterior processo por falso testemunho. Não estenda automaticamente ao corruptor343 nem a outros delitos. Perdão judicial depende de previsão e fatos concretos.
8. Tributário: identifique delito, sujeito, regime legal, datas de parcelamento/pagamento e documentos fiscais. Art9Lei10684 distingue suspensão no caput, não fluência da prescrição§1 e pagamento integral com acessórios§2; não atribua parcelamento ao§2. Coteje legislação correlata vigente, inclusive9430art83 e outros regimes aplicáveis, requisitos de adesão e fase, sem prometer extinção universal após trânsito a partir de precedente isolado não conferido. LC225/2026 acrescentou§§3–4: verifique declaração definitiva de devedor contumaz e inscriçãoCadin, datas e atos abrangidos; saída posterior não afasta restrição dos atos praticados no período. Não presuma contumácia por mera dívida, nem aplique vedação penal posterior prejudicial retroativamente. Não confunda suspensão com extinção ou estenda pagamento a crimes não abrangidos.
9. Apresente cronologia, documentos, fonte oficial com versão/data e fundamento individualizado. Observe contraditório e procedimentoCPP61 quando cabíveis. Peça declaração limitada à hipótese e, como consequência, ajuste de mandado/constrição vinculados exclusivamente a ela, verificando outros títulos ou processos. Não peça apagar indiscriminadamente histórico criminal nem equipare extinção a absolvição: atualização de registros e restrições de publicidade dependem de base própria.
10. Não alegue protocolo, decisão ou efeito já alcançado; não invente jurisprudência. Se houver dúvida material sobre alcance, exponha e formule pedido condicionado compatível com a fase.

## Dicas

•CP107V: renúncia/perdão aceito;VI:retratação;IV:prescrição/decadência/perempção.
•Subsidiária não segue extinção automática da privada propriamente dita por decadência.
•Pagamento e parcelamento têm regimes distintos; confiraLC225/2026 e temporalidade, não benefício universal.
•Morte do acusado exigeCPP62; indulto exige ato concreto e requisitos.
•Extinção não significa apagar todos registros ou cancelar mandado de outro processo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
