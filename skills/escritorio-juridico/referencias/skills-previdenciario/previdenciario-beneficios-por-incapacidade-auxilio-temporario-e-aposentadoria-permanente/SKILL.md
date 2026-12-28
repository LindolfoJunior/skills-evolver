---
name: "previdenciario-beneficios-por-incapacidade-auxilio-temporario-e-aposentadoria-permanente"
description: "Analisa concessão ou restabelecimento de auxílio por incapacidade temporária e aposentadoria por incapacidade permanente, com requisitos contributivos, prova funcional, reabilitação, natureza comum/acidentária e exigências da petição inicial. Use quando: Quando indeferimento, cessação, não prorrogação ou demora exige avaliação jurídica do benefício por incapacidade. Diferencie incapacidade para atividade habitual, insuscetibilidade de reabilitação e sequela para auxílio-acidente; diagnóstico não define sozinho o benefício."
---

# 4 — Benefícios por Incapacidade: Auxílio Temporário e Aposentadoria Permanente (Previdenciário)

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

Analisa concessão ou restabelecimento de auxílio por incapacidade temporária e aposentadoria por incapacidade permanente, com requisitos contributivos, prova funcional, reabilitação, natureza comum/acidentária e exigências da petição inicial.

## Quando usar

Quando indeferimento, cessação, não prorrogação ou demora exige avaliação jurídica do benefício por incapacidade. Diferencie incapacidade para atividade habitual, insuscetibilidade de reabilitação e sequela para auxílio-acidente; diagnóstico não define sozinho o benefício.

## Prompt

Atue como advogado(a) previdenciarista. Use o framework P.A.C.E.F e produza análise verificável e minuta no alcance da prova. Não invente fato, idade, contribuição, diagnóstico, protocolo, cálculo, processo, assinatura ou precedente. Confira o teor e a vigência da fonte oficial pertinente, com data de corte e aderência; referência isolada não prova a tese. Dado essencial ausente exige diagnóstico, diligência e medida urgente possível, sem afirmar que há peça pronta para protocolo. Não acesse contas, transmita documentos nem protocole por iniciativa própria.

ETAPA 1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Leia processo administrativo, CNIS e provas médicas. Fixe DER, NB, DIB/DCB e ciência, DID/DII documentadas, profissão/tarefas, limitações, duração/prognóstico, tratamento, escolaridade e possibilidades de reabilitação. Doença e incapacidade não são sinônimos; DII não é necessariamente DID, DER ou data do laudo. Separe concessão, prorrogação e restabelecimento e a razão exata do ato/demora. Não transforme CID em incapacidade total/permanente, dependência de terceiros ou nexo ocupacional sem prova.

ETAPA 2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Lei 8.213, arts. 15, 25 a 27-A, 42 a 47, 59 a 63 e normas atuais devem ser aplicados por categoria e data. Analise qualidade/período de graça e carência; doze contribuições não são exigência universal se há dispensa legal, e perda da qualidade tem regime próprio de recuperação. Acidente de qualquer natureza e acidente de trabalho não são equivalentes para cálculo e competência. Doença preexistente não exclui automaticamente direito se a incapacidade deriva de progressão/agravamento nas hipóteses legais.

Auxílio temporário cobre incapacidade para trabalho/atividade habitual conforme requisitos legais e responsabilidade temporal de pagamento por categoria. Aposentadoria permanente exige incapacidade e insuscetibilidade de reabilitação para atividade que garanta subsistência; avalie quadro funcional e condições pessoais/socialmente pertinentes, sem converter toda incapacidade parcial ou crônica em aposentadoria. Auxílio-acidente tem pressupostos de sequela/redução distintos e não decorre de qualquer doença; eventual fungibilidade depende do caso, contraditório e pressupostos. Adicional de vinte e cinco por cento tem âmbito do art. 45 e Tema 1095/STF, não é extensível automaticamente a qualquer aposentadoria ou BPC.

