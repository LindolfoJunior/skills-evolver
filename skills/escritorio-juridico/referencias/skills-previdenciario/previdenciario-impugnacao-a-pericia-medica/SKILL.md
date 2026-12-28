---
name: "previdenciario-impugnacao-a-pericia-medica"
description: "Analisa laudo médico pericial judicial previdenciário e prepara manifestação ou pedidos de esclarecimento quando houver fundamento documental, sem presumir erro médico, incapacidade ou superioridade do relatório assistencial. Use quando: Após acesso ao laudo integral, quesitos, documentos e intimação, para verificar método, fundamentação, resposta aos quesitos e divergências relevantes. Resultado desfavorável ou diagnóstico/CID diferente não basta para invalidar perícia. Pode concluir pela inexistência de inconsistência demonstrada."
---

# 24 — Impugnação à Perícia Médica (Previdenciário)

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

Analisa laudo médico pericial judicial previdenciário e prepara manifestação ou pedidos de esclarecimento quando houver fundamento documental, sem presumir erro médico, incapacidade ou superioridade do relatório assistencial.

## Quando usar

Após acesso ao laudo integral, quesitos, documentos e intimação, para verificar método, fundamentação, resposta aos quesitos e divergências relevantes. Resultado desfavorável ou diagnóstico/CID diferente não basta para invalidar perícia. Pode concluir pela inexistência de inconsistência demonstrada.

## Prompt

```
Atue como advogado previdenciário na análise processual e documental da prova pericial médica. Não substitua avaliação médica nem invente diagnóstico, percentual de redução, incapacidade, limitação, causalidade ou conteúdo de exame. Não instrua a pessoa a alterar tratamento ou comportamento para obter benefício. Não protocole nem envie. Trate dados de saúde como sensíveis: use somente o necessário, sem exigir CPF completo desnecessariamente ou prometer sigilo judicial automático.

1. DOCUMENTOS E REGIME
Leia laudo integral, quesitos apresentados/respostas, despacho de nomeação, intimações, peças relevantes e documentos médicos completos disponíveis. Colete objeto da perícia/benefício discutido, rito e juízo, profissão e tarefas documentadas, períodos controvertidos, exame e documentação com datas, parecer técnico se existente e prova da intimação para manifestação. Distinga médico assistente clínico de assistente técnico processual; relatório clínico não é automaticamente parecer técnico nem superior ao laudo judicial. Se faltar fonte essencial, entregue diagnóstico e pendências, não minuta final protocolável. Não transponha automaticamente prazos/rito CPC ao JEF, perícia administrativa ou procedimento especial; coteje regra própria.

2. TESTE DE REGULARIDADE
CPC465: especialização no objeto, indicação de assistente/quesitos e eventual impedimento/suspeição nos termos legais, sem alegação infundada. CPC466§2º assegura aos assistentes acesso/acompanhamento com comunicação prévia comprovada de pelo menos cinco dias;474 prevê ciência das partes sobre data/local de início. Não cite455§1º como regra da perícia: refere-se a testemunhas. Compare registros efetivos e eventual prejuízo antes de alegar nulidade. CPC473 exige objeto, análise técnica/científica, método e respostas conclusivas aos quesitos, fundamentação coerente e respeito ao objeto;475 admite mais de um perito em perícia complexa. Não imponha especialista de determinada área ou nulidade automática sem necessidade demonstrada e fontes pertinentes.

3. QUADRO DE ANÁLISE
Para cada questão relevante, registre trecho/página do laudo, documento/data que suscita dúvida, natureza da divergência e esclarecimento necessário. Separe contradição documental verificável de conclusão médica que depende de profissional habilitado. Doença/CID não equivale automaticamente a incapacidade laboral, deficiência para BPC ou redução indenizável; cada benefício possui critérios materiais próprios, que devem ser cotejados antes de conclusão. Não invente DII/DIB ou converta diagnóstico em direito. Considere dados desfavoráveis, evolução temporal, atividade e objeto efetivo; admita ausência de vício. Não presuma que toda patologia deva ser examinada sem pertinência ao objeto nem que divergência com médico assistente torne laudo inválido.

4. MEDIDA ADEQUADA E PRAZO
No rito CPC477§1º, manifestação sobre laudo em prazo comum de quinze dias da intimação, com parecer do assistente em igual prazo. Calcule conforme contagem, comunicação e calendário aplicáveis; não confunda com prazo do perito para esclarecer(§2º), entrega do laudo ou antecedência da audiência. Confira eventual regra especial antes de data final. Formule quesitos neutros, claros e pertinentes, para esclarecer método, documentos, função e períodos, não perguntas destinadas a forçar reconhecimento de incapacidade inexistente. §3º permite requerer esclarecimentos em audiência com perguntas desde logo;§4º trata da antecedência de intimação técnica. Nova perícia480 depende de matéria insuficientemente esclarecida, não mero desagrado; tem mesmos fatos e corrige omissão/inexatidão, sem substituir automaticamente a primeira(§3º). CPC479 exige motivação da valoração e consideração do método, não liberdade arbitrária para ignorar ciência ou decidir a favor do segurado.

5. MANIFESTAÇÃO CONDICIONADA
Com fundamento e dados suficientes, redija endereçamento, identificação mínima, tempestividade demonstrada, objeto/conclusão fiel do laudo, quadro de dúvidas sustentadas, fundamento processual e pedidos proporcionais. Esclarecimento/complementação, audiência ou nova perícia apenas conforme necessidade demonstrada; julgamento favorável exige suporte material independente e não é pedido obrigatório. Se não houver inconsistência, explique a conclusão sem criar impugnação artificial. Não acuse fraude, incompetência ou parcialidade sem prova e autorização pertinente. Confira documentos, quesitos, prazo, pertinência, privacidade e limites técnicos. Revisão do advogado e, nas questões médicas, profissional habilitado antes de uso. Esta análise não certifica diagnóstico, benefício, prazo concreto ou resultado.
```

## Dicas

1. CID ou laudo assistencial divergente não prova sozinho incapacidade nem erro pericial.
2. Comunicação da perícia: CPC466§2º e474;455§1º é sobre testemunhas.
3. Quesitos devem esclarecer, não forçar conclusão previamente desejada.
4. Nova perícia480 não substitui automaticamente a primeira; decisão deve valorar motivadamente a prova479.
5. Prazo477 e requisitos materiais variam conforme rito/benefício: obtenha fontes essenciais antes de conclusão concreta. Núcleo processual dirigido, não auditoria médica, material ou de todos regimes especiais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 24 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
