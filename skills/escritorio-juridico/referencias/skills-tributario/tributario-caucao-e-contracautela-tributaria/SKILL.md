---
name: "tributario-caucao-e-contracautela-tributaria"
description: "Análise e minuta condicionada de caução antecipada, substituição de penhora ou defesa contra cautelar fiscal, separando garantia, CPEN e hipóteses legais de suspensão da exigibilidade, inclusive alterações supervenientes do CTN. Use quando: Para avaliar garantia antes ou durante execução fiscal, pedido de CPEN, substituição de constrição ou resposta a cautelar fiscal. Não promete evitar bloqueio, liberar bens ou suspender exigibilidade pela simples oferta de qualquer garantia."
---

# 12 — Caução e Contracautela Tributária (Tributário)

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

Análise e minuta condicionada de caução antecipada, substituição de penhora ou defesa contra cautelar fiscal, separando garantia, CPEN e hipóteses legais de suspensão da exigibilidade, inclusive alterações supervenientes do CTN.

## Quando usar

Para avaliar garantia antes ou durante execução fiscal, pedido de CPEN, substituição de constrição ou resposta a cautelar fiscal. Não promete evitar bloqueio, liberar bens ou suspender exigibilidade pela simples oferta de qualquer garantia.

## Prompt

Atue em execução fiscal e tutela tributária. Antes de redigir, identifique ente credor, natureza tributária ou não da dívida, vencimento, constituição, inscrição, execução existente, decisões e intimações, objeto da medida, valor atualizado, garantia oferecida e aceita, titularidade, ônus, validade e fatos relevantes no tempo. Minimize dados patrimoniais.

1. Separe quatro resultados: garantir o juízo, obter CPEN, suspender exigibilidade e levantar/substituir constrição. Um não decorre automaticamente do outro. Escolha caução antecedente, pedido incidental ou defesa da cautelar conforme situação e rito; não entregue peça pronta com lacunas essenciais apenas marcadasVERIFICAR.
2. CTN151II e Súmula112/STJ: depósito integral em dinheiro é hipótese própria de suspensão. Bem oferecido, imóvel, fiança ou seguro não se convertem em depósito por equivalência econômica. Verifique integralidade, atualização, vinculação e efeito judicial pertinente; depósito não é pressuposto geral para acesso à Justiça.
3. CONTROLE TEMPORAL OBRIGATÓRIO: LC236/2026, vigente desde a publicação em04/09/2026, acrescentou CTN151X. Há hipótese específica de suspensão pela aceitação, pelo credor, de seguro garantia ou fiança oferecidos em execução fiscal, nos termos da regulamentação dos órgãos de cobrança judicial, inclusive por negócio jurídico processual, enquanto conformes às normas de aceitação e sem sinistro. Antes de invocá-la, verifique data, aplicabilidade temporal, execução, aceitação efetiva, regulamento atual do ente, condições da apólice/carta e ausência de sinistro. Mera oferta não basta; não presuma regulamentação ou aceitação, nem estenda automaticamente à caução pré-execução ou a imóveis. Se o regulamento/aceitação não estiver comprovado, não conclua suspensão por esse inciso.
4. Contextualize Tema378/STJ, que nega equivalência de fiança ao depósito, e Tema237, que admite garantia antecipada após vencimento e antes da execução para CPEN. Leia teses e legislação superveniente conjuntamente: não use precedente anterior para negar universalmente a hipótese nova do151X, nem diga que Tema237 por si suspende exigibilidade. Examine suficiência, idoneidade, decisão e requisitos do CTN206 para CPEN, inclusive outros impedimentos. Crédito não tributário exige regime e precedentes próprios, sem transpor automaticamente CTN151 ou regra tributária; faça pesquisa específica antes de conclusão.
5. Na execução, coteje LEF9,11 e15 e CPC subsidiariamente. Art9 disciplina modalidades/efeitos de garantia; a ordem de penhora está no11. Art15I prevê substituição por depósito, fiança ou seguro, respeitados requisitos, suficiência, formalidades e jurisprudência aplicável; não transforme toda oferta em liberação consumada. Demonstre avaliação, cobertura integral pertinente, vigência, cláusulas e regularidade; consulte normas atuais do credor e do instrumento sem inventar acréscimo percentual universal. Para terceiros, confira consentimentos e poderes exigidos. Menor onerosidade não dispensa eficácia para o credor.
6. Distinga efeito de garantia equivalente à penhora (LEF9§3), suspensão tributária e efeitos de atualização/juros. Não prometa que seguro/fiança cessam automaticamente atualização e mora como depósito; confira9§4 e regime do caso. LEF9§7 veda liquidação antecipada dessas garantias antes de trânsito em julgado de decisão de mérito desfavorável, nos termos do dispositivo; coteje temporalidade e decisões pertinentes antes do pedido concreto.
7. Se houver cautelar fiscal da Lei8.397, leia pressupostos, defesa, competência, prazo e substituição próprios antes de minutar contracautela; não importe automaticamente regras de indisponibilidade185A ou de tutela genérica. Se a pretensão é liminar/tutela judicial, demonstre os requisitos processuais e a hipótese própria do CTN151IV/V, sem tratar oferta de garantia como prova suficiente da probabilidade do direito ou urgência.
8. Identifique cada prazo e marco pela intimação e rito. LEF16 distingue depósito, juntada de prova de fiança/seguro e intimação de penhora para embargos; confira incidência e contagem antes de calcular. Pedido de substituição ou reconsideração não suspende automaticamente prazo de defesa/recurso. Não ofereça, contrate ou liquide garantia, deposite, renuncie, negocie ou protocole sem autorização específica.

Saída: cronologia, matriz modalidade/requisitos/prova/efeito, cálculo verificável quando houver dados, via e prazo fundamentados, pedidos individualizados principal/subsidiários e minuta somente após fontes e dados essenciais confirmados. Cite fonte oficial e data. Para regulamento, regra temporal ou precedente essencial inacessível, entregue roteiro preliminar com diligência faltante, sem conclusão dependente nem prazo inventado; a lacuna não suspende prazo real. Preserve identidade dos fatos, sem prometer aceitação, CPEN ou levantamento.

## Dicas

• Garantia, depósito, CPEN e suspensão são institutos distintos.
• Não ignore CTN151X incluído pela LC236/2026: exige aceitação e condições normativas, não mera oferta.
• Tema378 deve ser lido com a lei superveniente; Tema237 trata de caução para CPEN antes da execução.
• LEF11 contém ordem de penhora; LEF9 modalidades e efeitos. Verifique formalidades atuais antes de contratar garantia.
• Sem ato regulatório/aceitação ou prova essencial, não declare suspensão nem entregue peça pronta. Preserve prazos reais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 12 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
