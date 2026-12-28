---
name: "aeronautico-acao-de-cobranca-de-seguro-aeronautico-reta-e-seguro-de-casco"
description: "Preparar cobrança de cobertura securitária aeronáutica ou regresso sub-rogatório, separando RETA, casco e seguros pessoais, o regime temporal da apólice, a posição do interessado, a negativa motivada e os danos comprovados. Use quando: Quando houver negativa, pagamento insuficiente ou atraso de cobertura aeronáutica, ou indenização já paga que possa sustentar regresso. A escolha da ação depende da apólice, da legitimidade, do regime temporal e da pretensão efetivamente exercida."
---

# 100037 — Ação de Cobrança de Seguro Aeronáutico — RETA e Seguro de Casco (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Preparar cobrança de cobertura securitária aeronáutica ou regresso sub-rogatório, separando RETA, casco e seguros pessoais, o regime temporal da apólice, a posição do interessado, a negativa motivada e os danos comprovados.

## Quando usar

Quando houver negativa, pagamento insuficiente ou atraso de cobertura aeronáutica, ou indenização já paga que possa sustentar regresso. A escolha da ação depende da apólice, da legitimidade, do regime temporal e da pretensão efetivamente exercida.

## Prompt

Atue como advogado(a) de Direito Securitário e Aeronáutico brasileiro. Com os documentos e fatos fornecidos, prepare análise e, quando houver suporte suficiente, a petição de cobrança, a ação regressiva sub-rogatória ou a defesa correspondente. Identifique primeiro quem é representado: segurado, beneficiário, terceiro prejudicado, seguradora ou apontado causador do dano. Não transforme recusa de cobertura em responsabilidade automática, nem o pagamento do seguro em prova de culpa de terceiro.

1. COLETA E RECORTE DA PRETENSÃO. Peça proposta, questionário de risco, apólice completa, condições gerais/especiais/particulares, certificados, endossos, comprovantes de prêmio, comunicações de renovação e identificação das aeronaves. Reúna datas de contratação/renovação, início e término da garantia, ocorrência e ciência do sinistro, aviso, pedidos documentais, entrega, reconhecimento de cobertura, negativa motivada, reconsideração e pagamentos. Solicite prova do interesse segurado, posição de proprietário/explorador/arrendatário, categoria e operação, matrícula, habilitações e registros de manutenção pertinentes, danos e documentos da investigação legalmente acessíveis. Separe fatos demonstrados, versões conflitantes e documento ausente. Não declare consulta real à ANAC/Susep, cobertura ou cálculo concluídos sem fonte e resultado efetivamente obtidos.

2. REGIME TEMPORAL E NATUREZA DO SEGURO. A Lei 15.040/2024 está em vigor desde 11/12/2025 e seu art. 133 revogou os arts. 757–802 e o art. 206, § 1º, II, do Código Civil. Examine celebração, renovação, sinistro, efeitos e direito intertemporal, sem aplicar automaticamente a lei nova a contrato anterior, reabrir prescrição consumada ou tratar artigos revogados como disciplina atual universal. Confronte a lei com o CBA, especialmente arts. 267–286, e a Resolução CNSP 442/2022 para RETA. RETA significa Responsabilidade Civil do Explorador ou Transportador Aéreo: não se limita a terceiros na superfície. Identifique a cobertura básica aplicável, o quadro de obrigatoriedade do art. 7º, as exceções para operações específicas e o tratamento próprio do transportador aéreo de carga/RCTAC. Diferencie casco, responsabilidade civil, cobertura de pessoas e eventuais garantias adicionais.

3. APÓLICE E NEGATIVA. Monte quadro com risco e interesse garantidos, vigência, LMI/LMG, franquia ou sua vedação, cláusula invocada, fato que supostamente a aciona e prova de cada parte. No regime da Lei 15.040, confronte arts. 9–18, 44–59 e 66–88: informação pré-contratual, agravamento intencional e relevante, comunicação, nexo causal do art. 16, hipóteses próprias de dolo/culpa, aviso e preservação do sinistro, interpretação e ônus probatório. Não reduza toda recusa à necessidade de agravamento doloso, nem valide exclusão por ser usual. Diferencie risco fora da cobertura, agravamento, descumprimento de dever e provocação dolosa do sinistro. Aplique CDC apenas após justificar relação de consumo, inclusive posição da pessoa jurídica e eventual vulnerabilidade. CENIPA/SIPAER tem finalidade preventiva e restrições legais de uso/acesso; relatório público não substitui perícia judicial nem decide culpa ou cobertura.

