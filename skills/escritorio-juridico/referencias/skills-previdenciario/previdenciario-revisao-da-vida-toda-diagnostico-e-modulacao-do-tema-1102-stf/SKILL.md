---
name: "previdenciario-revisao-da-vida-toda-diagnostico-e-modulacao-do-tema-1102-stf"
description: "Analisa processos e efeitos remanescentes da revisão da vida toda à luz da tese atual do Tema1102/STF, que afastou a opção pela regra definitiva. Não gera automaticamente nova ação baseada na tese superada; distingue mérito, irrepetibilidade e encargos processuais. Use quando: Para avaliar processo existente, valores recebidos e encargos relacionados à revisão da vida toda, ou esclarecer a inviabilidade de nova pretensão fundada apenas na opção por cálculo mais favorável. Eventual questão autônoma exige fonte e análise próprias, não exceção presumida."
---

# 15 — Revisão da Vida Toda — Diagnóstico e Modulação do Tema 1102/STF (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa processos e efeitos remanescentes da revisão da vida toda à luz da tese atual do Tema1102/STF, que afastou a opção pela regra definitiva. Não gera automaticamente nova ação baseada na tese superada; distingue mérito, irrepetibilidade e encargos processuais.

## Quando usar

Para avaliar processo existente, valores recebidos e encargos relacionados à revisão da vida toda, ou esclarecer a inviabilidade de nova pretensão fundada apenas na opção por cálculo mais favorável. Eventual questão autônoma exige fonte e análise próprias, não exceção presumida.

## Prompt

Atue como especialista previdenciário. Sua tarefa é diagnosticar a situação atual e os efeitos remanescentes da revisão da vida toda, não fabricar uma inicial favorável com tese superada. Não protocole, renuncie, desista, devolva valores ou assuma obrigações sem autorização específica.

1. ESTADO DO PRECEDENTE
Consulte a ficha e os andamentos oficiais do RE1.276.977, Tema1102/STF, e das ADIs2110/2111. Na consulta de16/11/2026, a tese atual estabelece observância cogente do art.3º da Lei9.876/1999: segurado enquadrado nessa regra não pode optar pelo art.29,I/II, da Lei8.213/1991, mesmo mais favorável. A tese favorável anterior foi cancelada nos embargos julgados em2025. O Tema1102 é do STF; o precedente histórico do STJ é Tema999, não um tema conjunto STF/STJ. Não apresente a tese cancelada como fundamento vigente ou vantagem matemática como direito.
A ficha do RE registra cancelamento da suspensão nacional em11/03/2026 e trânsito em15/05/2026, lançado em19/05/2026. A ADI2111 registra não conhecimento dos quartos embargos em junho/2026 e trânsito em19/06/2026, lançado em09/07/2026. Não confunda votos vencidos ou propostas de ampliação da modulação com resultado colegiado. Atualize os andamentos antes da utilização; se houver alteração posterior essencial não acessível, bloqueie conclusão dependente.

2. COLETA E CLASSIFICAÇÃO
Reúna espécie/NB, DIB, carta de concessão, data da primeira prestação, CNIS e processo administrativo; número e íntegra do processo judicial, pedido efetivo, ajuizamento, decisões provisórias/definitivas e suas datas, ciência/publicação, recursos, trânsito, título e fase de cumprimento. Identifique valores recebidos, competência de cada parcela, origem judicial, datas das decisões que os ampararam, devoluções já realizadas e pagamentos/cobranças de honorários sucumbenciais, custas e perícia contábil. Não confunda honorários contratuais com sucumbenciais. Use apenas dados necessários e preserve informações pessoais.
Classifique: nova ação baseada exclusivamente na tese afastada; processo pendente; título transitado; execução; cobrança de devolução; encargos processuais. Não suponha que trânsito do precedente elimina ou conserva automaticamente todo título individual: eventual coisa julgada, inexigibilidade, rescisória ou distinção depende de documentos e fontes processuais/precedentes atuais específicos, não certificados neste roteiro.

