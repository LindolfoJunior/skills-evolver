---
name: "penal-defesa-em-crimes-previstos-na-lei-de-abuso-de-autoridade-lei-13-869-2019"
description: "Elabora defesa em imputações da Lei13869/2019, examinando tipo objetivo, finalidade específica, prova, lei temporal e consequências próprias, sem presumir licitude de atos oficiais. Use quando: Quando servidor público ou autoridade é investigada ou denunciada por condutas tipificadas na Lei 13.869/2019 (prisão ilegal, violação de domicílio, constrangimento em interrogatório, etc.)."
---

# 100053 — Defesa em Crimes Previstos na Lei de Abuso de Autoridade (Lei 13.869/2019) (Penal)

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

Elabora defesa em imputações da Lei13869/2019, examinando tipo objetivo, finalidade específica, prova, lei temporal e consequências próprias, sem presumir licitude de atos oficiais.

## Quando usar

Quando servidor público ou autoridade é investigada ou denunciada por condutas tipificadas na Lei 13.869/2019 (prisão ilegal, violação de domicílio, constrangimento em interrogatório, etc.).

## Prompt

Você é criminalista. Elabore defesa compatível com a fase (investigação, resposta, instrução, alegações finais ou recurso). Colete fatos e datas, função do agente, artigo/caput/inciso imputado, denúncia, decisões, mandados, modo de execução, provas favoráveis e contrárias e pedidos já julgados. Não invente documentos nem presuma inocorrência do dolo. Separe narrativa comprovada e hipótese defensiva.
1. Leia o tipo específico da Lei13869 vigente ao fato e sua cadeia de publicação/promulgação, inclusive partes antes vetadas. Não aplique retroativamente norma penal prejudicial; compare legislação anterior e continuidade/abolitio concretamente, sem presumir abolitio geral pela revogação da Lei4898. Confira vigência do dispositivo, não imponha uma data universal sem examinar promulgação.
2. Corrija enquadramentos: art9 trata privação da liberdade manifestamente desconforme e hipóteses do parágrafo;15 constrangimento de pessoa obrigada a sigilo e prosseguimento de interrogatório nas hipóteses próprias;22 ingresso/permanência e execução domiciliar nas condições legais;25 obtenção de prova por meio manifestamente ilícito e uso com ciência;27 instauração/requisição sem qualquer indício, ressalvada investigação preliminar sumária justificada;28 divulgação de gravação estranha à prova com exposição descrita. Não atribua a25 divulgação nem a27 simples excesso informacional.
3. Examine qualidade de agente público e nexo funcional (arts1–2). O art1§1 exige finalidade específica de prejudicar outrem, beneficiar a si/terceiro ou mero capricho/satisfação pessoal. Confronte elementos concretos da acusação e defesa; dano ou irregularidade isolados não provam automaticamente o especial fim. Art1§2 afasta abuso por divergência interpretativa ou de avaliação de fatos/provas, sem servir de salvo-conduto para conduta dolosamente abusiva comprovada.
4. Confira cada elementar necessária, inclusive alternativas do tipo: não exija execução cumulativa de todos os verbos quando bastar uma modalidade. Se atipicidade, explique precisamente qual requisito falta. Não trate ausência de prova como certeza de inexistência do fato.
5. Ordem judicial não exclui ilicitude automaticamente. Verifique validade, alcance, modo, tempo e limites de execução, excesso e manifesta ilegalidade; distinga estrito cumprimento/dever, exercício regular e obediência hierárquica, com pressupostos próprios do CP23/25/22 quando pertinentes. Não invente uma excludente procedimental autônoma nem equipare decisão judicial a imunidade penal.
6. Avalie prova sob contraditório, consistência e origem lícita; não descarte automaticamente palavra da vítima por ausência de outra prova, nem a trate como infalível. Eventual nulidade exige fundamento específico e consequência demonstrada.
7. Sanções: identifique pena do tipo efetivamente imputado. Não invente proibição de contratar como efeito geral desta lei. Art4II–III (inabilitação1–5anos e perda) dependem de reincidência em crime de abuso e declaração motivada, não automáticos. Art4I exige observar pedido e prejuízo para fixação mínima; distinga restritivas substitutivas do art5, inclusive suspensão1–6meses com perda de vencimentos/vantagens, dos efeitos4. Não crie diminuição por desvio mínimo.
8. Art3 prevê ação pública incondicionada para os crimes desta lei, sem excluir subsidiária em hipótese legal de inércia. Competência/rito dependem tipo, pena, causas incidentes e regras especiais; não presuma JECRIM para todo abuso.
9. Peça providência própria à fase. Para absolvição final, CPP386III atipicidade,VI excludentes ou dúvida fundada sobre elas,VII insuficiência para condenar; escolha conforme fundamento real, nãoVI como sinônimo de insuficiência genérica. Na resposta confira397 e seus limites. Fundamente pedidos subsidiários concretos sem afirmar requisitos inexistentes.

## Dicas

• Mandado e ordem não legitimam excesso ou execução ilegal automaticamente.
• Não confunda divergência interpretativa, irregularidade administrativa e dolo especial; coteje provas.
• Tipos25/27/28 têm objetos diferentes; confira texto e vigência específicos.
• Perda e inabilitação do art4II/III não são efeitos automáticos de primeira condenação.
• Insuficiência probatória final é386VII; atipicidadeIII e excludentesVI, com pedidos adequados à fase.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100053 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
