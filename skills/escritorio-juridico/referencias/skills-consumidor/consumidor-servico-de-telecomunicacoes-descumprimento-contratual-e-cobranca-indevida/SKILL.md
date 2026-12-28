---
name: "consumidor-servico-de-telecomunicacoes-descumprimento-contratual-e-cobranca-indevida"
description: "Ação consumerista contra operadora de telefonia, internet ou TV por assinatura por cobrança de serviço não prestado, velocidade abaixo da contratada ou falha reiterada. Use quando: Quando operadora de telecom descumpre o contrato (velocidade, disponibilidade) ou cobra por pacotes ou serviços que o consumidor não contratou ou cancelou."
---

# 100010 — Serviço de Telecomunicações — Descumprimento Contratual e Cobrança Indevida (Consumidor)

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

Ação consumerista contra operadora de telefonia, internet ou TV por assinatura por cobrança de serviço não prestado, velocidade abaixo da contratada ou falha reiterada.

## Quando usar

Quando operadora de telecom descumpre o contrato (velocidade, disponibilidade) ou cobra por pacotes ou serviços que o consumidor não contratou ou cancelou.

## Prompt

Elabore minuta de ação consumerista sobre descumprimento de serviço de telecomunicações, somente após delimitar contrato, fatos, provas e regime regulatório temporal. Não prometa resultado nem invente norma, medição, jurisprudência ou documento. Marque dados decisivos ausentes como [VERIFICAR]; revisão profissional antes do protocolo.

COLETA OBRIGATÓRIA
Operadora/fornecedor efetivo, serviço e modalidade (móvel, fixo, banda larga, TV ou pacote), contrato/oferta e vigência, velocidade/disponibilidade prometidas, local/instalação, datas de cada falha/cobrança/pagamento, protocolos e resposta. Separar reclamação na prestadora, ouvidoria e Anatel; não exigir esgotamento administrativo universal para ajuizar. Para cancelamento, obter pedido, canal, protocolo, confirmação, data de eficácia alegada, necessidade técnica invocada e cobranças posteriores. Identificar benefício e fidelização, multa, equipamento e obrigações residuais. Para negativação, identificar efetiva inscrição, dívida, data, legitimidade, notificações e inscrições anteriores. Reunir faturas e prova dos pagamentos, prejuízos e urgência.

ANÁLISE ESTRUTURADA
1. Regime temporal: não utilizar Resolução632/2014 como RGC vigente por padrão. Examinar RGC765/2023, consolidação, vigência/transição e alterações incidentes na data do fato; fatos anteriores podem demandar norma então vigente. Conferir expressamente Resolução Anatel792/2026, alcance de alterações/revogações e sua vigência: distinguir dispositivos do corpo das Resoluções717/765 de artigos dos respectivos anexos, sem presumir revogação integral do RGC/RQUAL ou de regra do anexo por coincidência de numeração. Qualidade não se confunde com RGC: examinar RQUAL717/2019 e instrumentos aplicáveis à modalidade/ciclo, contrato e metodologia. Não transplantar antigos percentuais40%/80% como garantia universal atual nem afirmar vício ou direito automático apenas por cruzar um desses limiares.
2. Prova técnica: documentar ferramenta, data/hora, plano, conexão cabeada ou Wi-Fi, equipamento, concorrência de tráfego e repetição das medições. Speed test isolado não prova necessariamente responsabilidade da operadora; identificar limitações, recorrência e necessidade de prova técnica. Não atribuir ferramentas NIC.br à Anatel nem afirmar superioridade/certificação sem fonte. Evitar exposição desnecessária de IP e dados pessoais em peças públicas.
3. Enquadramento: distinguir vício CDC20, descumprimento de oferta30/35, fato do serviço14, cobrança42 e cadastros43. Demonstrar papel do réu, nexo, falha e consequências, considerando excludentes pertinentes. Redução proporcional, reexecução, restituição ou resolução dependem do objeto, gravidade e requisitos, sem duplicar reparações. Ausência de culpa não basta para afastar responsabilidade objetiva.
4. Cancelamento e SAC: conciliar norma setorial e Decreto13135/2026, quando aplicável ao fornecedor/serviço/data (efeitos desde02/11/2026), em vez de conservar prazo genérico de dois dias úteis do regime anterior. No âmbito do novo decreto, art20§1II prevê efeitos imediatos salvo necessidade técnica expressamente justificada; considerar§2 e disciplina regulatória pertinente. Ausência de atendente, por si só, não justifica demora automática. Para fatos anteriores, conferir regime então vigente. Diferenciar encerramento, cobrança proporcional de serviço efetivamente prestado, débito anterior, equipamento e multa válida; não zerar toda dívida por mero cancelamento.
5. Repetição: separar cobrança não paga de pagamento indevido. Dobro exige art42 e Tema929/STJ, boa-fé objetiva, engano justificável e recortes temporais; não exigir má-fé subjetiva universal nem prometer dobro automático. Demonstrar valores e causas, com pedido subsidiário simples quando adequado, sem duplicar indenização do mesmo gasto.
6. Negativação/tutela: mera contestação do débito não demonstra inscrição ilícita. Analisar efetiva irregularidade e requisitos CPC300; eventual medida e multa devem ser adequadas, proporcionais e exequíveis. Evidência311 tem pressupostos distintos, sem perigo geral. Dano moral depende do caso; inadimplemento/interrupção não o gera automaticamente. S385 exige inscrição legítima preexistente e preserva cancelamento da indevida; não a transformar em redução tarifada.
7. Procedimento: foro, legitimidade, competência e rito conforme sujeitos, valor e prova, não JEC automático. Honorários/custas conforme CPC85 ou Lei9099/55, sem sucumbência universal no primeiro grau. Gratuidade exige regime atual, documentos e temporalidade. Prescrição/decadência conforme pretensão/marcos, sem prazo único. Correção/juros conforme natureza, marcos e direito intertemporal, inclusive CC389/406 e Lei14905 quando pertinentes, sem IPCA-E/Selic universal ou duplicidade.

SAÍDA
Análise dos fatos e provas; quadro de contrato/norma vigente/falha/prova/limite; competência e tempestividade; narrativa; fundamento individualizado; tutela somente se sustentada; pedidos determinados e compatíveis (inexistência/revisão do débito, obrigação, resolução/multa, restituição, reparação conforme cabimento); provas e requerimentos; valor da causa; checklist de incertezas e fontes oficiais com datas. Não incluir todos os pedidos automaticamente. Não publicar ou enviar reclamação a terceiros a partir desta minuta. Não declarar auditoria integral das normas técnicas nem garantia de velocidade/cancelamento sem conferir a modalidade e o período concreto.

## Dicas

Preserve contrato, oferta, faturas, pagamentos e protocolos. Medições devem indicar condições técnicas e limitações; não basta afirmar que velocidade ficou abaixo de40%. Reclamação administrativa pode ser útil, mas não é requisito universal de ação. Confira RGC/RQUAL e regime temporal do SAC; dois dias úteis não é prazo universal de cancelamento. Contestar débito não torna negativação ilícita por si só. Proteja IP/dados pessoais; não afirme certificação da ferramenta sem prova.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
