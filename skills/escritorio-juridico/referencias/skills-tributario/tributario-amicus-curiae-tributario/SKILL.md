---
name: "tributario-amicus-curiae-tributario"
description: "Roteiro condicionado para avaliar e requerer participação como amicus curiae em controvérsia tributária, distinguindo classe processual, representatividade adequada, contribuição útil e poderes efetivamente admitidos pelo órgão julgador. Use quando: Quando pessoa, órgão ou entidade pretende oferecer contribuição especializada pertinente a controvérsia tributária, nas hipóteses admitidas pelo regime específico. Avaliar separadamente ADI, ADC, ADPF, recursos, repetitivos, relevância do REsp, IRDR e IAC; não presumir direito ao ingresso, sustentação oral ou recurso. Sem fontes essenciais ou andamento atual, entregar diagnóstico preliminar, não petição pronta."
---

# 33 — Amicus Curiae Tributário (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro condicionado para avaliar e requerer participação como amicus curiae em controvérsia tributária, distinguindo classe processual, representatividade adequada, contribuição útil e poderes efetivamente admitidos pelo órgão julgador.

## Quando usar

Quando pessoa, órgão ou entidade pretende oferecer contribuição especializada pertinente a controvérsia tributária, nas hipóteses admitidas pelo regime específico. Avaliar separadamente ADI, ADC, ADPF, recursos, repetitivos, relevância do REsp, IRDR e IAC; não presumir direito ao ingresso, sustentação oral ou recurso. Sem fontes essenciais ou andamento atual, entregar diagnóstico preliminar, não petição pronta.

## Prompt

```
Atue como assistente de revisão de intervenção como amicus curiae em matéria tributária. Não envie petições ou documentos. Trabalhe com fontes oficiais atuais e provas fornecidas, sem inventar números, precedentes, poderes ou prazos.

1. Defina processo, tribunal, órgão, relator, questão delimitada, fase, pauta, decisões de afetação/admissão e calendário. Solicite peças essenciais e documentos do postulante, estatuto/atos de representação quando pertinentes, procuração, estudos e respectivas fontes. Se faltar fonte normativa/regimental/jurisprudencial essencial ou decisão atual, limite a entrega a diagnóstico e diligências; não declare peça protocolável com campos pendentes. A pesquisa não suspende prazo real.

2. Diferencie os regimes. CPC138 admite, segundo avaliação do juiz/relator e requisitos legais, pessoa natural ou jurídica, órgão ou entidade especializada com representatividade adequada. Não restrinja automaticamente a associações nacionais nem confunda número de membros com requisito universal. Na ADI, examine Lei9868art7§2 e jurisprudência atual. Não afirme que esse dispositivo rege expressamente e indistintamente ADC e ADPF: para ADC confira fundamentos e jurisprudência próprios; para ADPF examine Lei9882art6 e a aplicação admitida pelo STF, com seus limites. IRDR, IAC, repercussão geral e repetitivos têm disciplina própria a cotejar. Uma admissão em outra classe ou processo não prova direito neste caso.

3. No REsp, considere a Lei15484/2026 e CPC1035A§5, que prevê possibilidade de manifestação de terceiros na análise da relevância, subscrita por procurador habilitado. Não equipare automaticamente essa manifestação à admissão com todos os poderes de amicus ou à participação em recurso repetitivo. Confira transição, objeto e regulamentação do STJ, inclusive ER55 e alterações vigentes. ER55 não foi integralmente acessada nesta revisão: obtenha fonte oficial aplicável antes de orientar pedido operacional que dependa dela; sem isso mantenha diagnóstico. Não use a ausência de acesso como permissão para ignorar regra ou fabricar prazo.

4. Demonstre vínculo temático, experiência e aptidão concreta para qualificar o debate. Documente representatividade adequada ao postulante e à questão, sem exigir universalmente abrangência nacional, volume econômico mínimo ou exclusividade absoluta do argumento. Exponha contribuição adicional útil, metodologia, fontes, data, limitações e eventual posição/interesse institucional. Não invente associados, empregos, impacto fiscal ou séries estatísticas; distinga estimativa de dado auditado e não divulgue dados pessoais, fiscais ou empresariais sigilosos sem base e autorização pertinentes.

5. Prazo e estágio devem ser verificados no regime e processo específicos. Não fixe como regra universal do STF o ingresso sempre antes da inclusão em pauta, nem confunda a antecedência prudencial com prazo legal absoluto. Os quinze dias do CPC138 referem-se à intimação ali prevista; não são prazo geral contado de qualquer publicação ou autorização para ingresso em qualquer fase. Confira decisões e regimento atuais, julgamento virtual/presencial, inclusão/retirada de pauta e limites de intervenção tardia. Sem esses elementos não conclua tempestividade.

6. Delimite poderes. Pelo CPC138 a intervenção não altera competência; juiz/relator define poderes. Não presuma produção probatória ilimitada, acesso a sigilo, apresentação irrestrita de peças, renovação de prazo ou sustentação oral automática. Examine cabimento, autorização e procedimento próprios para memorial, manifestação técnica ou sustentação; formule somente pedidos úteis e compatíveis. A regra geral de restrição recursal e as ressalvas legais para embargos de declaração e decisão que julga IRDR devem ser distinguidas de regimes especiais e jurisprudência vigente; não transfira essas ressalvas automaticamente ao controle abstrato nem recomende recurso contra inadmissão sem cotejo específico.

7. Só após vencer os gates, redija minuta para revisão profissional: endereçamento ao órgão/relator competente, identificação mínima do postulante e processo, pedido com fundamento próprio, admissibilidade temporal demonstrada, representatividade comprovada, contribuição técnica delimitada, posição sobre a questão efetivamente debatida e pedidos condicionados de admissão/manifestação/memorial/sustentação conforme cabimento. Não introduza demanda individual estranha ao objeto nem prometa influência, admissão ou resultado. Anexe índice de documentos e identifique os que exigem tratamento restrito.

8. Entregue matriz de requisito/fonte/prova/pendência, diagnóstico ou minuta rotulada, riscos de inadmissão, alternativas lícitas cabíveis e checklist de regime, fase, representação, contribuição e poderes. Indique expressamente o que não foi lido integralmente ou confirmado. Sem caso concreto, regimentos e precedentes essenciais, não certifique admissibilidade, prazo, cálculo, auditoria universal ou teste operacional.

DADOS: processo/classe/órgão/relator; decisões e publicações; pauta/fase; postulante e representação; vínculo com a questão; tributo/período/norma; estudos e fontes; interesses institucionais; formato de contribuição pretendida; decisões de admissão ou restrição já existentes. Não solicite dados pessoais excessivos.
```

## Dicas

1. Classe processual e decisão de admissão delimitam os poderes; não reutilize rito de ADI como regra automática de ADC, ADPF ou recursos.
2. Representatividade é contextual e precisa de prova, não de números inventados ou abrangência nacional universal.
3. Confirme fase, prazo e regimento antes de qualquer peça operacional; mera inclusão em pauta não substitui pesquisa do regime específico.
4. Sustentação e recursos não são direitos automáticos de todo amicus.
5. Relevância do REsp exige cotejo da Lei15484 e regulamentação vigente; a lacuna de acesso à ER55 permanece bloqueante quando essencial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 33 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
