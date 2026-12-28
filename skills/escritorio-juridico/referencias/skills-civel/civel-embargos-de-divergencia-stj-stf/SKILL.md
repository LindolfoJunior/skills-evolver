---
name: "civel-embargos-de-divergencia-stj-stf"
description: "Recurso de uniformização interna de tribunal superior nas hipóteses do art.1043 e regimento aplicável. Exige cabimento específico, divergência atual, cotejo analítico e comprovação do paradigma; não é revisão genérica de qualquer acórdão. Use quando: Quando acórdão recorrível do STF/STJ divergir de paradigma idôneo da mesma corte na hipótese legal/regimental, não apenas por resultado desfavorável ou inadmissibilidade recursal sem apreciação da controvérsia."
---

# 100037 — Embargos de Divergência (STJ/STF) (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Recurso de uniformização interna de tribunal superior nas hipóteses do art.1043 e regimento aplicável. Exige cabimento específico, divergência atual, cotejo analítico e comprovação do paradigma; não é revisão genérica de qualquer acórdão.

## Quando usar

Quando acórdão recorrível do STF/STJ divergir de paradigma idôneo da mesma corte na hipótese legal/regimental, não apenas por resultado desfavorável ou inadmissibilidade recursal sem apreciação da controvérsia.

## Prompt

Prepare minuta revisável de embargos de divergência, após verificar cabimento; não protocolar nem inventar paradigmas.
1. Colete tribunal, órgão fracionário, classe, decisão integral, intimação, embargos declaratórios anteriores, paradigmas integrais/fontes, composição dos órgãos, preparo/gratuidade e regime da parte. Prazo cível em regra15dias úteis pela disciplina recursal aplicável, não por mera analogia; conferir intimação, feriados, suspensão e prazo diferenciado. Adaptar procedimento/endereçamento/órgão julgador ao regimento atual do tribunal: Seção/Corte Especial no STJ conforme competência, Plenário no STF conforme hipótese, sem transportar nomes de órgãos.
2. Art1043I/III: acórdãos de mérito em RE/REsp, ou um de mérito e outro que não conheça mas aprecie a controvérsia. Não admitir automaticamente divergência entre decisões limitadas a óbices de admissibilidade. §§1/2 permitem confronto com teses de recursos/ações originárias e direito material/processual, dentro do cabimento. §3 admite paradigma da mesma Turma se alteração de mais da metade dos membros, comprovada. Não comparar decisões de tribunais distintos nem usar decisão monocrática como acórdão paradigma.
3. Demonstrar similitude relevante e soluções jurídicas divergentes em cotejo analítico, não ementas soltas. §4 trata prova da divergência, fonte e circunstâncias identificadoras, não é dispositivo específico sobre atualidade. Conferir superação e orientação atual (inclusive Súmula168/STJ quando aplicável), sem prometer uniformização se entendimento da corte já se firmou no sentido embargado. Verificar restrições regimentais/sumulares pertinentes à classe, inclusive agravos, não presumir cabimento por rótulo do processo.
4. Art1044§1: no STJ, embargos de divergência interrompem prazo de RE por qualquer parte; não é mera suspensão nem efeito universal sobre todos os recursos. Verificar exceções jurisprudenciais de manifesta inadmissibilidade/intempestividade antes de confiar nesse efeito. §2 dispensa ratificação do RE anteriormente interposto pela outra parte se embargos desprovidos ou não alterarem conclusão. Não usar recurso incabível para ganhar tempo. Efeito suspensivo da decisão de mérito não é automático; eventual urgência exige pressupostos próprios.
5. Pedido de conhecimento e provimento nos limites da divergência; não incluir afetação repetitiva automática como etapa necessária dos embargos. Conferir preparo e peças conforme regimento sem afirmar recolhido se não comprovado. Sustentar interpretação e enfrentar precedentes contrários. Formato: admissibilidade/tempo, acórdãos, cotejo, fundamentos e pedidos. Se falta pressuposto, registrar a inadequação em vez de fornecer peça como pronta.

## Dicas

• Identifique órgão, classe e efetivo conteúdo decisório antes de escolher paradigma.
• §1043§4 disciplina comprovação, não atualidade; conferir orientação vigente e Súmula168 no STJ.
• Paradigma da mesma Turma exige mudança superior à metade da composição, nos termos§3.
• Interrupção1044§1 é específica para RE no STJ, sujeita às ressalvas de admissibilidade; não confundir com suspensão universal.
• Regimentos diferentes exigem peça adaptada e conferência documental, sem promessa de conhecimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
