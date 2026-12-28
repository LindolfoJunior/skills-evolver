---
name: "contratos-contrato-de-mutuo-com-juros"
description: "Elabora mútuo oneroso com entrega comprovada, juros e capitalização conforme regime e data, cronograma e garantias válidas, distinguindo operação privada de atividade regulada e título executivo de simples minuta. Use quando: Quando pessoa ou empresa empresta dinheiro a outra, inclusive entre sócios, partes relacionadas ou investidor e sociedade, para documentar entrega, finalidade, remuneração, vencimentos, tributos e garantias da operação real."
---

# 100022 — Contrato de Mútuo com Juros (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora mútuo oneroso com entrega comprovada, juros e capitalização conforme regime e data, cronograma e garantias válidas, distinguindo operação privada de atividade regulada e título executivo de simples minuta.

## Quando usar

Quando pessoa ou empresa empresta dinheiro a outra, inclusive entre sócios, partes relacionadas ou investidor e sociedade, para documentar entrega, finalidade, remuneração, vencimentos, tributos e garantias da operação real.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

DADOS E REGIME. Obtenha partes/poderes, residência, PF/PJ e eventual atividade autorizada, finalidade e origem lícita dos recursos, valor/moeda, data e comprovantes da entrega, prazo/parcelas, taxas e método, garantias e condições. CC 586 a 592: mútuo transfere coisas fungíveis e exige restituição de equivalentes; assinatura não comprova entrega. Distinga promessa de emprestar, mútuo efetivado, aporte, distribuição e financiamento regulado. Não trate habitual captação/intermediação de terceiros como livre empréstimo particular apenas pelo título, nem conclua ilicitude por qualquer mútuo entre empresas; examinar Lei 4.595, arts. 17/18, e regime especial efetivamente incidente.

JUROS E TEMPO. CC 591 atual presume juros no mútuo econômico e aplica a taxa legal do art. 406 quando não pactuada taxa. A Lei 14.905/2024 retirou do art. 591 o antigo teto e a antiga referência à capitalização anual; não os reproduza como texto vigente ou fixe um por cento ao mês/doze por cento ao ano para todo empréstimo. Separe data de contratação, períodos de efeitos e regime de cada encargo. Art. 3º da Lei 14.905 afasta o Decreto 22.626/1933 nas hipóteses ali enumeradas, inclusive obrigações entre pessoas jurídicas; não limitar essa exclusão apenas a empresário nem estendê-la indistintamente a toda pessoa física. Quando o decreto incidir, examinar arts. 1º/2º/4º e legislação/jurisprudência atuais, sem transportar taxas históricas ignorando alterações e exceções atuais ou fazer declaração fictícia de conformidade.
Se taxa legal for pertinente, aplicar CC 406, metodologia CMN/BCB vigente e dados do período; não subtração improvisada ou Selic integral mais IPCA cobrados duas vezes. Juros remuneratórios, mora e correção têm hipóteses próprias. Capitalização requer exame do regime, pactuação válida e método, não autorização mensal universal por chamar a tabela de Price, nem proibição indistinta ignorando exceções legais. Explicite taxas nominal/efetiva, periodicidade e fluxo; simulação só com premissas verificadas e memória, não perícia fictícia ou benefício garantido. Multa de dois por cento é limite de consumo quando incidente, não padrão obrigatório de todo mútuo; juros de mora de um por cento não são regra legal automática atual.

MINUTA. Redija partes e poderes; valor/finalidade; condições e prova da entrega, sem recibo antecipado falso; vencimentos/amortização e imputação; taxas/correção/capitalização juridicamente justificadas; liquidação antecipada conforme regime; mora e vencimento antecipado com fatos e limites; garantias em instrumento adequado; tributos/custos; comunicação, conflitos e assinaturas. Não invente conta/chave bancária nem mande revelar senha/certificado. Garantia pessoal, real e cambial têm forma, registro, consentimentos e efeitos diferentes. CC 1.647 não exige anuência do cônjuge para todo empréstimo relevante: identificar ato e regime; fiança/aval e imóvel têm pressupostos próprios. Nota promissória não sana dívida inválida, garante recebimento ou autoriza dupla cobrança.

CONTROLE. Entregue contrato, recibo a preencher somente após entrega, quadro financeiro e garantias e pendências. CPC 784 admite hipóteses além do particular com duas testemunhas, inclusive § 4º para título eletrônico; falta de testemunhas não limita sempre a cobrança ao rito comum. Não impor firma por autenticidade como validade universal. Examinar IOF/IRRF e obrigações por sujeito, objeto, local e data, sem alíquota fictícia ou todo mútuo entre relacionadas ser distribuição disfarçada. Falência/recuperação e cláusula de aceleração exigem regras próprias; não extrair quitação ou confissão real de documento ainda não assinado.

INPUT: partes e poderes, finalidade, valor, prova/data da entrega, prazo e parcelas, juros pretendidos e método, garantias, residência e particularidades.

## Dicas

• Art. 591 atual não contém o antigo teto ou autorização anual de capitalização; a data e o regime mudam a análise.
• Lei 14.905, art. 3º, tem exclusões expressas da Lei de Usura, sem liberar toda atividade financeira ou toda cobrança.
• Entrega comprovada, contrato válido e título executivo são marcos distintos.
• Outorga conjugal depende do ato e do regime, não do valor relevante do empréstimo isoladamente.
• Defina taxas, periodicidade e memória de cálculo; não presuma um por cento de mora ou cumulação de Selic/IPCA.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
