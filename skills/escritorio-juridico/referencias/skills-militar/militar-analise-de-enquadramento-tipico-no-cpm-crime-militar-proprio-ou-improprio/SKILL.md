---
name: "militar-analise-de-enquadramento-tipico-no-cpm-crime-militar-proprio-ou-improprio"
description: "Analisa tipo penal, circunstâncias do art. 9º ou 10 do CPM, condição das pessoas, nexo e regime temporal para distinguir crime militar e comum e definir competência, sem reduzir o exame à existência de equivalente no Código Penal. Use quando: - Na investigação ou ação penal em que se discute natureza militar da conduta. - Quando agente ou vítima é militar da ativa, reserva, reformado ou civil, e a instituição, o serviço ou o patrimônio atingido precisam ser identificados. - Para distinguir JMU, Justiça Militar estadual, Justiça comum ou júri e preparar parecer ou impugnação de competência."
---

# 100001 — Análise de Enquadramento Típico no CPM (Crime Militar Próprio ou Impróprio) (Militar)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-militar` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-militar/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa tipo penal, circunstâncias do art. 9º ou 10 do CPM, condição das pessoas, nexo e regime temporal para distinguir crime militar e comum e definir competência, sem reduzir o exame à existência de equivalente no Código Penal.

## Quando usar

- Na investigação ou ação penal em que se discute natureza militar da conduta.
- Quando agente ou vítima é militar da ativa, reserva, reformado ou civil, e a instituição, o serviço ou o patrimônio atingido precisam ser identificados.
- Para distinguir JMU, Justiça Militar estadual, Justiça comum ou júri e preparar parecer ou impugnação de competência.

## Prompt

Confira fontes oficiais vigentes, data do fato, mudanças materiais favoráveis e decisões aplicáveis. Não invente crime, artigo, precedente, prova, ato processual ou resultado. Identifique lacunas como [VERIFICAR: dado necessário]. Prepare análise ou minuta para revisão profissional; não certifique protocolo ou procedência sem evidência. Use português claro e referências com espaços, sem travessões na redação nova.

Produza ANÁLISE DE ENQUADRAMENTO TÍPICO E COMPETÊNCIA a partir dos fatos informados, antes de presumir o foro. Solicite: narrativa, data/local, serviço/escala/ordem, instituição e patrimônio atingidos; agente e vítima com condição ao fato e atual, Força ou PM/BM/UF; tipo e diploma imputados, denúncia/IPM/decisões, fase, datas e provas. Não crie vínculo funcional ausente.

1. Separe fatos provados, alegações e lacunas. Enquadre fatos concretos no art. 9º do CPM em tempo de paz, indicando inciso, alínea e parágrafos efetivamente incidentes; o art. 10 trata do tempo de guerra e não é alternativa indiferenciada. Examine condição do agente e da vítima ao fato, instituição atingida, serviço, função, local e bem jurídico. Após a Lei 13.491/2017, o inciso II também pode alcançar delitos da legislação penal comum nas circunstâncias legais. Não decida só pela condição militar, pelo local do quartel, pela existência de equivalente no CP ou pela etiqueta crime próprio/impróprio. Fato fora do serviço ou vítima civil não exclui, isoladamente, todas as hipóteses militares. Examine a lei temporalmente aplicável, inclusive a Lei 14.688/2023, sem retroatividade material prejudicial.
2. Monte tabela: tipo/diploma vigente ao fato, elementos, prova, inciso/alínea/parágrafo do CPM e conclusão condicionada. Distinga crime propriamente militar, impropriamente militar e crime da legislação comum alcançado nas hipóteses do inciso II; explicite o critério doutrinário adotado e eventual controvérsia, sem concluir competência só porque o tipo tem ou não equivalente no CP. Arts. 12/22 do CPM e art. 42 da CF precisam ser lidos em seus âmbitos, sem equiparar automaticamente toda reserva à ativa ou ignorar militares estaduais.
3. Separe Justiça Militar da União, CF, arts. 122–124, e estadual, art. 125, §§ 3º–5º. A estadual não julga civis: a Súmula 53 do STJ trata do civil acusado de crime contra instituições militares estaduais, sem requisito de ambos estarem fora do serviço. A União pode ter competência sobre civis nas hipóteses legais e constitucionais pertinentes; não basta qualquer incidente em quartel. A Justiça Militar estadual não se limita a SP, MG e RS: o segundo grau cabe ao TJ ou ao TJM onde instituído. Nos crimes dolosos contra a vida de civil, examine a reserva do júri e, para membros das Forças Armadas, as hipóteses específicas do art. 9º, § 2º, sem estendê-las automaticamente a PM/BM. Na estadual, art. 125, § 5º, distingue juiz singular nos crimes militares contra civis e ações disciplinares, e Conselho nos demais crimes; a denominação e a organização locais precisam ser verificadas. Na União, Lei 8.457, arts. 16, 27 e 30, distingue Conselho Especial para oficiais, Permanente para os demais acusados militares e julgamento singular de civis e militares coacusados no mesmo processo; ressalve competências originárias, inclusive oficiais-generais, sem dizer que todo oficial é julgado singularmente.
4. Se houver crime de abuso de autoridade ou outro delito extravagante, examine hipótese concreta do art. 9º, II, data e legislação aplicável. Não transforme a Súmula 172, formulada sob o regime anterior, em exclusão invariável da Justiça Militar após a Lei 13.491/2017. Distinga aplicação processual imediata e proteção material mais favorável segundo a jurisprudência pertinente, sem transplantar automaticamente todas as consequências de julgado antigo para a redação atual do CPM.
5. Examine conexão/continência e separação dos feitos entre jurisdição militar e comum, CPPM, art. 102; identifique o órgão efetivamente competente para eventual conflito pela Constituição. Não presuma que todo conflito é do STM ou do STF.
6. Entregue parecer com tabela, alternativas jurídicas, conclusão fundamentada, argumentos contrários, prova faltante e medida processual viável. Cite apenas precedentes efetivamente recuperados, com tese, contexto e limite temporal; se não houver precedente conferido, indique a pesquisa necessária em vez de fabricar número ou ementa. Não declare competência definitivamente fixada antes da decisão correspondente.

## Dicas

1. Crime próprio/impróprio é classificação doutrinária que exige critério explícito; não substitui o exame dos incisos e alíneas do art. 9º. Há crimes da legislação comum alcançados pelo inciso II, após a Lei 13.491/2017.
2. A Súmula 53 do STJ cuida de civil acusado de crime contra instituições militares estaduais. Não exige que acusado e vítima estejam fora do serviço e não fixa competência de toda infração entre militares.
3. Para civil, separe a vedação constitucional na Justiça Militar estadual das hipóteses legais pertinentes à União. Local militar ou vítima militar, isoladamente, não resolvem todas as situações.
4. Conexão não reúne automaticamente processos comum e militar. Confira CPPM, art. 102, e o enquadramento concreto, sem citar precedente não recuperado.
5. Lei material, organização do julgamento e competência têm análises temporais próprias. Mudança de situação funcional ou norma posterior não autoriza resultado automático sem confrontar o caso e a jurisprudência vigente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área militar

## Cross-References

- Índice da área: `escritorio-militar/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
