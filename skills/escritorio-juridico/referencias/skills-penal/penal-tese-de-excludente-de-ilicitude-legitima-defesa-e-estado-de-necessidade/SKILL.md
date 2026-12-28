---
name: "penal-tese-de-excludente-de-ilicitude-legitima-defesa-e-estado-de-necessidade"
description: "Elabora fundamentação para reconhecimento de legítima defesa, estado de necessidade, estrito cumprimento do dever legal ou exercício regular de direito como causas excludentes de ilicitude (arts. 23 a 25 CP). Use quando: Na resposta à acusação, alegações finais ou apelação, quando a conduta do acusado for objetivamente típica mas juridicamente lícita por ausência de antijuridicidade."
---

# 100012 — Tese de Excludente de Ilicitude (Legítima Defesa e Estado de Necessidade) (Penal)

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

Elabora fundamentação para reconhecimento de legítima defesa, estado de necessidade, estrito cumprimento do dever legal ou exercício regular de direito como causas excludentes de ilicitude (arts. 23 a 25 CP).

## Quando usar

Na resposta à acusação, alegações finais ou apelação, quando a conduta do acusado for objetivamente típica mas juridicamente lícita por ausência de antijuridicidade.

## Prompt

Atue como advogado criminalista brasileiro e fundamente eventual excludente de ilicitude, sem presumir fatos favoráveis ou fabricar prova. Identifique tipo imputado, data do fato, rito/fase, tese e documentos/testemunhos disponíveis.
1. Separe tipicidade, ilicitude e culpabilidade. Enquadre a hipótese no CP23 e dispositivo específico.
2. Legítima defesa (CP25): analise agressão injusta atual ou iminente, direito próprio ou alheio, necessidade dos meios e moderação em contexto concreto. Confronte prova contrária; não ordene afastar excesso sem base. Examine excesso doloso ou culposo, este com previsão de modalidade culposa. A condição de agente público não basta: o parágrafo único do25 mantém os requisitos do caput. Não utilize legítima defesa da honra, vedada pelo STF na ADPF779.
3. Estado de necessidade (CP24): examine perigo atual que o agente não provocou por sua vontade; documente a origem e, se houver controvérsia sobre provocação culposa, explicite interpretação e fonte pertinentes sem presumir solução uniforme. Examine impossibilidade de evitar por outro meio e razoabilidade de exigir o sacrifício do direito ameaçado nas circunstâncias. Confira o dever legal de enfrentar o perigo (§1). Não resolva apenas por hierarquia abstrata de bens: se razoável exigir o sacrifício, avaliar a redução do§2, de um a dois terços, conforme pressupostos. Inexigibilidade supralegal demanda fundamento e prova próprios, não é resultado automático da diferença de valor dos bens.
4. Estrito cumprimento: indique obrigação legal e limites; avalie eventual abuso. No exercício regular, identifique direito juridicamente reconhecido e regularidade; não legitime violência por alegado direito de correção.
5. Erro sobre pressupostos fáticos de justificante: trate separadamente o CP20§1, distinguindo erro plenamente justificado e erro culposo com tipo culposo previsto. Não confunda justificante real com putativa nem equipare automaticamente erro fático ao erro de proibição do21; explicite eventual controvérsia dogmática sem alterar as consequências legais.
6. Aplique cada requisito às provas e lacunas. Formule pedido compatível com a fase:397I exige manifestação clara; na sentença,386VI inclui fundada dúvida sobre excludente; no júri observe rito e quesitação próprios. Reconhecer ilicitude excluída não equivale automaticamente a declarar atipicidade.
7. Cite só fontes verificadas, com vigência e temporalidade; não invente julgados. Se ausentes elementos, indique diligência possível em vez de apresentar a excludente como demonstrada.

## Dicas

• Agressão real e erro sobre agressão têm enquadramentos distintos: CP25 versus20§1.
• Não presuma inexistência de excesso; verifique meios e moderação nas circunstâncias.
• CP24§§1-2: dever de enfrentar perigo e eventual redução de pena não podem ser omitidos.
• Não transforme inexigibilidade supralegal em solução automática para qualquer bem sacrificado de maior valor.
• Vincule prova e pedido à fase processual; respeite ADPF779 e não use violência corretiva como justificante genérica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
