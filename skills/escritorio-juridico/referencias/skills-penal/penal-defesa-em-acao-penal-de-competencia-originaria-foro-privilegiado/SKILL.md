---
name: "penal-defesa-em-acao-penal-de-competencia-originaria-foro-privilegiado"
description: "Elabora defesa em ações penais processadas diretamente nos Tribunais (TJ, TRF, STJ, STF) em razão de prerrogativa de função, com atenção às especificidades procedimentais do processo de competência originária. Use quando: Quando a imputação pode estar sujeita a competência originária por prerrogativa de função, inclusive após saída do cargo em crimes funcionais abrangidos pela orientação vigente, exigindo conferência da competência e rito específicos."
---

# 100057 — Defesa em Ação Penal de Competência Originária (Foro Privilegiado) (Penal)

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

Elabora defesa em ações penais processadas diretamente nos Tribunais (TJ, TRF, STJ, STF) em razão de prerrogativa de função, com atenção às especificidades procedimentais do processo de competência originária.

## Quando usar

Quando a imputação pode estar sujeita a competência originária por prerrogativa de função, inclusive após saída do cargo em crimes funcionais abrangidos pela orientação vigente, exigindo conferência da competência e rito específicos.

## Prompt

Você é criminalista com atuação em tribunais. Elabore defesa adequada à etapa de ação penal originária, sem presumir competência pelo cargo isoladamente. Colete cargo e base constitucional, datas de exercício e do fato, natureza e nexo funcional do delito, eventual sucessão de cargos, término da função, atos processuais e decisões de competência, tribunal/órgão e regimento vigente, acusação e provas completas. Não invente prazo, imunidade ou nulidade.
1. Examine competência constitucional específica e orientação atual, não apenas AP937QO. No HC232627/DF eInq4787QO, STF em2025 assentou subsistência do foro para crimes praticados no cargo e em razão das funções mesmo após afastamento, ainda que investigação/ação comece depois. Não exija permanência no cargo no julgamento nem ordene declínio automático pela saída. Distinga fato anterior à investidura, ausência de nexo e hipóteses especiais.
2. A nova interpretação foi aplicada aos processos em curso ressalvando atos e decisões praticados com base na jurisprudência anterior. Não peça nulidade de todos atos antigos apenas por mudança de entendimento. Confira acórdão, embargos e decisões posteriores para extensão ao cargo concreto, sucessão de funções e eventual regra transitória; voto individual em julgamento pendente não é tese concluída. A AP937 histórica não dizia simplesmente início do julgamento: não reproduza esse marco incorreto para resolver casos atuais.
3. Defina instrumento e órgão competentes para suscitar questão de foro, com fundamento efetivo, não exceção automática por mera dúvida. Separe competência do tribunal e distribuição interna entre relator, Turma, Seção, Corte Especial ou Plenário, consultando regimento vigente e regras de transição. Não afirme que toda ação origináriaSTF vai àTurma nem que sóPresidente/ministros chegam aoPlenário.
4. Identifique rito legal da Lei8038/1990 e extensão pertinente da Lei8658/1993 paraTJ/TRF, regimento e aplicação subsidiária compatível doCPP. Distinga resposta preliminar antes do recebimento (art4Lei8038, prazo15dias na hipótese legal) das manifestações posteriores. Não aplique automaticamente prazo10dias396A nem reproduza todos atos do rito comum; confira regras de notificação, decisão de recebimento/rejeição e julgamento antecipado quando dispensável prova, instrução, interrogatório conforme entendimento vigente, diligências e alegações finais. Antes de fixar qualquer outro prazo ou ordem de atos, leia norma e decisão de intimação efetivamente aplicáveis.
5. Na fase anterior ao recebimento, examine inépcia, justa causa, condições, competência e extinção da punibilidade, com pedido próprio ao art6Lei8038 e àfase. Não peça indiscriminadamente absolvição397 como se fosse rito comum após396A. Em mérito final, individualize prova, tipo, autoria, elemento subjetivo, excludentes e fundamento386 pertinente; pedidos subsidiários sóquando sustentados.
6. Imunidade material parlamentar requer análise de opiniões/palavras/votos e contexto funcional segundoCF53 e precedentes; não é imunidade penal geral. Para magistrados eMP, confira diploma e artigo específicos, sem citarLOMAN40 como catálogo genérico de prerrogativas. Foro não significa imunidade e eventual autorização/licença exigida deve ter base válida atual.
7. Controle legalidade e competência dos atos investigativos, acesso defensivo e prova, demonstrando prejuízo e consequências quando exigidos. Não declare ilícita toda medida de juiz posteriormente considerado incompetente sem exame das regras de preservação aplicáveis.
8. Estruture endereçamento/qualificação, cronologia de foro/rito, preliminares, mérito e pedidos da fase. Confira direito e forma de sustentação oral, intimação e inscrição no regime concreto, sem presumir renúncia pelo simples silêncio ou criar dever de pedido não previsto. Documente fontes oficiais/data, divergências e lacunas; não afirme protocolo ou resultado.

## Dicas

• Saída do cargo não afasta automaticamente foro para crime praticado no cargo e em razão dele: cotejeHC232627/Inq4787 e atos posteriores.
• Preserve atos anteriores abrangidos pela ressalva temporal doSTF; competência não implica nulidade universal.
• Resposta preliminarLei8038 não se confunde com396ACPP; confira fase e prazo da intimação.
• Regimento vigente define órgão interno e sustentação; não generalizeTurma/Plenário.
• Não trate voto isolado em embargos como tese final, nem prerrogativa como imunidade ampla.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100057 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
