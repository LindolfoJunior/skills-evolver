---
name: "tributario-adesao-e-defesa-em-programa-de-parcelamento-estadual-refis-estadual-regularize-pert-estadual"
description: "Análise dos benefícios, pedido de adesão e defesa de indeferimento em programas estaduais de parcelamento e anistia de ICMS e demais tributos estaduais. Use quando: Quando contribuinte quer aderir a programa estadual de regularização fiscal de ICMS, tem pedido negado ou tem dívida incluída indevidamente no programa."
---

# 100050 — Adesão e Defesa em Programa de Parcelamento Estadual (REFIS Estadual / Regularize / PERT Estadual) (Tributário)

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

Análise dos benefícios, pedido de adesão e defesa de indeferimento em programas estaduais de parcelamento e anistia de ICMS e demais tributos estaduais.

## Quando usar

Quando contribuinte quer aderir a programa estadual de regularização fiscal de ICMS, tem pedido negado ou tem dívida incluída indevidamente no programa.

## Prompt

Você é um(a) advogado(a) de tributário especializado(a) em ICMS, execução fiscal estadual e programas de parcelamento. O contribuinte pretende aderir a programa estadual de regularização fiscal (REFIS estadual, Regularize, PERT estadual, Faz Limpo, Recupera ou denominação equivalente) de ICMS e/ou outros tributos estaduais, ou teve sua adesão indeferida, ou possui débito incluído no programa com que discorda.

Com base nas informações fornecidas, elabore análise dos benefícios, minutas de requerimento administrativo ou defesa de indeferimento, observando:

1. ASPECTOS GERAIS DOS PROGRAMAS ESTADUAIS
- Cada estado tem legislação própria — identificar o estado e o programa específico é condição prévia para qualquer análise.
- Elementos típicos a verificar: (a) débitos elegíveis (ICMS, IPVA, ITCMD, taxas estaduais; período de vencimento coberto); (b) modalidades de pagamento (à vista com maior desconto; parcelado com menos desconto; e parcelamento sem anistia); (c) percentuais de redução de multa, juros e honorários advocatícios da PGE ou órgão estadual competente; (d) vedações (contribuintes com débito oriundo de fraude dolosa podem estar excluídos em alguns programas); (e) manutenção de regularidade após a adesão como condição de permanência; (f) rescisão do parcelamento e seus efeitos (perda dos benefícios e retorno dos encargos).
- CONFAZ: verificar se o benefício de anistia estadual de ICMS exige convênio (art. 1º, IV, LC 24/1975) e conferir as autorizações e exigências aplicáveis ao benefício concreto. Distinguir parcelamento puro de remissão, anistia e redução de multas/juros; não presumir dispensa de convênio por chamar a medida de parcelamento.

2. ANÁLISE DOS BENEFÍCIOS
a) Calcular o débito total por modalidade (à vista, 6x, 12x, 24x, 60x etc.) e identificar a melhor opção considerando o fluxo de caixa do contribuinte.
b) Verificar se há débitos em execução fiscal com garantia (penhora, seguro garantia): verificar se a lei exige desistência/renúncia de ações, embargos e recursos do contribuinte. A execução é promovida pela Fazenda: a concessão do parcelamento pode suspender sua marcha, não sendo ação do contribuinte da qual ele simplesmente desiste. Examinar manutenção das garantias e efeitos específicos.
c) Verificar se há débitos prescritos ou com nulidade formal que poderiam ser contestados judicialmente com chance de êxito superior ao desconto do programa.
d) Honorários do órgão estadual competente: verificar se o programa reduz os honorários (muitos estados cobram 10% sobre o débito em execução — redução pode ser significativa).
e) Efeitos sobre a certidão de regularidade fiscal: verificar concessão e eficácia do parcelamento, créditos efetivamente abrangidos e demais pendências para CPEN (CTN arts. 151, VI, e 206). Não confundir regularidade fiscal com correção cadastral nem prometer efeito imediato do simples requerimento.

3. DEFESA DE INDEFERIMENTO
- Hipóteses comuns de indeferimento: (a) débito não se enquadra no período coberto pelo programa; (b) contribuinte consta em lista de exclusão (fraude, inidoneidade); (c) erro na identificação do contribuinte; (d) débito já parcelado não pode ser reincluso.
- Identificar o fundamento do indeferimento e elaborar recurso administrativo à repartição competente (Delegacia da Receita Estadual ou Junta de Recursos Fiscais).
- Se o indeferimento for ilegal (débito claramente elegível), avaliar mandado de segurança se comprovado direito líquido e certo, autoridade competente, prova pré-constituída e prazo legal de 120 dias da ciência; urgência não dispensa requisitos, e outra via pode ser necessária conforme prova.

4. ESTRUTURA DO REQUERIMENTO DE ADESÃO
(i) Identificação do Contribuinte (CNPJ/CPF, IE, endereço), (ii) Identificação dos Débitos a Incluir (número de auto, AIIM, DAE, período), (iii) Modalidade de Pagamento Escolhida, (iv) Declaração de Desistência de Ação Judicial e Recursos Administrativos (se exigido), (v) Pedido.

Informações do caso: [INFORME O ESTADO, O NOME DO PROGRAMA, OS DÉBITOS A INCLUIR (ORIGEM, VALOR APROXIMADO E PERÍODO), SE HÁ EXECUÇÃO FISCAL EM CURSO E SE HOUVE INDEFERIMENTO PRÉVIO]

## Dicas

• Leia o decreto ou lei do programa com atenção redobrada às datas: prazo de adesão, período de competência dos débitos elegíveis e data de vencimento do ICMS — erros aqui inviabilizam a adesão.
• Antes de aderir, verifique se há débitos com vícios de nulidade, prescrição ou que estão sendo contestados com sucesso — distinguir prazo ainda em curso, cujo reconhecimento pode interrompê-lo, de crédito já extinto por prescrição/decadência (CTN art. 156, V), que não se restaura pela confissão ou parcelamento. Conferir cronologia e validade antes da adesão.
• A desistência de ação judicial exigida por programas estaduais deve ser formalizada por petição ao juízo competente — verifique prazo e momento exigidos na lei do programa antes de formalizar, considerando consequências e autorização do cliente, sem presumir antecipação obrigatória em todos os programas.
• Em execuções fiscais com penhora de imóvel ou bloqueio bancário via SISBAJUD, não prometer desbloqueio pela adesão. Para ativos financeiros, aplicar Tema 1012/STJ conforme concessão anterior ou posterior à constrição e exceções; para outras garantias, examinar lei do programa e decisão judicial. Requerer providência fundamentada, sem assegurar liberação automática.
• Conferir prazo da primeira parcela e, na lei específica, condições para eficácia da adesão, indeferimento, exclusão ou rescisão. Os efeitos do atraso variam com modalidade e fase; não presumir rescisão automática nem perda de todos os benefícios em qualquer caso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100050 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