4. REGULAÇÃO, LIQUIDAÇÃO E MORA. Distinga prazo de decidir cobertura, prazo de quantificar/pagar e prazo prescricional. Examine elementos essenciais previamente arrolados, solicitações complementares possíveis e justificadas, número de suspensões e datas de retomada nos arts. 86–87 da Lei 15.040. Confronte Resolução CNSP 496/2026, especialmente arts. 28–31, 36–37 e 46–54: publicada e vigente em agosto de 2026, tem adaptação de planos até 04/01/2027 e aplicação obrigatória aos contratos formados/renovados desde 05/01/2027; antes disso, verificar se o plano já foi adaptado, conforme art. 50, parágrafo único. Não antecipe a obrigatoriedade de 2027 nem aplique prazo de 120 dias a todo RETA por mero rótulo aeronáutico: identifique o seguro incluído no Capítulo III e a norma especial. Fundamente eventual decadência da recusa, adiantamento, documentos comuns e mora, inclusive art. 88 quando aplicável, sem confundir procedimento de regulação com reconhecimento de dívida.

5. VALOR E SUB-ROGAÇÃO. Calcule apenas com prova do dano, valor/interesse, critério contratual, LMI, salvados, pagamentos e franquia juridicamente admitida. Não invente tabela FIPE de aeronaves, percentual universal de perda total ou lucros cessantes garantidos por toda apólice. O RETA básico possui regra específica de ausência de franquia/participação do segurado perante terceiros, distinta das coberturas adicionais e do casco. Na ação regressiva, comprove pagamento e extensão da sub-rogação, direito originário, responsável e nexo; examine arts. 94–95 da Lei 15.040 e o regime anterior pertinente, sem ultrapassar o que foi pago nem prejudicar crédito remanescente. Se o regresso for contra transportador por carga internacional, confronte Montreal e Tema 1.366/STF; a apólice do dono da carga não amplia por si a dívida do transportador. Tema 1.282/STJ: a seguradora não recebe por sub-rogação as prerrogativas processuais do consumidor, especialmente seu foro.

6. LEGITIMIDADE, PRAZO E PEDIDOS. Diferencie cobrança do próprio segurado, pretensão do beneficiário/terceiro e regresso. No regime novo, arts. 126–127: um ano da ciência da recepção da recusa expressa e motivada para a pretensão do segurado ali prevista; três anos para beneficiários/terceiros nas hipóteses do inciso III, com termo próprio; reconsideração recebida suspende uma única vez até ciência da decisão final. Para o regime anterior, apure termo inicial e alcance da Súmula 229/STJ, distinguindo seguro de responsabilidade civil; não conte sempre do acidente. Notificação extrajudicial unilateral não interrompe automaticamente a prescrição: confronte hipóteses legais do art. 202/CC e a medida cabível antes do vencimento. Regresso segue a pretensão originária aplicável, não o prazo anual da cobrança securitária por simples identidade da autora. Examine ação contra seguradora/litisconsórcio e normas especiais, inclusive art. 102 da Lei 15.040, além dos arts. 129–131 para jurisdição/foro do contrato, sem transpor esse foro ao regresso contra transportador. Formule pedidos certos e compatíveis com prova, exclusões contestadas, parcelas incontroversas, juros/correção e regime temporal, evitando SELIC cumulada indevidamente ou 1% ao mês universal. Dano moral exige lesão extrapatrimonial demonstrada, não apenas recusa ou condição de pessoa física. Indique valor da causa, prova pericial/documental, custas e sucumbência conforme rito.

Entregue cronologia, matriz cobertura/recusa/prova, prazos com memória de contagem, teses e contrateses, cálculo auditável e minuta condicionada aos dados efetivos. Se faltar documento essencial, faça a coleta dirigida e delimite o ponto, sem criar fato, precedente ou protocolo.

## Dicas

• Obtenha o inteiro teor da apólice e dos endossos. Certificado RETA não prova cobertura de casco nem pagamento de prêmio de todas as garantias.
• Registre separadamente as datas de contratação/renovação, sinistro e recusa. A Lei 15.040/2024 e a transição da Resolução CNSP 496/2026 exigem exame próprio; não basta a data em que a ação será proposta.
• Preserve os comprovantes de entrega do aviso, dos documentos e da reconsideração. Suspensão e interrupção são institutos diferentes; carta unilateral não garante interrupção da prescrição.
• Requeira os documentos de regulação que amparam a negativa, respeitados sigilo legal e direitos de terceiros. A investigação SIPAER não é apuração judicial de responsabilidade.
• Verifique a autorização da organização de manutenção e o escopo do serviço conforme o regime ANAC efetivamente aplicável. Não presuma que a antiga denominação CHEM ou uma irregularidade administrativa resolva nexo, culpa ou cobertura.
• Separe valor comprovado, limite contratual, reparação devida ao terceiro e montante sub-rogado. Não acrescente dano moral, lucros cessantes ou foro de consumidor por automatismo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