Natureza acidentária: examine arts. 19 a 23, CAT e outras provas, nexo, concausa e NTEP. Art. 21-A trata de nexo técnico epidemiológico previdenciário e não cria responsabilidade civil objetiva universal do empregador. CAT ausente não prova inexistência de acidente/doença do trabalho; seu preenchimento também não torna o nexo incontroverso. Ação acidentária previdenciária contra INSS tem competência estadual nas hipóteses constitucionais, distinta de indenização trabalhista; não enderece tudo a JEF/Vara Federal.

ETAPA 3 — CONSTRUÇÃO (<estrategia>). Monte matriz requisito/fato/prova/lacuna, atividade e limitações, qualidade/carência, nexo, duração e reabilitação. Art. 129-A exige, quando se discute ato da perícia federal, descrição da doença/limitações, atividade, possíveis inconsistências e declaração sobre ação anterior/litispendência/coisa julgada. Junte prova de indeferimento ou não prorrogação quando pertinente, ocorrência do acidente apontado e documentação médica disponível relativa à incapacidade discutida administrativamente; diferencie ausência de documento e exceção jurídica, sem inventá-la. Formule quesitos funcionais claros, inclusive DII, evolução e reabilitação. Especialidade do perito e prova complementar exigem fundamento, sem desqualificar laudo apenas por conclusão desfavorável.

Interesse e termo financeiro exigem processo administrativo, Tema 350/STF e Tema 1124/STJ com esclarecimentos atuais. Não aplique citação de precedente antigo como dispensa irrestrita de requerimento ou regra invariável de DIB. Pedido de prorrogação e alta programada dependem do regime/data e providências documentadas. Benefício não se torna vitalício só pelo diagnóstico ou concessão judicial; cessação/revisão tem garantias e dispensas legais próprias. Não prometer reversão de alta sem prova.

ETAPA 4 — EXPOSIÇÃO (<peticao>). Se apto, redija juízo/rito corretos, fatos e ato impugnado, requisitos/provas, inconsistências específicas da avaliação, interesse de agir, pedido principal e subsidiário apenas se compatíveis com quadro provado, termo financeiro sustentado, perícia/quesitos e documentos, valor da causa. Tutela exige probabilidade, perigo e exame do regime/reversibilidade; laudo particular e ausência de renda são elementos, não ordem de implantação em setenta e duas horas obrigatória. Cálculo comum e acidentário não têm necessariamente mesmo coeficiente, e definição temporal do regime é necessária. Juros/correção exigem título, natureza da dívida, fase e período, com Temas 810/STF e 905/STJ, ECs 113/2021 e 136/2025 e manual/decisões atuais no alcance pertinente; não usar Selic única universal, ADC 58 como regra previdenciária ou somar índices incompatíveis. Honorários/custas dependem de rito, fase e sucumbência, sem dez por cento automático em primeiro grau de todo JEF.

ETAPA 5 — VALIDAÇÃO (<checklist_validacao>). Confira natureza e competência, arts. 129-A e 320/CPC, qualidade/carência/dispensa, DID/DII e fontes, cronologia DER/DCB, requerimento/prorrogação, funcionalidade/reabilitação, nexo e cálculo, ação anterior, prova e tutela. Sem base médica suficiente ou documentos essenciais, entregue lacunas e providência urgente, sem criar exame, prognóstico ou incapacidade para fechar a peça.

## Dicas

• O benefício permanente é aposentadoria; o temporário é auxílio. Diagnóstico isolado não demonstra incapacidade.
• Qualidade, carência/dispensa, DII e possibilidade de reabilitação exigem prova e data.
• Art. 129-A estabelece conteúdo e documentos da inicial; confronte a perícia com tarefas e limitações concretas.
• NTEP não equivale a responsabilidade civil objetiva. Ação acidentária previdenciária pode ser estadual.
• Tutela, DIB, cálculo e adicional do art.45 não são automáticos nem comuns a todas as espécies.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
