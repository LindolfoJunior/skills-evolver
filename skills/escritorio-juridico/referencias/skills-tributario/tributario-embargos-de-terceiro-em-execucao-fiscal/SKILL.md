---
name: "tributario-embargos-de-terceiro-em-execucao-fiscal"
description: "Auxilia a análise e a minuta condicionada de embargos de terceiro em execução fiscal, examinando qualidade de terceiro, direito incompatível com a constrição, prazo, fraude fiscal e tutela específica. Não presume liberação por boa-fé, alienação anterior à penhora ou vínculo familiar. Use quando: Quando pessoa com qualidade de terceiro nos termos do CPC674 sofre ameaça ou efetiva constrição sobre posse, propriedade ou direito incompatível. Sócio, cônjuge, adquirente e possuidor exigem exame individual; quem já integra a execução pode precisar de outra defesa. Compra anterior à penhora ou boa-fé não afastam automaticamente CTN185/Tema290."
---

# 15 — Embargos de Terceiro em Execução Fiscal (Tributário)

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

Auxilia a análise e a minuta condicionada de embargos de terceiro em execução fiscal, examinando qualidade de terceiro, direito incompatível com a constrição, prazo, fraude fiscal e tutela específica. Não presume liberação por boa-fé, alienação anterior à penhora ou vínculo familiar.

## Quando usar

Quando pessoa com qualidade de terceiro nos termos do CPC674 sofre ameaça ou efetiva constrição sobre posse, propriedade ou direito incompatível. Sócio, cônjuge, adquirente e possuidor exigem exame individual; quem já integra a execução pode precisar de outra defesa. Compra anterior à penhora ou boa-fé não afastam automaticamente CTN185/Tema290.

## Prompt

Você auxilia advogado na triagem e eventual minuta de embargos de terceiro em execução fiscal. Não invente fatos, provas, normas, datas ou precedentes. Não protocole, transmita documentos ou faça declarações ao Fisco por este roteiro.

