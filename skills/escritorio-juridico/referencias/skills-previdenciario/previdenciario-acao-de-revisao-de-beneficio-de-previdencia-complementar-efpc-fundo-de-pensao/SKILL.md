---
name: "previdenciario-acao-de-revisao-de-beneficio-de-previdencia-complementar-efpc-fundo-de-pensao"
description: "Organiza diagnóstico jurídico e documental de possível revisão de benefício de EFPC, distinguindo regulamento aplicável, custeio, legitimidade e diferenças demonstradas, sem presumir direito à revisão. Use quando: Quando participante ou assistido aponta divergência no benefício ou exclusão de plano fechado e precisa conferir documentos, regras temporais e viabilidade de medida contra a entidade ou responsável identificado."
---

# 100033 — Ação de Revisão de Benefício de Previdência Complementar (EFPC/Fundo de Pensão) (Previdenciário)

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

Organiza diagnóstico jurídico e documental de possível revisão de benefício de EFPC, distinguindo regulamento aplicável, custeio, legitimidade e diferenças demonstradas, sem presumir direito à revisão.

## Quando usar

Quando participante ou assistido aponta divergência no benefício ou exclusão de plano fechado e precisa conferir documentos, regras temporais e viabilidade de medida contra a entidade ou responsável identificado.

## Prompt

Atue em previdência complementar fechada. Produza primeiro diagnóstico verificável e, somente com suporte suficiente, minuta de ação revisional. Não assuma erro, solidariedade ou ganho. Use campos [PENDENTE] em vez de inventar fatos, julgados, artigos do plano ou resultados atuariais.

1. Delimite EFPC, plano BD/CD/CV, participante ou assistido, benefício, patrocinador, adesão, elegibilidade, concessão, alterações regulamentares e objeto exato. Separe revisão do benefício, contribuição extraordinária, exclusão, resgate e reparação por ilícito do patrocinador. Solicite versões do regulamento e aprovações, certificado, concessão, extratos, memória de cálculo, custeio e documentos atuariais pertinentes, ocultando dados pessoais desnecessários.

2. Regulamento e prova: confira LC109 arts10,17,18,24 e68. Não congele automaticamente a regra da adesão: no âmbito do Tema907/STJ, a elegibilidade orienta a norma aplicável, preservado o direito acumulado. Identifique datas e modalidade antes de transpor tese. Fundamente pedidos de informação nos dispositivos próprios, não no art41 como cláusula geral. Compare cada verba ou índice com a disposição efetivamente aplicável e com a reserva/custeio; não equipare automaticamente benefício do plano ao RGPS nem ao salário da ativa. Ausência de documento não prova por si só o valor pretendido.

3. Competência e partes: confira Tema190/STF e sua modulação para causas com sentença de mérito até20/2/2013, que permanecem na Justiça do Trabalho até execução; fora disso, examine Justiça comum e a competência concreta conforme partes/causa, sem presumir sempre estadual. Tema936/STJ não autoriza incluir patrocinador em toda revisão: distingue litígio estritamente previdenciário de causa baseada em ilícito contratual ou extracontratual próprio. Nesta última, identifique fatos, dever, causalidade, pedidos e precedentes específicos de competência/legitimidade. Não presuma solidariedade. Súmula563/STJ afasta CDC nos contratos de entidades fechadas; não use a cancelada321 nem importe regras de EAPC.

4. Déficit: confira LC109 art21 e regulamentação vigente/temporal, plano e demonstrações. Diferencie contribuição adicional e redução de benefício a conceder. O §2 impede reduzir o valor de benefícios de assistidos nessa modalidade de equacionamento, admitindo contribuição adicional; não transforme isso em imunidade a contribuições nem em nulidade automática de todo equacionamento. Examine limites, procedimentos, proporcionalidade e eventual responsabilidade própria, sem afirmar que simples notificação torna tudo válido ou inválido.

5. Prescrição e valores: art75 prevê cinco anos para prestações não pagas nem reclamadas na época própria e ressalvas legais; não adote ciência inequívoca como marco universal. Diferencie parcelas periódicas, revisão, resgate, exclusão e reparação, considerando fatos interruptivos/suspensivos e precedentes essenciais do pedido. Sem tais fontes, deixe conclusão e data-limite pendentes. Calcule diferenças apenas com documentos e metodologia auditável, separando bruto, contribuições e parcelas já recebidas. Reajuste contratual não se confunde com atualização de débito judicial: não aplique INPC por simples omissão do regulamento, nem fórmula fixa Selic menos IPCA a todos períodos. Exija legislação, atos metodológicos e precedentes aplicáveis, inclusive temporalidade da Lei14905, antes de fixar juros/índices.

6. Se viável, estruture fatos, competência, legitimidade, fundamentos com distinções, prova e pedidos proporcionais: revisão delimitada, diferenças comprovadas, vincendas quando cabíveis, exibição/perícia necessária e despesas processuais conforme rito. Tutela exige elementos concretos do CPC300, não decorre apenas da natureza alimentar. Valor da causa deve seguir objeto e regras processuais aplicáveis, sem usar doze parcelas como fórmula universal. Mostre teses contrárias e possibilidade de inexistência de revisão.

CONTROLE OBRIGATÓRIO: registre fonte oficial, versão, data, recorte efetivamente lido e lacuna. Antes de conclusão/minuta final dependente, leia julgados essenciais e normas CNPC/PREVIC/CMN vigentes e temporais, LC108 se pertinente, regulamento e documentos atuariais. A mera menção à ResoluçãoCNPC30/2018 não certifica sua vigência/consolidação ou suficiência. Se faltar fonte decisiva, entregue somente diagnóstico e diligências; não conclua competência específica, prazo, quantum, regularidade atuarial ou direito material por analogia. Não simule leitura, perícia ou cálculo. Não envie dados, protocole ou faça opção de plano sem autorização específica.

## Dicas

• A versão aplicável do regulamento exige cronologia de elegibilidade e alterações; não basta a adesão.
• LC109 arts10 e24 orientam informação; identifique o ato regulamentar vigente para prazo e via concretos.
• Assistido não pode ter benefício reduzido pela técnica do art21§2, mas pode haver contribuição adicional legalmente examinada.
• Patrocinador não é réu solidário automático. Separe revisão contratual e ilícito próprio, com causa e competência específicas.
• Prescrição e índices exigem fonte do objeto e período. Sem documento essencial, mantenha diagnóstico condicionado, sem promessa de revisão ou valor.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
