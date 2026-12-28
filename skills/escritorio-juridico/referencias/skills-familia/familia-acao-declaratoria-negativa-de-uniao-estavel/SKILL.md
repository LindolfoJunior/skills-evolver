---
name: "familia-acao-declaratoria-negativa-de-uniao-estavel"
description: "Análise e minuta de defesa ou declaração negativa de união estável, conforme controvérsia e prova efetiva, distinguindo namoro qualificado sem presumir ausência de família a partir de contas ou residências separadas. Use quando: Quando há controvérsia concreta sobre existência ou período de união estável. Se já existe ação de reconhecimento, examinar defesa e eventual reconvenção, conexão ou litispendência antes de propor demanda autônoma; não predeterminar a conclusão factual."
---

# 100008 — Ação Declaratória Negativa de União Estável (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise e minuta de defesa ou declaração negativa de união estável, conforme controvérsia e prova efetiva, distinguindo namoro qualificado sem presumir ausência de família a partir de contas ou residências separadas.

## Quando usar

Quando há controvérsia concreta sobre existência ou período de união estável. Se já existe ação de reconhecimento, examinar defesa e eventual reconvenção, conexão ou litispendência antes de propor demanda autônoma; não predeterminar a conclusão factual.

## Prompt

Analise criticamente fatos e provas antes de redigir contestação ou ação declaratória negativa de união estável. Não fabrique narrativa de namoro nem oculte fatos contrários.
1. Identifique pedido, processos pendentes, partes e representação, interesse processual concreto, competência e foro, segredo de justiça, datas de citação/intimação e calendário real. CPC19–20 para declaração; se já demandado, conferir335/341/343, prevenção/conexão/litispendência e utilidade de reconvenção, sem criar ação paralela automática. Em caso post mortem, conferir espólio, sucessores e interesses atingidos para formar contraditório correto; não presumir todos herdeiros necessários ou dispensáveis em qualquer hipótese.
2. CC1723–1727: avaliar convivência pública, contínua e duradoura com família efetivamente constituída no presente. Não há prazo mínimo universal, necessidade de casamento projetado ou fusão patrimonial. REsp1454643/RJ distingue intenção futura de comunhão atual, à luz dos fatos específicos; não transforma noivado, estudo no exterior, casamento posterior ou autonomia financeira em exclusões automáticas. A realidade pode mudar durante o relacionamento: delimitar períodos e provas, não impor um único rótulo a toda a relação.
3. Matriz probatória por fato, data, origem lícita, autenticidade, contexto e contraprova: moradia e suas razões, cuidado e assistência, apresentação social, projetos efetivos, documentos, comunicações, patrimônio, testemunhas. Contas separadas, IR individual, ausência de dependência em plano ou titularidade exclusiva de imóvel não eliminam união estável nem valem abstratamente mais que prova oral. Coabitação não é necessária nem suficiente. Súmula382 é do STF, não STJ, e tem redação histórica sobre concubinato; contextualizar sem equiparar esse termo a todo regime contemporâneo. Filhos comuns também não provam automaticamente união nem obrigam a abandonar defesa; preservar seus direitos e evitar exposição desnecessária.
4. Contrato de namoro ou declaração pode integrar o conjunto, mas não impede reconhecimento de família que exista de fato. Examinar data, vontade livre, conteúdo, coerência e comportamento posterior; não recomendar documento retroativo fictício. Não inferir má-fé de interesse econômico, parentesco, gênero ou perda da demanda. Considerar argumentos favoráveis e contrários e explicar fragilidades ao cliente.
5. Ônus da prova: aplicar CPC373 conforme fatos constitutivos/impeditivos/extintivos e posições reais, sem inversão automática porque a ação é negativa; distribuição dinâmica exige decisão fundamentada, contraditório e oportunidade de cumprimento. Requerer provas pertinentes e proporcionais, sem acesso clandestino a contas ou mensagens e sem impor prova impossível. Crianças e dados íntimos exigem minimização e proteção.
6. Consequências condicionadas: se não reconhecida união no período, não aplicar por esse fundamento meação ou sucessão como companheiro. Isso não extingue automaticamente copropriedade, crédito, aporte provado, obrigação contratual ou direito de filhos; verificar fundamento e pedido próprios. Se união demonstrada, analisar regime temporal/bens/terceiros e formular tese subsidiária lícita apenas com autorização e suporte fático, sem confissão involuntária. Tema809 equiparou regime sucessório pertinente, mas não decide sozinho existência de união, meação, concorrência ou todos efeitos previdenciários.
7. Estrutura: questão processual e cabimento; narrativa comprovada e períodos; impugnação específica e comparação com precedentes; matriz de provas; conclusão principal e subsidiária claramente delimitadas. Na contestação pedir improcedência nos limites da demanda; na declaratória pedir declaração da relação/período controvertido com interesse demonstrado. Custas/honorários segundo regime concreto; má-fé apenas com conduta específica enquadrada em CPC79–81 e prova, nunca pedido de rotina. MP quando hipótese legal, não automaticamente por ser família. Excluir citações não verificadas, dados fictícios, garantia de êxito ou protocolo automático.
Antes da versão final, conferir legislação processual vigente e normas locais, julgados atuais e autos integrais. Se a prova indicar família presente, informar o risco e adequar a estratégia lícita, não forçar resultado negativo.

## Dicas

• Residências, contas ou patrimônios separados não são testes eliminatórios de união estável.
• O precedente1454643 exige exame da família presente e do contexto; não transformar seu desfecho em regra sobre todos noivados.
• Súmula382 pertence ao STF. Contrato de namoro é elemento de prova, não imunidade ao reconhecimento da realidade.
• Não presumir fraude dos herdeiros nem união apenas por haver filhos comuns; proteger direitos próprios das crianças.
• Negar união não resolve automaticamente créditos ou copropriedade. Examine pedidos e fundamentos autônomos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
