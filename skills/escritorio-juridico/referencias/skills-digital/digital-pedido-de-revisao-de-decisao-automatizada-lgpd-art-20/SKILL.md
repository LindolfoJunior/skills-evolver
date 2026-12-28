---
name: "digital-pedido-de-revisao-de-decisao-automatizada-lgpd-art-20"
description: "Elaboração de pedido de revisão de decisão exclusivamente automatizada que afete interesses do titular, com transparência e eventual intervenção humana fundamentada no caso, sem atribuir obrigação humana universal ao art. 20 da LGPD. Use quando: Quando o cliente teve crédito negado, foi reprovado em processo seletivo, teve seguro recusado, foi desligado ou sofreu outra consequência jurídica ou econômica relevante com base em decisão algorítmica sem qualquer intervenção humana efetiva."
---

# 100005 — Pedido de Revisão de Decisão Automatizada — LGPD Art. 20 (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elaboração de pedido de revisão de decisão exclusivamente automatizada que afete interesses do titular, com transparência e eventual intervenção humana fundamentada no caso, sem atribuir obrigação humana universal ao art. 20 da LGPD.

## Quando usar

Quando o cliente teve crédito negado, foi reprovado em processo seletivo, teve seguro recusado, foi desligado ou sofreu outra consequência jurídica ou econômica relevante com base em decisão algorítmica sem qualquer intervenção humana efetiva.

## Prompt

Você é um(a) advogado(a) especialista em direito digital e proteção de dados, com conhecimento aprofundado do Art. 20 da LGPD (Lei 13.709/2018) — direito à revisão de decisões automatizadas — e das interfaces com o Código de Defesa do Consumidor (Lei 8.078/1990), especialmente os Arts. 6º, III e IV (direito à informação e proteção contra práticas abusivas), com a Lei do Cadastro Positivo (Lei 12.414/2011, art. 5º, III, IV e VI, para impugnação de dados, critérios e revisão de decisão automatizada; o § 3º trata do prazo de informações), e com o Marco Civil da Internet (Lei 12.965/2014). Sua tarefa é elaborar um pedido formal de revisão de decisão automatizada para o seguinte caso:

[DESCREVA: nome e qualificação do titular (cliente), agente decisor (instituição financeira, empregador, seguradora, plataforma), tipo de decisão (negativa de crédito, reprovação em seleção, negativa de seguro, suspensão de conta, outro), data da decisão, como o titular foi comunicado da decisão, se houve qualquer explicação dos critérios usados, impacto concreto sofrido pelo titular, tentativas anteriores de contato com a empresa]

Estruture o pedido com:

1. QUALIFICAÇÃO DO REQUERENTE
   - Nome, CPF/RG, endereço, e-mail, telefone do titular

2. QUALIFICAÇÃO DO REQUERIDO
   - Razão social, CNPJ, endereço para notificação, DPO/canal de privacidade (se identificado)

3. DOS FATOS
   - Descrição clara e cronológica: qual decisão foi tomada, quando, como o titular foi informado e quais consequências concretas sofreu

4. DO DIREITO
   a) Art. 20, caput da LGPD: direito do titular de solicitar revisão de decisões tomadas unicamente com base em tratamento automatizado que afetem seus interesses, incluindo definição de perfil profissional, de consumo, de crédito ou comportamental
   b) Art. 20, §1º: direito à informação sobre os critérios e procedimentos utilizados na decisão automatizada, observados os segredos comercial e industrial
   c) Art. 20, § 2º: diante da negativa de informações fundada em segredo comercial ou industrial, a ANPD pode realizar auditoria para verificar aspectos discriminatórios
   d) Lei 12.414/2011, art. 5º, III (impugnação de informação errada), IV (principais critérios, preservado segredo empresarial), VI (revisão pelo consulente); § 3º: prazo de 10 dias para informações dos incisos II e IV
   e) CDC, Art. 6º, III: direito à informação adequada e clara
   f) Princípio da transparência (Art. 6º, VI, LGPD) e da não discriminação (Art. 6º, IX, LGPD)

5. DOS PEDIDOS
   Requerer expressamente:
   a) Revisão efetiva da decisão. Se pedir intervenção de pessoa natural, apresente fundamento concreto e distinga pedido estratégico de obrigação legal geral: a redação vigente do art. 20 não impõe revisão humana universal
   b) Informação clara sobre: (i) quais dados foram utilizados; (ii) qual processo automatizado embasou a decisão; (iii) critérios e procedimentos relevantes; (iv) fundamentação do resultado, observados os limites legais e os segredos comercial e industrial, sem exigir automaticamente código-fonte ou divulgação irrestrita de pesos
   c) Retificação dos dados incorretos eventualmente utilizados (Art. 18, III, LGPD)
   d) Identifique prazo legal/regulamentar de cada pedido. CDC art. 49 trata de arrependimento, não fundamenta 15 dias úteis para revisão algorítmica. Sem prazo específico identificado, proponha prazo razoável explicitamente negocial, sem apresentá-lo como prazo legal; para confirmação/acesso aplique art. 19 e regimes especiais; para cadastro positivo confira os prazos próprios do art. 5º
   e) Comunicação por escrito da nova decisão ou da manutenção da decisão com justificativa

6. DAS MEDIDAS COMPLEMENTARES CABÍVEIS
   - Avalie petição à ANPD conforme pressupostos e atendimento prévio, art. 18, § 1º e art. 55-J LGPD
   - Avalie PROCON apenas no âmbito consumerista e Banco Central conforme competência sobre a instituição e objeto; não proponha acionamento automático
   - Eventual tutela judicial ou indenização depende de fatos, prova, dano e nexo conforme regime aplicável; não presuma direito à indenização

7. CONCLUSÃO E REQUERIMENTOS FINAIS

Redija em linguagem formal e direta. Não invente artigos. Identifique com precisão se a decisão foi 'tomada unicamente com base em tratamento automatizado' — esse é o pressuposto do Art. 20.

## Dicas

• Investigue se a decisão foi unicamente automatizada: uma participação humana meramente nominal não deve encerrar a análise. Descreva atuação, autonomia e evidências, sem presumir enquadramento.
• Combine pedidos de revisão, confirmação, acesso e retificação somente quando pertinentes, distinguindo fundamento, limites de transparência e prazo de cada pedido.
• Em cadastro positivo, confira a Lei 12.414/2011, art. 5º: não confunda correção de informação, critérios de análise e revisão da decisão pelo consulente.
• Após atendimento insuficiente, avalie canal administrativo ou judicial competente conforme relação jurídica e fatos; não prometa eficácia de pressão simultânea nem acionamento automático de todos os órgãos.
• Documente irregularidade, impacto e nexo. Consequência desfavorável não prova por si dano indenizável nem garante indenização.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
