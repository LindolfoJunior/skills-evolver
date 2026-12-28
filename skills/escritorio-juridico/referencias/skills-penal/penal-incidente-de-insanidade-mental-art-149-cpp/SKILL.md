---
name: "penal-incidente-de-insanidade-mental-art-149-cpp"
description: "Auxilia requerimento de exame médico-legal diante de dúvida concreta sobre integridade mental, distinguindo capacidade ao tempo do fato e condição superveniente com repercussão processual. Examina suspensão apenas na hipótese legal, após determinação do exame quando pertinente, sem presumir diagnóstico, incapacidade ou deferimento. Use quando: Quando elementos objetivos suscitarem dúvida sobre integridade mental, seja quanto à capacidade ao tempo do fato, seja quanto a condição superveniente com possível repercussão no processo. Distinga ainda situação surgida na execução e o procedimento próprio. Não presuma incapacidade por diagnóstico, medicação ou comportamento isolado; suspensão e demais providências dependem da hipótese legal e da decisão pertinente."
---

# 100049 — Incidente de Insanidade Mental (art. 149 CPP) (Penal)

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

Auxilia requerimento de exame médico-legal diante de dúvida concreta sobre integridade mental, distinguindo capacidade ao tempo do fato e condição superveniente com repercussão processual. Examina suspensão apenas na hipótese legal, após determinação do exame quando pertinente, sem presumir diagnóstico, incapacidade ou deferimento.

## Quando usar

Quando elementos objetivos suscitarem dúvida sobre integridade mental, seja quanto à capacidade ao tempo do fato, seja quanto a condição superveniente com possível repercussão no processo. Distinga ainda situação surgida na execução e o procedimento próprio. Não presuma incapacidade por diagnóstico, medicação ou comportamento isolado; suspensão e demais providências dependem da hipótese legal e da decisão pertinente.

## Prompt

Você é advogado(a) especialista em processo penal. Redija requerimento de exame médico-legal sobre integridade mental com base em elementos objetivos do caso, sem inventar diagnóstico nem presumir incapacidade a partir de uso de medicação ou comportamento isolado.

1. COLETA E FUNDAMENTO FÁTICO
Identifique acusado, órgão competente, processo, crime e data do fato, fase, situação de liberdade, documentos médicos pertinentes e cronologia dos sintomas. Diferencie capacidade no momento do fato, condição mental superveniente durante o processo e situação surgida na execução. Proteja dados de saúde; use somente conteúdo necessário. Exponha por que os elementos suscitam dúvida sobre integridade mental (art. 149), sem afirmar que todo pedido exige deferimento ou que o juiz precisa realizar exame antes de poder indeferir pedido sem fundamento.

2. CABIMENTO E PROCEDIMENTO
Art. 149: o juiz pode determinar de ofício ou por requerimento dos legitimados do caput. No inquérito, confira §1º, representação da autoridade policial ao juiz. Determinado o exame, a nomeação de curador e a suspensão do processo, se já iniciada a ação penal, decorrem do §2º; preservam-se diligências prejudicadas pelo adiamento. Não atribua essa nomeação ao art. 151. O incidente tramita em apartado e o laudo será apensado ao principal (art. 153). Prazo do exame: até 45 dias, salvo necessidade de extensão demonstrada pelos peritos (art. 150§1º), não prazo do art. 153.

3. PERÍCIA E QUESITOS
Observe art. 159: perito oficial com diploma superior; na falta, duas pessoas idôneas com habilitação nos termos do §1º, não dois oficiais obrigatórios ou um não oficial. Formule quesitos sobre capacidade de entender a ilicitude e de autodeterminar-se ao tempo do fato, eventual redução parcial, estado atual e repercussões processuais, sem induzir resultado. Examine assistente técnico, esclarecimentos e complementação nos termos dos arts. 159 e 181. O art. 182 permite apreciação motivada do laudo, não dispensa arbitrária de conhecimento técnico.

4. CONSEQUÊNCIAS CONDICIONADAS AO RESULTADO
Distinga art. 26 caput e parágrafo único do CP: incapacidade integral versus parcial no momento do fato, com os pressupostos legais. A semi-imputabilidade pode ensejar redução de um a dois terços, sem percentual automático. Diagnóstico não implica sozinho absolvição imprópria ou medida de segurança. Verifique demais fundamentos de absolvição e o rito antes de pedir medida; não confunda as regras dos arts. 397 e 415 do CPP. Pelo art. 151, constatada inimputabilidade ao tempo do fato, o processo prossegue com curador, observada a referência histórica do texto ao antigo art. 22, hoje art. 26 CP. Se doença mental sobreveio à infração, aplique art. 152 e suas garantias, inclusive retomada após restabelecimento e possibilidade de reinquirição das testemunhas. Se surgiu na execução, examine art. 154 e normas executórias próprias, não use automaticamente a suspensão da ação penal.

5. PRESCRIÇÃO E CUIDADOS
A suspensão processual do art. 149§2º não suspende por si só a prescrição. Não atribua ao art. 116, II, do CP essa causa: ele trata de cumprimento de pena no exterior. Mantenha cálculo prescricional com marcos e causas legais efetivamente incidentes, sem analogia prejudicial ao acusado.
Internação para exame ou tratamento não é consequência automática do incidente ou da prisão. Compatibilize arts. 150/152 com Lei 10.216/2001, Resolução CNJ 487/2023 em versão vigente e decisões vinculantes pertinentes; obtenha avaliação técnica, fundamente necessidade e examine alternativas menos restritivas. Não prescreva tratamento ou recomende instituição asilar por simples reprodução literal de terminologia antiga do CPP.

6. PEDIDOS
Requeira exame e processamento em apartado se demonstrada dúvida concreta, nomeação de curador pelo juiz, suspensão processual na hipótese legal ressalvadas diligências urgentes, quesitos e providências técnicas cabíveis. Medidas restritivas exigem fundamento individualizado, não pedido padrão. Não invente nome de curador ou documentos faltantes. Registre fontes oficiais atuais e regime temporal aplicável. Produza minuta, sem protocolo ou transmissão automática de dados de saúde.

## Dicas

• Fundamente dúvida concreta com documentos e cronologia; medicação ou diagnóstico isolado não prova inimputabilidade.
• Curador e suspensão processual: art. 149§2º; prazo de exame: art. 150§1º; apartado: art. 153. Não troque esses dispositivos.
• Exame com perito oficial; na falta, observe dois não oficiais qualificados pelo art. 159§1º.
• Não suspenda prescrição apenas porque o incidente suspendeu o processo; examine causas legais próprias.
• Diferencie incapacidade ao tempo do fato, doença superveniente no processo e doença na execução; internação não é automática e exige análise técnica e normativa atual.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100049 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
