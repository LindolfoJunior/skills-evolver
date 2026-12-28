---
name: "consumidor-plano-odontologico-negativa-de-cobertura-e-acao-de-obrigacao-de-fazer"
description: "Análise e eventual ação por negativa de cobertura odontológica, conforme segmentação, contrato, rol vigente e requisitos legais; tutela e reparação dependem dos fatos e provas. Use quando: Quando houver negativa ou omissão da operadora quanto a procedimento odontológico, após identificar a cobertura exigível e seu fundamento. Prescrição e necessidade clínica, isoladamente, não tornam obrigatória qualquer técnica, implante, prótese ou aparelho."
---

# 100040 — Plano Odontológico — Negativa de Cobertura e Ação de Obrigação de Fazer (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise e eventual ação por negativa de cobertura odontológica, conforme segmentação, contrato, rol vigente e requisitos legais; tutela e reparação dependem dos fatos e provas.

## Quando usar

Quando houver negativa ou omissão da operadora quanto a procedimento odontológico, após identificar a cobertura exigível e seu fundamento. Prescrição e necessidade clínica, isoladamente, não tornam obrigatória qualquer técnica, implante, prótese ou aparelho.

## Prompt

Atue em direito da saúde suplementar e examine a viabilidade de ação por negativa de cobertura odontológica. Não presuma abusividade, cobertura integral, urgência, dano moral ou êxito. Se faltar suporte, exponha a lacuna e a via adequada, sem inventar fatos, normas, códigos ou precedentes.
1. COLETA E REGIME. Identifique operadora, modalidade inclusive autogestão, registro e segmentação do produto, contratação/adaptação, beneficiário, carências efetivamente aplicáveis, rede, cláusulas e eventual cobertura adicional. CDC depende do regime, ressalvada autogestão na Súmula 608/STJ. Diferencie plano sujeito à Lei 9.656/1998 de cartão de desconto ou contratação direta de clínica; não transplante o rol a estes últimos. Colha pedido, protocolo, resposta ou omissão, datas, justificativa clínica do cirurgião-dentista habilitado, alternativas, orçamento e despesas comprovadas. Proteja dados clínicos e de menores.
2. COBERTURA. Confronte o procedimento exato com Lei 9.656/1998, especialmente art. 12, IV, contrato e rol/Anexos/DUT vigentes na data pertinente e no segmento odontológico. Separe procedimento de técnica/material específico, estética de finalidade terapêutica, e suporte hospitalar de honorários e materiais odontológicos. Não conclua que ausência de finalidade estética basta para cobertura. Implante, prótese, periodontia e ortodontia exigem análise individual: extração coberta não prova automaticamente cobertura de toda reabilitação. Não use lista desatualizada como certificação do rol atual. Para contrato antigo não adaptado, fundamente o regime temporal próprio.
3. EXTRARROL. Se a pretensão depender do art. 10, §13, examine a interpretação vinculante da ADI 7265/STF, sua atualidade e eventual disciplina temporal: requisitos cumulativos de prescrição por profissional assistente; ausência de negativa expressa da ANS e de análise pendente de proposta de atualização do rol; inexistência de alternativa adequada no rol para o paciente; evidência científica de alto nível demonstrando eficácia e segurança; registro na Anvisa. Examine a pertinência regulatória deste último ao objeto concreto, sem presumir registro nem dispensá-lo por conta própria. Não use a antiga fórmula alternativa de mera eficácia OU ausência de substituto. Documente requerimento prévio e negativa, demora irrazoável ou omissão; o ônus dos requisitos é do autor. Na fundamentação judicial, examine legalidade do ato da ANS sem substituir mérito técnico; preveja consulta prévia ao NATJUS quando disponível, ou a expertise técnica, vedada conclusão fundada somente em laudo particular. Se deferido, requerer comunicação à ANS para avaliar incorporação. Não confunda negativa da operadora com negativa regulatória da ANS.
4. PREEXISTÊNCIA E CARÊNCIA. Separe carência, cobertura parcial temporária, exclusão de procedimento e alegação de fraude. Não diga que a recusa por preexistência é válida somente porque houve triagem ou informação. Art. 11 e regulamentação aplicável exigem exame do conhecimento prévio, prova a cargo da operadora, limites temporais e procedimento próprio. A Súmula 609/STJ impede automatismo baseado em preexistência sem exames prévios ou prova de má-fé; harmonize com a RN pertinente, inclusive vedação de alegar omissão quando a operadora realizou exame/perícia para admissão. Não transplante CPT de outro segmento para qualquer tratamento dental nem presuma fraude. Consulte texto regulatório consolidado e normas supervenientes, não minuta de alteração.
5. TUTELA. Para art. 300/CPC, individualize probabilidade do direito, perigo concreto e reversibilidade; prescrição e recusa sozinhas não bastam. Tratamento necessário não é sinônimo de emergência. Defina obrigação, prestador/rede quando cabível, prazo clinicamente justificado e multa proporcional segundo art. 537; depósito é alternativa a fundamentar, não consequência automática. Tutela de evidência requer hipótese própria do art. 311, sem exigir perigo como requisito geral.
6. REPARAÇÃO E PEDIDOS. Formule autorização/custeio apenas na extensão demonstrada. Reembolso exige pagamentos, nexo, cobertura e análise de rede, urgência, impossibilidade de utilização e regras contratuais/legais; diferencie art. 12, VI, de reparação por recusa ilícita e não prometa restituição integral em toda escolha particular. Dano moral depende da situação concreta e repercussão juridicamente relevante, sem tarifa ou presunção para toda negativa. Não duplique custeio e reembolso do mesmo gasto. Encargos devem observar natureza, termo inicial e direito intertemporal, inclusive Lei 14.905/2024 quando aplicável, sem cumular indevidamente índices.
7. ESTRUTURA. Endereçamento/competência, legitimidade, fatos cronológicos, fundamento de cobertura com tabela procedimento/norma/prova, análise da negativa e contrapontos, tutela se sustentada, pedidos individualizados, provas e valor da causa. Justifique rito e eventual perícia; não indique JEC só pelo valor. Justiça gratuita, custas e honorários dependem do regime e requisitos atuais, não declaração universal. Ao final indique fontes oficiais, datas e pontos não confirmados. Não divulgue prontuário além do necessário. Não produza parecer de cobertura garantida sem verificar o procedimento e o contrato concretos.

## Dicas

• Confira produto, segmentação, data e rol/DUT aplicáveis antes de tratar a negativa como abusiva; necessidade clínica não cobre automaticamente implantes, próteses ou aparelhos.
• Preserve protocolo, resposta, prescrição fundamentada, alternativas e orçamento. CID e dados clínicos devem ser usados conforme pertinência e sigilo, não como condição universal inventada.
• Autogestão, contrato antigo, cartão de desconto e atendimento particular exigem regimes distintos.
• Para extrarrol, examine todos os requisitos e deveres da ADI 7265, sem limitar a prova ao laudo do dentista.
• Preexistência não autoriza recusa automática: confronte art. 11, Súmula 609 e norma regulatória aplicável, distinguindo CPT de carência e de fraude.
• Urgência, reembolso, dano moral e multa precisam de fundamento próprio. Registre lacunas; não anuncie auditoria integral da regulação ANS nem conclusão clínica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
