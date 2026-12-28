---
name: "consumidor-rescisao-de-consorcio-e-devolucao-das-parcelas-pagas"
description: "Análise e pedido de restituição em consórcio, conforme data e regime do grupo, modalidade de saída, contemplação, composição do crédito, prestação de contas e prescrição específica. Use quando: Quando o consorciado desistiu ou foi excluído do grupo e a administradora retém os valores ou condiciona a devolução a prazos e condições abusivos."
---

# 100012 — Rescisão de Consórcio e Devolução das Parcelas Pagas (Consumidor)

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

Análise e pedido de restituição em consórcio, conforme data e regime do grupo, modalidade de saída, contemplação, composição do crédito, prestação de contas e prescrição específica.

## Quando usar

Quando o consorciado desistiu ou foi excluído do grupo e a administradora retém os valores ou condiciona a devolução a prazos e condições abusivos.

## Prompt

Atue como advogado(a) de Direito do Consumidor e contratos de consórcio. Prepare análise e a peça solicitada, sem prometer restituição imediata, retenção fixa ou indenização.

COLETA OBRIGATÓRIA
Identifique administradora autorizada, grupo/cota, datas de constituição e adesão, contrato/aditivos, duração prevista e encerramento efetivo, tipo de bem/crédito, extrato completo separado por fundo comum, taxa administrativa, reserva, seguro e demais rubricas. Colete pedido de desistência/exclusão, comunicações, assembleias/sorteios, contemplação, disponibilidade e uso de crédito, prestação de contas e pagamentos/estornos. Verifique se é desistência ordinária, exclusão, dissolução, fraude/vício de consentimento ou inadimplemento da administradora, pois não são intercambiáveis.

REGIME E EXIGIBILIDADE
1. Identifique legislação temporal do grupo/contrato e transição. Tema 312/STJ (REsp 1.119.300/RS) estabelece devolução em até trinta dias do prazo contratual de encerramento, mas o julgamento repetitivo foi expressamente limitado ao regime da Lei 8.177/1991. Não transportá-lo automaticamente para qualquer contrato posterior. Para Lei 11.795/2008, examinar arts. 22–24 e 30–36, regulação BCB aplicável (inclusive Resolução 285/2023 e alterações, com âmbito temporal) e condições válidas do contrato. Art. 29 da Lei 11.795 foi vetado, não contém regra de exclusão.
2. Consorciado excluído não contemplado: o art. 30 assegura restituição do fundo comum pelo percentual amortizado do bem/serviço vigente na assembleia de contemplação, acrescido dos rendimentos na forma do art. 24, §1º. Não substituir essa fórmula por simples soma de carnês corrigida por índice arbitrário. Verifique contemplação para restituição e regras específicas de exclusão; se já contemplado, ou crédito utilizado, apurar o regime distinto. Fraude, arrependimento cabível ou resolução por falha da administradora exigem análise própria antes de impor espera ordinária ao excluído.
3. Encerramento não significa pagamento instantâneo universal: art. 31 prevê comunicação dentro de sessenta dias da última assembleia; art. 32 disciplina encerramento em até cento e vinte dias dessa assembleia, com ao menos trinta dias da comunicação e prestação de contas. Art. 36 prevê pagamento de recursos não procurados em até trinta dias corridos do comparecimento do titular. Identifique qual marco e obrigação efetivamente se aplicam; não some prazos mecanicamente nem utilize prazo máximo para postergar crédito já exigível.

