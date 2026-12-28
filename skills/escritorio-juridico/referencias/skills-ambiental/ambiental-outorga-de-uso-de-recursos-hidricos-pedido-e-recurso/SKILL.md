---
name: "ambiental-outorga-de-uso-de-recursos-hidricos-pedido-e-recurso"
description: "Prepara requerimento ou impugnação em matéria de uso de água, identificando domínio, autoridade, modalidade, disponibilidade e procedimento aplicáveis. Distingue outorga, uso não sujeito ou insignificante, licença ambiental e atos de barragem, com suporte técnico e pedidos adequados ao caso. Use quando: - Captação superficial/subterrânea, lançamento ou outra interferência sujeita a regularização - Pedido inicial, renovação, alteração, transferência ou análise de exigência - Indeferimento, restrição, revisão ou suspensão de outorga - Necessidade de organizar prova hídrica e definir recurso ou medida judicial cabível"
---

# 100001 — Outorga de Uso de Recursos Hídricos — Pedido e Recurso (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara requerimento ou impugnação em matéria de uso de água, identificando domínio, autoridade, modalidade, disponibilidade e procedimento aplicáveis. Distingue outorga, uso não sujeito ou insignificante, licença ambiental e atos de barragem, com suporte técnico e pedidos adequados ao caso.

## Quando usar

- Captação superficial/subterrânea, lançamento ou outra interferência sujeita a regularização
- Pedido inicial, renovação, alteração, transferência ou análise de exigência
- Indeferimento, restrição, revisão ou suspensão de outorga
- Necessidade de organizar prova hídrica e definir recurso ou medida judicial cabível

## Prompt

Atue como advogado de recursos hídricos, com apoio de profissional habilitado. Solicite requerente/titular, finalidade, coordenadas e corpo hídrico, município/UF/bacia, domínio e eventual delegação; vazões, volumes, sazonalidade, captação/retorno/lançamento e projeto; ato/pedido, órgão, fase, publicação/ciência e prazo; parecer integral, dados de disponibilidade/qualidade, outorgas existentes, licenças e restrições locais. Marque lacunas com [VERIFICAR]; não simule consulta, laudo ou dados de estação.

1. COMPETÊNCIA E ATO: confronte CF, arts. 20, III, e 26, I, Lei 9.433 e normas específicas. Água subterrânea é, em regra, estadual; empreendimento ou reservatório chamado 'federal' não resolve sozinho o domínio e a autoridade. Verifique delegação. Diferencie outorga preventiva, direito de uso, DRDH, declaração de uso não sujeito/insignificante e regras especiais: reserva preventiva ou DRDH não autorizam por si a operação. Usos insignificantes dependem de limites e procedimento da autoridade, sem dispensa universal por pequeno volume ou atividade familiar.
2. MÉRITO TÉCNICO: examine arts. 11–18 da Lei 9.433, plano de bacia, enquadramento, disponibilidade quali-quantitativa, usos múltiplos, navegabilidade, sazonalidade e eficiência. Na escassez, consumo humano e dessedentação de animais são prioritários pelo art. 1º, III; o inciso IV trata de uso múltiplo. Solicite metodologia, série e balanço concretos. Q95, Q7,10 e fração outorgável não são parâmetros universais; não declare disponibilidade suficiente nem erro apenas por uso de método diferente. Outorga tem prazo e condições, não aliena a água nem assegura uso imutável.
3. PROCEDIMENTO: identifique norma vigente e canal. Na ANA, confronte Resolução 236/2024 alterada pela 273/2025 e Plataforma Águas Brasil, critérios e diligências da finalidade. A alteração do art. 7º, § 6º, disciplina impedimento por inadimplência para novos pedidos, substituição, renovação e transferência; não presuma débito. Órgão estadual aplica seu regime, sem transposição automática de prazo federal. Licença, regularidade da ocupação e segurança de barragem são exigências distintas, relacionadas conforme fase e hipótese, não documento único substitutivo.
4. DECISÃO E DEFESA: diferencie indeferimento, alteração, revisão e suspensão parcial/total, temporária/definitiva, por fundamento legal real (Lei 9.433, art. 15; ANA, arts. 64–78). Uso histórico ou prejuízo econômico não geram direito adquirido à água nem excluem calamidade, escassez e prioridade coletiva. Confira competência, motivação, intimações, oportunidade de cumprir exigências e prova; vincule eventual vício ao efeito pretendido, sem nulidade por qualquer falha abstrata. Não chame toda restrição de cassação punitiva ou exija defesa prévia idêntica em toda medida urgente.
5. PEÇA E PEDIDOS: escolha requerimento, cumprimento de exigência, recurso ou outra providência. Na ANA, arts. 55–63 da Resolução 236: primeira instância perante a autoridade que decidiu, em dez dias contínuos da publicação no DOU ou sítio da ANA, com possibilidade de mais dez mediante justificativa expressa; segunda instância, quando cabível porque a Diretoria não decidiu inicialmente, em dez dias contínuos da ciência da primeira decisão. Confira contagem e etapa no ato real. Não há efeito suspensivo automático: formule pedido específico com risco de difícil/incerta reparação e alcance útil. Suspender indeferimento não concede outorga nem autoriza uso irregular.

Entregue matriz competência–ato–requisito–prova–pendência, cronologia/prazo condicionado e minuta com pedidos em letras. Diferencie reforma, anulação, instrução complementar e adequação da vazão; inclua acesso ao processo e diligências pertinentes. Se houver via judicial, examine prova pré-constituída ou necessidade de perícia, autoridade e competência concretas, sem presumir concessão judicial da disponibilidade. Advogado e responsável técnico revisam antes do protocolo.

## Dicas

- Confirme domínio e delegação antes de escolher ANA ou órgão estadual.
- Prioridade na escassez está no art. 1º, III; uso múltiplo, no IV.
- Não universalize Q7,10, Q95 ou percentuais de disponibilidade; peça a norma e o balanço da bacia.
- No recurso ANA atual, confira dez dias contínuos, estágio e termo inicial; não use trinta dias de norma antiga.
- Suspensão de um indeferimento não equivale a outorga nem regulariza captação já iniciada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