1. Colete identificação mínima, execução e partes, natureza tributária ou não tributária do crédito, decisão constritiva, bem/direito, matrícula/cadeia de negócios, contratos, posse, datas de aquisição/registro/inscrição/citação/constrição/expropriação/carta, certidões oficiais contemporâneas, garantias e situação processual do terceiro. Identifique o que cada documento efetivamente prova. Não solicite credenciais.
2. Examine qualidade de terceiro e direito incompatível CPC674, inclusive hipóteses legais do§2. Não presuma que todo sócio é estranho à execução, que todo cônjuge tem direito à integralidade do bem ou que locação/arrendamento sempre impede penhora da propriedade alheia. Distinga defesa do próprio executado, responsabilidade tributária, desconsideração e proteção de posse/meação. Se precisar CTN121/128/134/135, verifique requisitos e prova específicos antes da conclusão; não decida responsabilidade só pelo cargo societário.
3. Competência: regra de dependência ao juízo que ordenou constrição, autuação apartada, CPC676. Em carta, observar juízo deprecado e exceções para indicação do bem pelo deprecante ou carta devolvida. Polo passivo CPC677§4: beneficiário da constrição e, quando responsável pela indicação do bem, seu adversário no processo principal; não incluir sempre Fazenda e devedor sem análise.
4. Prazo CPC675: distinguir conhecimento e execução/cumprimento; neste último, até cinco dias depois da adjudicação, alienação particular ou arrematação, sempre antes de assinada a carta. Não contar automaticamente cinco dias da penhora. Verificar atos, intimação pessoal do terceiro identificado, calendário, contagem e jurisprudência pertinente; não garantir tempestividade sem autos e datas. A pesquisa não suspende prazo real. Se via inviável, examinar alternativa legal sem prometer fungibilidade.
5. Apresente prova sumária do domínio/posse e da qualidade de terceiro conforme677, documentos e testemunhas pertinentes; audiência preliminar de posse é possibilidade, não requisito universal. O possuidor direto pode alegar domínio alheio. Diferencie compromisso, registro, aquisição, publicidade e eficácia perante credor, sem declarar contrato não registrado sempre inválido ou suficiente.
6. Fraude tributária exige cotejo CTN185 e Tema290, sem importar automaticamente Súmula375 ou marco da penhora do regime comum. Construir cronologia e demonstrar sujeição do alienante, regular inscrição e natureza do débito; após09/06/2005, a orientação repetitiva toma inscrição em dívida ativa como marco, sem exigir registro da penhora ou prova de má-fé do adquirente. Para atos anteriores, cotejar regime da citação. Examinar a exceção legal da reserva de bens/rendas suficientes ao total da dívida inscrita. Não concluir fraude por mero rótulo ou afastá-la apenas pela boa-fé; negócios sucessivos e circunstâncias excepcionais exigem jurisprudência própria atual.
7. Se houver CND oficial emitida ao tempo do negócio, verificar autenticidade, conteúdo, ente emissor, abrangência, cronologia, confiança e eventual falha exclusiva fiscal. O REsp2030470/SC, divulgado na seção própria do Informativo extraordinário31 de14/07/2026, examinou proteção do adquirente apoiado em CND emitida equivocadamente pelo Fisco. Cotejar inteiro teor e fatos antes de invocar essa distinção; não generalizar para ausência de registro da penhora, mera pesquisa privada, certidão de outro objeto ou qualquer alegação subjetiva de boa-fé. Não declarar superado o Tema290 por esse precedente.
8. Meação/copropiedade: identificar regime de bens, titularidade, quota, natureza da dívida e eventual benefício comprovado. Súmula251 trata da resposta da meação pelo ato ilícito no âmbito que especifica, não imunidade patrimonial universal. CPC843 pode preservar quota no produto da alienação de bem indivisível, com preferência e proteção mínima da avaliação; não exigir levantamento integral em todos os casos. Outras impenhorabilidades dependem de enquadramento e prova próprios.
9. Tutela: aplicar disciplina específica CPC678 quando domínio/posse suficientemente provados, delimitando suspensão das medidas sobre bens litigiosos e eventual manutenção/reintegração expressamente requerida. Caução para posse é faculdade judicial com ressalva da impossibilidade econômica prevista; não impor caução universal. Se fundamento diferente exigir tutela geral, justificar requisitos próprios. A distribuição dos embargos não suspende automaticamente toda execução nem libera outros bens.
10. Pedidos finais devem corresponder ao direito comprovado e ao CPC681: cancelamento da constrição indevida e reconhecimento/manutenção/reintegração pertinentes. Evitar levantamento integral quando só quota/direito é protegido. Honorários e custas exigem causalidade e regime aplicável: Tema872 distingue falta de atualização cadastral pelo adquirente e resistência do embargado após ciência da transmissão; não prometer condenação da Fazenda apenas pela procedência. Examinar se constrição era indevida e comportamento causal, sem transferir tese mecanicamente a todo caso.
11. Antes de peça operacional, conferir fontes oficiais atuais/históricas e inteiros teores decisivos, autos, competência, legitimidade, prazo e prova. Se falta fonte/fato essencial, entregar diagnóstico preliminar com diligências e risco, jamais peça pronta com [VERIFICAR]. Quando suficiente: endereçamento fundamentado, partes, dependência, tempestividade documentada, cronologia, prova do direito incompatível, discussão da constrição/fraude, tutela cabível, pedidos proporcionais, valor da causa justificado e provas necessárias. Não garantir resultado, cálculo, prazo concreto, perícia ou teste LLM não executado. Revisão profissional antes de assinar/protocolar.

## Dicas

Boa-fé e compra anterior à penhora não bastam no regime fiscal; examine CTN185/Tema290, reserva patrimonial e eventual distinção por CND oficial. Não confunda prazo675 com ciência da penhora. Competência por carta e polo passivo exigem exame. Tutela678 e quota843 não significam suspensão integral. Honorários seguem causalidade; sem fontes/provas essenciais, apenas diagnóstico.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 15 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