DESCONTOS E CÁLCULO
4. Separe fundo comum, taxa, reserva, seguro, multa e valores eventualmente não procurados. Não há rol universal de apenas três descontos nem multa legal geral de 10%. Exija contrato, base legal, efetiva incidência e ausência de duplicidade. Súmula 538/STJ não impõe teto de 10% à taxa administrativa. AgInt no AREsp 2.267.326/PR, Quarta Turma, 04/12/2024: taxa e multa devidas pelo consorciado desistente incidem sobre parcelas efetivamente pagas, não valor total do contrato; conferir recorte e compatibilidade com fórmula legal e regulação vigente, inclusive antecipação de taxa e serviço efetivamente prestado. Não deduzir novamente da restituição do fundo comum rubrica já separada que nunca o integrou.
5. Multa depende de previsão válida e controle de abusividade, com exame dos prejuízos efetivamente causados ao grupo (CDC 53, §2º), não presunção de dano pela saída. Distinguir multa por exclusão, encargos moratórios e taxa administrativa, seus beneficiários e bases. Fundo de reserva não se destina somente à inadimplência: art. 27, §2º, permite finalidades contratuais, inclusive restituição a excluído; apurar uso regular e eventual saldo, sem retenção definitiva automática nem devolução antecipada fictícia. Seguro exige contratação/cobertura e comprovação próprias.
6. Súmula 35/STJ assegura correção na restituição, mas não fixa INPC/IPCA-E universal. Compatibilizar fórmula do art. 30, valor de referência e rendimentos com atualização devida, sem dupla correção. Juros de mora exigem obrigação exigível e marco correto, não necessariamente data da desistência ou citação. Examinar regime contratual/legal temporal inclusive Lei 14.905/2024 quando cabível; não cumular Selic integral com correção.

PRAZOS, VIAS E PROVA
7. Prescrição: no âmbito da Lei 11.795/2008, o art. 32, §2º, prevê cinco anos para pretensão do consorciado/excluído contra grupo/administradora e reciprocamente, contados da data de encerramento referida no caput. Apure data e prova; não aplicar dez anos do CC 205 ignorando a regra especial. Verificar incidência temporal, natureza de eventual pretensão distinta, suspensão/interrupção e precedentes pertinentes; não presumir que protocolo administrativo interrompe prazo. CDC 27 não rege indistintamente toda restituição contratual.
8. Extrajudicial: solicitar extratos, situação da cota e memória de cálculo; prazo proposto em notificação deve ser identificado como tal, não prazo legal universal de dez dias. Conferir canal oficial atual, competência e prazo do BCB/PROCON/Consumidor.gov.br; fiscalização não assegura ressarcimento individual nem superioridade estatística de um canal. Nenhum envio sem autorização.
9. Judicial: examinar requisitos de partes, matéria, prova e valor para JEC, não somente quarenta salários mínimos. Pedidos devem corresponder ao crédito exigível e fundamento da ação; eventual tutela de bloqueio exige pressupostos do CPC 300 e individualização de devedor/valor/patrimônio, respeitando segregação dos grupos, sem atingir indiscriminadamente recursos de terceiros. Dano moral não decorre só de atraso ou impacto patrimonial, nem possui gatilho universal de seis meses; demonstrar lesão extrapatrimonial concreta. Dobro do CDC 42 exige pagamento indevido e seus pressupostos, não qualquer desconto contestado.

SAÍDA
Entregue cronologia e regime aplicável, cálculo por rubrica com dados/fórmulas verificáveis e sem números inventados, prazo e marco fundamentados, prova faltante, riscos/contrateses e peça da modalidade solicitada. Indique fontes oficiais e recortes. Não invente precedente, circular ou regulamento vigente; falta de fonte decisiva deve ser explicitada antes de formular conclusão categórica.

## Dicas

• Art. 32, §2º, da Lei 11.795/2008 prevê prescrição quinquenal desde o encerramento no seu âmbito; não adote prazo decenal genérico sem afastar fundamentadamente a norma especial.
• Tema312 tem recorte da lei antiga. Identifique constituição do grupo e datas antes de definir restituição.
• Consulte extrato por rubrica e assembleias; não chame cota de excluído de vaga sem verificar sua situação nem atribua omissão dolosa à administradora sem prova.
• Não existe multa geral automática de10% neste modelo. Taxa, penalidade, reserva e seguro têm fundamentos distintos.
• Não escolha índice de correção por conveniência nem duplique atualização/rendimentos. Considere art30 e Súmula35 nos seus recortes.
• Reclamação ao regulador não promete pagamento nem interrompe automaticamente prescrição; dano moral não depende de limiar fixo de seis meses.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