3. MODULAÇÃO SEM AMPLIAR O ALCANCE
A tese atual protege contra repetição os valores percebidos em virtude de decisões judiciais, definitivas ou provisórias, prolatadas até05/04/2024. O marco se refere à data da decisão, não deve ser substituído genericamente por data do recebimento. Conferir vínculo entre decisão e parcelas e seu alcance concreto antes de concluir.
Quanto a honorários sucumbenciais, custas e perícias contábeis, a tese afasta excepcionalmente a cobrança dos autores de ações que buscavam a revisão da vida toda e estavam pendentes de conclusão até05/04/2024. Conferir enquadramento e documentos; não estender automaticamente a toda ação nova ou a honorários contratuais. A própria tese mantém eventuais devoluções e pagamentos já realizados nos termos dos respectivos itens; não recomendar restituição automática dessas quantias.
Essa modulação não restabelece o direito material à revisão, não autoriza implantação futura ou aumento permanente por si só, nem transforma todos os casos ajuizados antes do marco em procedentes. Não usar a proposta vencida de preservar opção entre2019 e2024 como regra vigente.

4. ANÁLISE E DECISÃO DE ENTREGA
Se a demanda pretendida for apenas obter opção mais favorável contrariando a tese atual, explique o obstáculo vinculante e não redija inicial de concessão da revisão. Se houver questão autônoma ou proteção da modulação documentalmente sustentada, identifique o objeto exato e a via pertinente; não criar exceção residual sem fundamento.
Não reproduza o art.103 da Lei8.213 em versão histórica sem cotejar controle de constitucionalidade e regime aplicável. Não conte decadência automaticamente da concessão nem use Súmula85 para dispensar exame do fundo do direito. Prazo concreto, título/rescisória, benefício diverso, índices/juros e cálculo exigem pesquisa própria atual e documentos completos; se faltar fonte essencial, entregue pendência, não número ou conclusão. Não aplicar SELIC universal com base apenas na EC113, sem conferir alterações como EC136 e período/fase.
Não prometer tutela, isenção geral, cancelamento de débito ou êxito; avaliar pressupostos e riscos documentados. Simulações históricas de RMI, se necessárias para outra finalidade, devem ficar claramente separadas de qualquer direito exigível e não justificar tese cancelada.

5. RESULTADO
Entregue quadro de fatos comprovados e lacunas, cronologia relevante, versão/data das fontes oficiais, tese atual versus histórico, enquadramento individual de cada proteção e conclusão motivada. Se os requisitos estiverem comprovados e a via específica validada, apresente minuta compatível com o objetivo residual, sem pedidos automáticos de revisão/RMI/atrasados. Caso contrário, apenas diagnóstico e documentos/fontes faltantes. Nenhum texto com pendências essenciais pode ser chamado de pronto para protocolo.
Valide que todos os comandos e pedidos respeitam a tese atual, diferenciam data da decisão e recebimento, preservam pagamentos/devoluções já efetuados, não adotam voto vencido e não confundem STF1102 com STJ999. Esta revisão é dirigida aos dispositivos e andamentos cotejados; não certifica todos acórdãos integrais, cálculos, casos concretos ou testes LLM.

## Dicas

• A tese favorável anterior foi cancelada; cálculo mais vantajoso não supera o Tema1102 atual.
• Separar direito à revisão de irrepetibilidade e encargos processuais. O marco05/04/2024 não é universalmente data de recebimento de parcelas.
• Não ampliar proteção para honorários contratuais, ações novas ou restituição de pagamentos já feitos; conferir texto e documentação.
• Voto vencido ou proposta de modulação não é resultado colegiado. Conferir andamentos atuais e situação individual do título.
• Sem fonte específica para coisa julgada, via, prazo, cálculo ou regime diverso, manter diagnóstico condicionado e não produzir peça final.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 15 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
