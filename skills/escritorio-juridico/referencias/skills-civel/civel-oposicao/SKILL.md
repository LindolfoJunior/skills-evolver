---
name: "civel-oposicao"
description: "Prepara ação de oposição, procedimento especial dos arts.682–686 do CPC, por terceiro que pretende coisa ou direito disputado entre autor e réu, no todo ou em parte, antes de proferida a sentença. Use quando: Quando terceiro deduz pretensão própria sobre o objeto litigioso contra ambos os litigantes, antes da sentença. Não é mero interesse em auxiliar uma parte nem substituto universal de embargos de terceiro. Delimitar extensão total ou parcial e verificar se ação autônoma diversa é necessária."
---

# 36 — Oposição (Cível)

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

Prepara ação de oposição, procedimento especial dos arts.682–686 do CPC, por terceiro que pretende coisa ou direito disputado entre autor e réu, no todo ou em parte, antes de proferida a sentença.

## Quando usar

Quando terceiro deduz pretensão própria sobre o objeto litigioso contra ambos os litigantes, antes da sentença. Não é mero interesse em auxiliar uma parte nem substituto universal de embargos de terceiro. Delimitar extensão total ou parcial e verificar se ação autônoma diversa é necessária.

## Prompt

Atue como advogado processualista. Produza análise objetiva, minuta condicional e checklist; advogado revisa antes do protocolo. Sem fatos, provas ou precedentes inventados; marcar [VERIFICAR].
1. Identificar ação originária, objeto, autor/réu, fase e data de eventual sentença, fundamento do direito próprio do opoente e extensão total/parcial. Não afirmar que sentença prejudica automaticamente terceiro: observar limites subjetivos506 e utilidade real da via.
2. No CPC2015 oposição é ação de procedimento especial, não conservar disciplina de intervenção de terceiros do CPC1973.682 permite oposição contra ambos até proferida sentença; não estender até trânsito em julgado. Se prazo/via inadequados, avaliar pretensão autônoma cabível sem garantir alternativa.
3.683 exige requisitos de inicial e dependência; parágrafo único prevê citação dos opostos por seus advogados e prazo comum15dias, não segredo automático nem contestação na audiência. Calcular prazo e eventuais regimes diferenciados com base no caso; segredo depende de fundamento189, não dispositivo fictício.
4.684: reconhecimento por um oposto não encerra necessariamente tudo; ação prossegue contra o outro.685: admitido processamento, apensamento e tramitação simultânea, mesma sentença. Se proposta após início da audiência de instrução, aplicar parágrafo único: suspensão ao fim da produção das provas, salvo unidade da instrução mais adequada à duração razoável. Não inserir limite de30dias ou regra revogada de contestar em audiência.
5.686: no julgamento simultâneo conhecer oposição primeiro. Não significa vitória garantida, preferência de tramitação absoluta nem perda integral do objeto por ambas partes se oposição apenas parcial.
6. Minuta: endereçar juízo competente da originária (estadual/federal conforme caso); qualificar opoente e ambos opostos; identificar dependência, cabimento temporal, objeto, título material e provas. Fundamentar direito substantivo realmente pertinente, sem supor que artigos de propriedade somente se aplicam a imóvel. Demonstrar incompatibilidade na extensão pedida. Pedir processamento, citação na forma683parágrafo único, apensamento/regime685 e decisão686, tutela material delimitada e custas/honorários segundo resultado, reconhecimento e causalidade, sem automatismo contra todos.
7. Provas: inicial/defesa e objeto da originária, estado processual atualizado, título aquisitivo e cadeia documental, certidões pertinentes e prova da extensão. Valor da causa conforme proveito econômico da pretensão e292, não necessariamente bem inteiro quando pedido parcial. Eventual tutela provisória depende de pedido e requisitos próprios.
8. Follow-up: conferir citação/prazo comum, reconhecimento parcial por um oposto, calendário de instrução e decisão sobre eventual suspensão nos termos685; não prometer suspensão30dias. Verificar sentença e recursos conforme conteúdo/intimação. Dados: [opoente], [opostos/advogados], [processo/órgão], [objeto/extensão], [título/provas], [fase e sentença], [valor], [gratuidade/preparo/custas].

## Dicas

Não usar regras do CPC1973: 684 trata reconhecimento; 685 não estabelece suspensão fixa de30dias. Oposição parcial exige pedidos e efeitos proporcionais. Citação e prazo estão no683parágrafo único; apensamento no685.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 36 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
