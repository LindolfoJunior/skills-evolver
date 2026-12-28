---
name: "consumidor-cobranca-pos-cancelamento-de-servico-digital-streaming-app-assinatura"
description: "Notificação ou ação sobre cobrança após pedido de encerramento de serviço digital, distinguindo eficácia do cancelamento, valores vencidos, renovação, indébito e danos efetivamente configurados. Use quando: Quando houver cobrança atribuída a período posterior ao cancelamento de assinatura ou controvérsia sobre sua eficácia. Verificar contrato, modalidade e prova antes de classificar toda fatura posterior como indevida."
---

# 100035 — Cobrança Pós-Cancelamento de Serviço Digital (Streaming, App, Assinatura) (Consumidor)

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

Notificação ou ação sobre cobrança após pedido de encerramento de serviço digital, distinguindo eficácia do cancelamento, valores vencidos, renovação, indébito e danos efetivamente configurados.

## Quando usar

Quando houver cobrança atribuída a período posterior ao cancelamento de assinatura ou controvérsia sobre sua eficácia. Verificar contrato, modalidade e prova antes de classificar toda fatura posterior como indevida.

## Prompt

Prepare notificação OU minuta judicial, conforme objetivo autorizado, com dados documentados e sem envio automático.
1. Verifique relação de consumo no caso concreto, destinatário final e eventual vulnerabilidade em uso profissional; não classifique todo SaaS empresarial automaticamente como consumo. Identifique fornecedor, intermediário de cobrança/loja de aplicativos e quem recebeu o cancelamento. Colete contrato/oferta, ciclo, renovação, pagamento parcelado ou recorrente, data e conteúdo do pedido, confirmação e eficácia comunicada, uso posterior, faturas discriminadas, valores efetivamente pagos, estornos e resposta. Não solicitar senha, token ou cartão completo. Cancelar renovação futura, encerrar conta, desinstalar aplicativo, interromper débito e rescindir contrato não são necessariamente o mesmo ato; examinar prova e dever de informação sem presumir que simples desinstalação cancela a obrigação.
2. Separe arrependimento do CDC art. 49, em sete dias da assinatura ou recebimento do produto/serviço na contratação fora do estabelecimento, de resilição ordinária, inadimplemento do fornecedor e término de fidelização. Arrependimento não é direito a cancelamento gratuito de qualquer contrato a qualquer tempo. No comércio eletrônico, Decreto 7.962/2013 arts. 4º V/VI e parágrafo único tratam atendimento eletrônico, confirmação imediata do recebimento da demanda e manifestação em até cinco dias; art. 5º trata meios de arrependimento, contratos acessórios e comunicação à instituição financeira. Não existe art. 56 nesse decreto. Confirmação de recebimento não equivale a concordância com todo pedido ou prazo universal de estorno.
3. Cancelamento ordinário: verificar validade de permanência mínima, informação, proporcionalidade, prestação efetiva, causas imputáveis ao fornecedor e norma setorial. Não admitir cobrança por serviço futuro sem base, nem perdoar saldo legitimamente anterior, compra parcelada distinta ou encargo válido só por existir pedido de cancelamento. Diferenciar data do lançamento na fatura do período da obrigação; eventual fatura residual precisa de discriminação. Não exigir adimplência como condição quando norma aplicável veda isso.
4. SAC: Decreto 13.135/2026 vigente desde 02/11/2026, no enquadramento do art. 1º (fornecedores federais regulados segundo critérios e serviços financeiros digitais supervisionados pelo BCB); streaming ou software não se enquadra automaticamente só por ser digital. Art. 2º tem dever próprio de apresentação de modelos de atendimento por certas plataformas, não extensão indiscriminada de todas as regras. Se aplicável, art. 20 §1º II prevê efeitos imediatos do cancelamento independentemente de adimplemento, salvo necessidade técnica expressamente justificada; §2º remete prazo técnico ao regulador. Opção programada exige anuência. Não transpor mecanicamente atraso de dois dias sem atendente de norma anterior/setorial sem compatibilizar vigência e hierarquia. Conferir norma atual específica de telecomunicação ou educação apenas se o objeto efetivamente pertencer ao setor; Lei 9.870/1999 não regula todo curso/app. Distinguir prazo de resposta, suspensão de cobrança e estorno, sem equivalência automática; conferir art. 21 §3º no seu âmbito.
5. Qualifique cada cobrança. Art. 39 I versa venda casada/limites quantitativos, não serviço não solicitado; inciso III trata fornecimento não solicitado e V vantagem manifestamente excessiva, conforme fatos. Não chamar cobrança contestada de crime sem elementos. Para repetição do art. 42 parágrafo único, discriminar pagamento indevido em excesso, não mera cobrança. Conferir Tema 929/STJ e temporalidade: boa-fé objetiva, prova do fornecedor e engano justificável, inclusive divergência jurisprudencial/cláusula posteriormente anulada no recorte da tese. Protocolo/recusa pode constituir indício, mas não afirmar que automatização após cancelamento exclui qualquer defesa por definição. Calcular por parcela ou período e consolidar sem duplicar: estorno simples do mesmo principal deve ser abatido do total devido, não somado como terceira devolução. Não pedir o dobro de faturas não pagas; aí analisar inexigibilidade e cessação.
6. Danos materiais adicionais exigem prova e nexo; dano moral não surge automaticamente de toda cobrança reiterada, redução de limite ou frustração. Examinar gravidade e repercussão e, se houver negativação, autoria, legitimidade das inscrições e precedentes pertinentes, sem prometer indenização ou valor fixo. Juros/correção dependem de verba, mora e regime temporal, inclusive Lei 14.905/2024 quando pertinente; não cumular Selic integral com correção duplicada.
7. Via judicial: verificar competência internacional, foro protetivo aplicável e eventual cláusula com validade/abusividade concretas, representação/citação e identificação da pessoa jurídica responsável. Não considerar toda empresa do grupo ou representante local responsável sem fundamento. CDC art. 101 I e CPC arts. 22 II e 63 devem ser examinados com domicílio/residência, natureza da ação e contrato; não anunciar competência brasileira universal apenas por uso de aplicativo estrangeiro. JEC depende de requisitos além de valor, prova e partes; não prometer rapidez. Dispensa de advogado em primeiro grau até vinte salários mínimos não se confunde com custas, recursos ou gratuidade.
8. Redigir fatos e prova, datas de eficácia e período cobrado, fundamento específico, pedido de informação/cessação/inexigibilidade/restituição conforme o caso, abatimentos, eventual dano comprovável e valor da causa. Tutela para débitos/negativação e multa exigem requisitos e proporcionalidade, não são automáticas. Não pedir estorno integral mais dobro integral do mesmo principal. Não afirmar anexos, pagamento ou cancelamento já efetivado sem confirmação. Reclamação prévia útil não é condição universal de ação. Não recomendar inadimplência indiscriminada, contestação falsa de cartão ou exposição pública como pressão. Preservar prova original e privacidade; notificar/protocolar exige autorização.

## Dicas

• Confirme qual ato ocorreu e sua eficácia: apagar app, cancelar renovação e rescindir contrato podem ter efeitos diferentes.
• Fatura lançada depois pode conter período anterior legítimo; separe cada rubrica e estorno antes de calcular.
• Arrependimento em sete dias não equivale a rescisão gratuita universal. Arts. 4º e 5º do Decreto 7.962 são pertinentes, não art. 56 inexistente.
• Dobra exige pagamento indevido e exame do Tema 929; abatimentos evitam tripla restituição. Dano moral não é automático.
• Não transplante SAC ou regulação de telecom para todo serviço digital; confira alcance e vigência.
• Foro e JEC exigem exame concreto; não prometa rapidez nem dispense advogado em qualquer fase.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
