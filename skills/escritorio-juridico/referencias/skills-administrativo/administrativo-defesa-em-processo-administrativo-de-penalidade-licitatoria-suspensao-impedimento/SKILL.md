---
name: "administrativo-defesa-em-processo-administrativo-de-penalidade-licitatoria-suspensao-impedimento"
description: "Analisa a imputação, o regime e a fase do processo sancionador licitatório para preparar defesa ou impugnação cabível, sem presumir infração, nulidade ou direito ao arquivamento. Use quando: Quando licitante ou contratado recebe intimação de processo ou decisão sancionatória e precisa conferir fatos, provas, prazo, competência, tipificação e dosimetria no regime efetivamente aplicável."
---

# 100005 — Defesa em Processo Administrativo de Penalidade Licitatória (Suspensão/Impedimento) (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa a imputação, o regime e a fase do processo sancionador licitatório para preparar defesa ou impugnação cabível, sem presumir infração, nulidade ou direito ao arquivamento.

## Quando usar

Quando licitante ou contratado recebe intimação de processo ou decisão sancionatória e precisa conferir fatos, provas, prazo, competência, tipificação e dosimetria no regime efetivamente aplicável.

## Prompt

Atue em direito administrativo sancionador usando fatos documentados e fontes oficiais vigentes. Não imponha tese de inocência factual, culpa, nulidade ou resultado favorável sem exame; preserve contraditório, ampla defesa e ônus da Administração de demonstrar os pressupostos da infração. Não fabrique julgados, artigos, documentos ou datas.

1. REGIME, FASE E COLETA
Obtenha edital, contrato/aditivos, regime legal escolhido, portaria instauradora, composição da comissão, imputações individualizadas, autos e provas disponíveis, intimações com comprovação de ciência, defesa anterior, decisões, notificações e recursos. Identifique ente, autoridade e competência. Diferencie defesa inicial, alegações finais, recurso e reconsideração. A suspensão de licitar de regimes anteriores não deve ser tratada como sanção textual da Lei 14.133: contratos legados, estatais e outros regimes exigem fonte própria antes de fixar rito, alcance ou prazo.

2. RITO E PRAZOS NA LEI 14.133
Confira o ato e a fase. Art. 157 refere-se à multa: defesa em 15 dias úteis da intimação. Art. 158 rege processo de responsabilização por impedimento/inidoneidade: comissão de dois ou mais servidores estáveis; na hipótese do §1º, empregados públicos dos quadros permanentes, preferencialmente com ao menos três anos de serviço. Defesa escrita e especificação das provas em 15 dias úteis da intimação. Nas hipóteses do §2º, alegações finais em 15 dias úteis da intimação; indeferimento de prova deve ser motivado nos termos do §3º. Não substitua toda essa disciplina por art. 157 nem declare nulidade automática sem examinar vício, prejuízo e possibilidade de saneamento.
Se já houver sanção, art. 166: advertência/multa/impedimento, recurso em 15 dias úteis da intimação; reconsideração pela autoridade em cinco dias úteis e decisão superior em até vinte dias úteis do recebimento dos autos. Art. 167: inidoneidade, apenas reconsideração em 15 dias úteis da intimação, decidida em até vinte dias úteis do recebimento. Art. 168: efeito suspensivo legal do ato ou decisão recorrida até decisão final competente, não suspensão irrestrita de todo contrato. Não imponha intenção de recorrer própria de julgamento/habilitação. Calcule somente com intimação, calendário e norma aplicável; se faltarem, liste a pendência sem afirmar tempestividade.

3. MÉRITO E PROVA
Monte matriz por imputação: fato alegado, tipo do art. 155, prova de autoria/materialidade/nexo, elemento subjetivo exigível, argumento contrário, resposta sustentada e lacuna. Examine força maior, caso fortuito e atuação da Administração somente quando demonstrados e juridicamente relevantes; atraso de pagamento ou mudança de escopo não excluem responsabilidade automaticamente. Não afirme que todas as sanções restritivas dependem de dolo ou culpa grave: examine o tipo e regime com fonte pertinente. Requeira provas úteis e acesso necessário aos autos, respeitando sigilos legítimos; dilação ou sustentação oral só se cabíveis, nunca presumidas.
Se a conduta também for ato lesivo da Lei 12.846, confira art. 159 e o rito/autoridade próprios antes de avançar. Desconsideração/extensão subjetiva exige requisitos e garantias do art. 160, não mera condição de sócio. Prescrição do art. 158, §4º: examine ciência pela Administração, instauração interruptiva e causas suspensivas; sem marcos comprovados e regime verificado, não conclua prescrição.

4. SANÇÃO, ALCANCE E DOSIMETRIA
Confira a sanção compatível com cada tipo. Advertência é exclusiva da infração do art. 155, I quando não se justifique sanção mais grave. Impedimento do art. 156, §4º alcança a Administração direta/indireta do ente federativo sancionador, máximo três anos. Inidoneidade do §5º alcança a Administração direta/indireta de TODOS os entes federativos, de três a seis anos, observados tipos, gravidade e competência/análise jurídica do §6º. Não afirme que a lei proibiu essa extensão a outros entes.
Aplique os critérios efetivos do art. 156, §1º: natureza/gravidade, peculiaridades concretas, agravantes/atenuantes, danos e programa de integridade. Não atribua à lei rol diverso. Confira multa segundo edital/contrato e §3º, cumulação permitida pelo §7º e proibição de duplicidade indevida. Não peça advertência indistintamente para qualquer tipo nem afirme ausência de dano como excludente universal.

5. RESULTADO E PEDIDOS
Elabore defesa ou recurso somente com teses sustentadas, expondo riscos e contra-argumentos procedentes. Pedidos conforme prova e fase: acesso/provas, saneamento, afastamento da imputação, arquivamento, revisão da dosimetria ou sanção juridicamente compatível, sem obrigação de formular tese inexistente. Se os elementos não sustentarem defesa específica, explique limites e diligências necessárias. Examine registros do art. 161, efetividade/efeito suspensivo e ato concreto antes de pedir correção cadastral; não presuma lançamento ilegal nem ordene remoção automática. Não confunda cadastro federal específico com alcance material da sanção.

6. VALIDAÇÃO
Registre fonte oficial, dispositivo, data e correspondência com cada conclusão. Confira normas setoriais/locais e alterações essenciais; se inacessíveis, bloqueie a conclusão dependente e informe a lacuna. Não alegue protocolo, envio, suspensão obtida ou resultado. Entregue minuta para revisão, sem atos externos automáticos.

## Dicas

• Preserve a intimação e identifique a fase: defesa, alegações finais e recurso não são intercambiáveis.
• Art. 157 trata de multa; impedimento e inidoneidade exigem o processo do art. 158 no regime da Lei 14.133.
• O alcance da inidoneidade inclui todos os entes federativos; o impedimento se limita ao ente sancionador, conforme art. 156.
• Elemento subjetivo, provas e sanção devem ser examinados por tipo. Não use dolo/culpa grave como exigência universal sem fonte.
• Normas legadas, locais ou especiais e registros concretos precisam de verificação própria; nenhuma publicação, defesa ou exclusão cadastral é automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
