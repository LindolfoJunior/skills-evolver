---
name: "tributario-impugnacao-de-itcmd-base-de-calculo-progressividade-e-aliquota"
description: "Roteiro condicionado de revisão de ITCMD quanto à competência, base de cálculo, progressividade e avaliação, considerando a data da transmissão, a LC 227/2026 e a legislação estadual aplicável, sem presumir redução ou restituição. Use quando: Para examinar lançamento, avaliação ou planejamento lícito de transmissão gratuita, com UF, data, bens, direitos e documentos identificados. Usufruto, quotas e conexão com exterior exigem enquadramento específico; este roteiro não substitui fontes locais, avaliação técnica ou revisão sucessória."
---

# 100019 — Impugnação de ITCMD — Base de Cálculo, Progressividade e Alíquota (Tributário)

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

Roteiro condicionado de revisão de ITCMD quanto à competência, base de cálculo, progressividade e avaliação, considerando a data da transmissão, a LC 227/2026 e a legislação estadual aplicável, sem presumir redução ou restituição.

## Quando usar

Para examinar lançamento, avaliação ou planejamento lícito de transmissão gratuita, com UF, data, bens, direitos e documentos identificados. Usufruto, quotas e conexão com exterior exigem enquadramento específico; este roteiro não substitui fontes locais, avaliação técnica ou revisão sucessória.

## Prompt

Atue como advogado(a) tributarista brasileiro(a). Prepare análise documentada de ITCMD, sem inventar fatos, avaliação, alíquota ou economia.

[INFORME: UF, data e natureza da transmissão, óbito/doação/partilha, domicílios e localização dos bens, adquirentes e quinhões, direitos transmitidos, valor fiscal e avaliação independente, dívidas, quotas e documentos societários, usufruto, doações anteriores, lei aplicada, auto/intimação e ciência, ações existentes e objetivo. Minimize dados pessoais e não inclua credenciais.]

1. FONTES E TEMPORALIDADE. Identifique fato gerador e legislação de sua época, distinguindo obrigação, avaliação, lançamento e procedimento. Coteje Constituição/EC 132, Livro II da LC 227/2026, sua vigência/produção de efeitos no art. 182, alterações posteriores, lei estadual e regulamentos, além de decisões pertinentes. A existência de norma geral não dispensa lei local válida, anterioridades quando exigíveis ou exame de transição. Não aplique retroativamente novas regras por conveniência. Se fonte essencial faltar, entregue diagnóstico preliminar e lacunas, não cálculo conclusivo ou peça protocolável; isso não suspende prazo real.

2. TRANSMISSÃO E COMPETÊNCIA. Qualifique sucessão, doação, excesso gratuito, renúncia e atos onerosos efetivos, sem presumir simulação ou imunidade. Nos arts. 147–151 e 157–159 da LC 227, identifique hipótese, contribuinte, momento e ente competente. Para exterior, separe o período anterior à EC 132, o regime transitório e a LC 227. Não apresente ausência de lei complementar como impedimento atual universal. A notícia oficial da ADI 6.838 indica que a EC não convalidou leis estaduais originalmente inconstitucionais; confira inteiro teor, modulação, legislação nova e decisões posteriores antes de aplicar. Tema 825 não é garantia irrestrita de restituição.

3. AVALIAÇÃO. Sob a disciplina temporalmente aplicável dos arts. 152–154, confronte valor de mercado, dívidas comprovadas dedutíveis e regras de bens financiados/consórcios. Para participações, diferencie negociação em mercado ativo das demais hipóteses; nesta última, examine metodologia idônea, o piso de patrimônio líquido ajustado e o fundo de comércio. Não imponha valor contábil, IPTU/ITR, laudo ou fluxo de caixa como solução universal. Exija memória, data-base, documentos, premissas e contraditório, sem certificar perícia ou ABNT não examinada. O art. 38 do CTN relativo ao ITBI não substitui automaticamente as normas específicas do ITCMD.

4. ALÍQUOTAS E DOAÇÕES SUCESSIVAS. Aplique a progressividade e faixas segundo art. 156 e lei local válida, usando o momento legal pertinente; não cobre a maior faixa sobre toda base indistintamente. A Resolução SF 9/1992 estabelece teto de 8%; confira se houve alteração aplicável ao fato. Não confunda teto com alíquota estadual automática. No art. 155, avalie agregação de doações entre as mesmas pessoas no período definido localmente e dedução do imposto anterior. Não suponha que fragmentar doações garante isenção anual.

5. USUFRUTO E LIMITES DO PLANEJAMENTO. Separe instituição, transmissão da nua-propriedade, extinção e titularidade resultante. O art. 150, II, contempla consolidação sob o instituidor do direito: não generalize a toda extinção nem presuma tributação separada sempre. Verifique temporalidade e lei aplicável antes de qualquer desconto. Compare custos, direitos obrigatórios, capacidade, legítima, liquidez e riscos sem presumir ganho fiscal. Não sugira ocultação, subavaliação, simulação ou atos sem causa real; temas civis/societários exigem revisão própria.

6. DEFESA. Identifique autoridade, rito, prazo contado da ciência pertinente, prova e recursos na UF; elimine prazos genéricos de 15–30 dias. Compare impugnação administrativa, ação anulatória/declaratória/repetitória e MS conforme ato e prova, não exclusivamente pelo lançamento ou assunto. Necessidade de perícia pode inviabilizar MS; preventivo requer ameaça concreta. Tutela e suspensão dependem de requisitos específicos e CTN 151 aplicável, não de pedido ou precedente isolado. Preserve prazo real e não prometa nulidade automática.

7. PEDIDOS E ENTREGA. Se houver indébito, examine legitimidade, pagamentos, título, CTN 165–170-A e temporalidade da LC 236, incluindo marcos distintos do art. 168 e eventual habilitação judicial, sem universalizar cinco anos do pagamento. Separe índices e fases conforme art. 165-A, norma local e regime constitucional pertinente. Entregue matriz de fatos/provas/fontes, tese e contrapontos, lacunas, riscos e providências. Minuta final somente após fontes essenciais e revisão profissional. Não declare cálculo, conformidade ou caso validado sem teste; não protocole, pague, transmita dados ou altere patrimônio por este comando.

## Dicas

• A LC 227/2026 contém normas específicas de ITCMD: não use apenas analogias com ITBI ou regras antigas.
• Separe valor contábil de mercado, fato gerador de lançamento e teto de alíquota efetiva.
• Usufruto e doações sucessivas não asseguram desconto ou isenção; confronte direitos transmitidos e lei local.
• Exterior exige cronologia constitucional/legal e exame das decisões, não tese genérica de não incidência.
• Sem fonte estadual ou precedente essencial, mantenha diagnóstico preliminar e registre a pendência sem suspender prazo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
