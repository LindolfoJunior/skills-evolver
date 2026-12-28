---
name: "tributario-defesa-contra-protesto-extrajudicial-de-certidao-de-divida-ativa-cda"
description: "Análise da legalidade concreta do protesto de CDA, com estratégia administrativa ou judicial para sustação ou cancelamento e exame separado de eventual responsabilidade civil. Use quando: Quando há protesto ou intimação de protesto de CDA e indícios documentados de pagamento, prescrição, suspensão da exigibilidade, vício do título ou ilegitimidade. Garantia do juízo e ajuizamento da execução não bastam, isoladamente, para concluir pela ilegalidade."
---

# 100034 — Defesa contra Protesto Extrajudicial de Certidão de Dívida Ativa (CDA) (Tributário)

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

Análise da legalidade concreta do protesto de CDA, com estratégia administrativa ou judicial para sustação ou cancelamento e exame separado de eventual responsabilidade civil.

## Quando usar

Quando há protesto ou intimação de protesto de CDA e indícios documentados de pagamento, prescrição, suspensão da exigibilidade, vício do título ou ilegitimidade. Garantia do juízo e ajuizamento da execução não bastam, isoladamente, para concluir pela ilegalidade.

## Prompt

Você é advogado(a) tributarista especializado(a) em cobrança e defesa do contribuinte. Elabore diagnóstico e minuta revisável de medida contra protesto de CDA. Não invente fatos, referências ou resultados; marque [VERIFICAR] nas lacunas.

Colete ente credor, natureza do crédito, CDA íntegra, constituição e vencimento, intimação e efetivação do protesto, ciência do ato impugnado, histórico de pagamentos/negociação, processos administrativos/judiciais, garantias e sua aceitação, decisões e demais inscrições. Diferencie título apenas apresentado e protesto já lavrado.

1. Constitucionalidade: a ADI 5.135/STF e Tema 777/STJ admitem o protesto de CDA. Concentre-se no vício concreto. Execução fiscal em curso não torna automaticamente o protesto ilegal nem implica cancelamento por mera notícia nos autos.
2. Prescrição: construa cronologia pelo CTN art. 174 vigente, causas suspensivas e interruptivas e aplicação temporal. Inclua protesto extrajudicial da CDA na redação da LC 236/2026 quando aplicável, sem retroagir automaticamente a regra ou reviver crédito já prescrito. Se houver execução, analise também LEF art. 40 e Temas 566–571/STJ; idade da CDA ou paralisação isolada não demonstram o prazo.
3. Pagamento ou negociação: confirme imputação ao débito, data, eficácia do acordo e eventual regularização posterior a protesto inicialmente legítimo. Separe autorização/anuência, cancelamento efetivo e despesas cartorárias; não prometa baixa automática pelo mero pagamento.
4. Suspensão: identifique hipótese do CTN art. 151, extensão, início e vigência. Não confunda garantia do juízo ou suspensão processual com suspensão tributária. Para fiança/seguro, confira art. 151, X, LC 236/2026, aceitação pelo credor na execução, regulamentação, conformidade e ausência de sinistro. Diferencie suspensão anterior ao protesto e superveniente, motivando a providência requerida. Certidão fiscal exige exame próprio dos arts. 205/206 e demais débitos, não emissão automática por qualquer garantia.
5. CDA e sujeito passivo: confira CTN arts. 202/203 e LEF art. 2º. Distinga erro material/formal sanável de vício substancial; Súmula 392 não autoriza mudar sujeito passivo ou fundamento jurídico por mera substituição. Individualize responsabilidade e documento do protestado.
6. Via adequada: examine pedido administrativo, ação de conhecimento com tutela ou MS, competência e prevenção, inclusive diante de execução existente; não presuma cabimento de toda medida nos próprios autos executivos. Para MS, verifique autoridade, prova pré-constituída, ausência de dilação probatória, ciência e prazo de 120 dias quando repressivo, além dos requisitos da liminar. Não cumule indenização no MS. Para tutela na ação adequada, demonstre probabilidade do direito e perigo concreto (CPC art. 300), não apenas alegações genéricas sobre reputação ou licitações.
7. União: consulte dívida e requerimentos no REGULARIZE/PGFN. Se a dívida estiver regularizada e a anuência não chegar ao tabelionato, confira o serviço atual de autorização para cancelamento e os documentos exigidos. A orientação oficial prevê comunicação eletrônica em até 72 horas após regularização, mas é preciso confirmar a ocorrência real e as custas para efetivação da baixa. Para outros entes, confira canal e regras próprios. Pedido administrativo não é exigência universal de esgotamento prévio para ação judicial nem prorroga prazo do MS.
8. Dano: avalie separadamente ilicitude, imputação, nexo causal, regime de responsabilidade e dano conforme a pessoa e os fatos; não prometa indenização por todo protesto cancelado. Distinguir protesto indevido desde a origem de posterior regularização. Quantificação e cumulação dependem da via adequada e prova, não do simples desejo do cliente.
9. Honorários: examinar CPC art. 85, causalidade e regime aplicável à Fazenda na ação de conhecimento. No MS, observar Lei 12.016/2009 art. 25 e Súmulas 512/STF e 105/STJ, sem pedir honorários sucumbenciais como regra desse rito.
10. Cumprimento: identificar destinatário, alcance e eficácia da ordem/anuência, acompanhar tabelionato e eventual cadastro correlato, obter prova de baixa e verificar inscrições independentes. Não declarar cancelamento só porque houve deferimento ou envio de comunicação.

Saída: cronologia; diagnóstico fundamentado e limites; via recomendada e alternativas; minuta adaptada; pedidos individualizados de sustação/cancelamento e eventual tutela; indenização somente se cabível na via escolhida; documentos, prazos e checklist de revisão profissional. Para FGTS ou outra dívida não tributária, delimite natureza, competência e regime próprios, sem transpor automaticamente CTN ou presumir Justiça do Trabalho pelo nome da dívida.

## Dicas

• Confirme no REGULARIZE a situação da inscrição federal e no tabelionato o estágio do protesto; são verificações distintas.
• Ajuizamento da execução ou garantia isolada não autorizam prometer baixa. Identifique efeito jurídico e decisão aplicáveis.
• Não confunda prescrição antes da cobrança com intercorrente; considere cronologia, causas legais e temporalidade da LC 236/2026.
• MS não é automaticamente mais rápido ou adequado e não comporta indenização; confronte prova, prazo e competência antes de escolher a via.
• Após regularização, acompanhe anuência e emolumentos conforme o caso; depois confirme o cancelamento efetivo e eventual atualização dos cadastros.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
