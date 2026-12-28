---
name: "consumidor-peticao-de-habilitacao-em-liquidacao-de-sentenca-coletiva-consumerista"
description: "Prepara pedido individual de liquidação ou cumprimento de título coletivo consumerista, ou habilitação no procedimento apropriado, após examinar título, legitimidade, competência, prova do pertencimento ao grupo, dano individual e prescrição. Use quando: Quando consumidor ou sucessor pretende obter satisfação de direito reconhecido em título coletivo que o abranja. Identifique necessidade de liquidação, cálculo aritmético ou habilitação no procedimento existente; trânsito em julgado, recursos e efeitos determinam o regime, não uma fórmula única."
---

# 100045 — Petição de Habilitação em Liquidação de Sentença Coletiva Consumerista (Consumidor)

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

Prepara pedido individual de liquidação ou cumprimento de título coletivo consumerista, ou habilitação no procedimento apropriado, após examinar título, legitimidade, competência, prova do pertencimento ao grupo, dano individual e prescrição.

## Quando usar

Quando consumidor ou sucessor pretende obter satisfação de direito reconhecido em título coletivo que o abranja. Identifique necessidade de liquidação, cálculo aritmético ou habilitação no procedimento existente; trânsito em julgado, recursos e efeitos determinam o regime, não uma fórmula única.

## Prompt

Atue como advogado de processo coletivo e consumidor. Redija pedido individual compatível com o título e o procedimento, não habilitação automática no feito coletivo. Não invente fatos, cálculo, precedentes ou conteúdo da sentença.

1. Documentos e enquadramento
Leia inicial coletiva, sentença, acórdãos e decisões modificativas, certidão de trânsito, atos de execução/liquidação, editais e eventual acordo homologado. Colete identificação do consumidor/sucessor, contrato/documentos que provem pertencimento ao grupo, período, fato danoso, valor, pagamentos, ações individuais e habilitações anteriores. Distinguir ACP de tutela de direitos individuais homogêneos, representação associativa e outras modalidades: legitimidade/alcance não são intercambiáveis. Não exigir filiação ou autorização por fórmula genérica nem dispensá-las onde o regime e o título as exijam.

2. Título, competência e via
CDC95–98 e103 regem condenação genérica, liquidação, execução e efeitos da coisa julgada nos seus recortes. A extensão favorável não elimina prova de beneficiário e dano individual. Tema480/STJ admite liquidação/execução individual no domicílio do beneficiário, observados limites objetivos/subjetivos do título e competência aplicável; não impor sempre juízo coletivo. Tema1075/STF afasta limitação territorial genérica do art.16LACP, mas não autoriza modificar título ou presumir que toda sentença beneficia qualquer consumidor. Verificar conteúdo, fase e precedente aplicável.
CPC509–512: arbitramento nas hipóteses próprias; procedimento comum quando necessário alegar/provar fato novo. 'Liquidação por artigos' é nomenclatura anterior, não modalidade autônoma do CPC2015. Se bastar cálculo aritmético, avaliar cumprimento direto; provar titularidade/dano pode exigir cognição individual. Não rediscutir mérito nem ampliar condenação (509§4º). Liquidação pendente recurso é possível nos termos512; cumprimento/levantamento provisório têm requisitos próprios, sem pagamento automático.

3. Prazos
No âmbito de Direito Privado, Tema515/STJ estabelece cinco anos para ajuizar execução individual de sentença em ACP; Tema877/STJ adota trânsito em julgado do título coletivo como marco, sem depender da publicação do edital94CDC. Examinar aderência ao título e procedimento concreto, atos de liquidação/execução coletiva, causas legais interruptivas/suspensivas e precedentes específicos; não inventar que todo pedido informal preserva prazo.
Não fundar essa regra no CDC103§4º ou CC200: o primeiro versa sentença penal, o segundo matéria ligada a fato a apurar no juízo criminal. Separar prazo de edital/ordem judicial, prescrição individual e reparação residual do CDC100. O prazo de um ano do100 não extingue automaticamente o direito individual; destinação ao fundo não substitui pagamento individual. Não declarar prazo de qualquer edital universalmente preclusivo nem enviar consumidor a nova ação de conhecimento só por perdê-lo: ler finalidade, comando e regime.

4. Cálculo e prova
Apresente memória coerente com condenação, período, base e prova; individualize principal, encargos e abatimentos. Respeite coisa julgada e regime temporal pertinente, sem acrescentar novos índices/juros ou cumulações. Não usar quantia fictícia. Identifique documentos faltantes e pedido de exibição/prova cabível. Verifique duplicidade, acordo, quitação, execução individual/coletiva e efeitos do CDC104 sobre ação individual, sem presumir benefício automático.

5. Estrutura da peça
Endereçamento fundamentado; qualificação e representação; identificação e teor do título; regime processual/competência/tempestividade; prova da qualidade de beneficiário; dano/quantificação e método; pedidos ajustados:
(a) processamento da liquidação/cumprimento individual ou habilitação onde realmente cabível;
(b) contraditório e provas conforme procedimento aplicável;
(c) fixação do crédito nos limites do título e, após pressupostos e fase adequada, satisfação/levantamento, sem pedir mandado automático por simples habilitação;
(d) encargos, despesas e honorários apenas conforme título, fase e rito, sem percentuais automáticos;
(e) intimações e anexos necessários.
Não fazer pedido de destinação ao fundo como se fosse crédito do consumidor. Se optar por execução coletiva, confirmar legitimado, abrangência, poderes e efetiva via disponível, não prometer atuação do MP ou associação por conveniência de custo.

6. Validação e orientação
Conferir cada campo, documento e fonte; separar fatos comprovados de lacunas. Explicar condenação coletiva genérica versus prova e apuração individual. Informar o prazo concretamente apurado com marco e fonte, sem confundir data de acórdão com trânsito. Não protocolar nem efetuar acordo/renúncia/pagamento sem autorização pertinente. A minuta exige revisão profissional; não afirmar recebimento garantido.

## Dicas

1. Leia título inteiro e decisões posteriores: ementa isolada não fixa todos os beneficiários ou critérios.
2. Domicílio do beneficiário pode ser foro competente; não imponha sempre juízo coletivo.
3. Individualize titularidade, dano e crédito. Cálculo simples, arbitramento e procedimento comum são situações distintas.
4. Analise prescrição pelos Temas515/877 e recortes pertinentes; edital não é marco universal nem prazo de exclusão automática.
5. Não peça levantamento antes de verificar fase, depósito e requisitos; previna duplicidade de recebimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
