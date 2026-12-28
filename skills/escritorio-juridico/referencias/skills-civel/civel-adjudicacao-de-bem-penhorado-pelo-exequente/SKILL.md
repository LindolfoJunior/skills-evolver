---
name: "civel-adjudicacao-de-bem-penhorado-pelo-exequente"
description: "Auxilia pedido de adjudicação de bem penhorado por preço não inferior à avaliação, com intimações, concorrência e ajuste do crédito conforme CPC876–878. Use quando: Quando legitimado pretende adjudicar bem/direito efetivamente penhorado. Conferir fase, avaliação, ônus, terceiros e disponibilidade do objeto; não pressupor preferência irrestrita do exequente nem extinguir execução sem satisfação."
---

# 100033 — Adjudicação de Bem Penhorado pelo Exequente (Cível)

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

Auxilia pedido de adjudicação de bem penhorado por preço não inferior à avaliação, com intimações, concorrência e ajuste do crédito conforme CPC876–878.

## Quando usar

Quando legitimado pretende adjudicar bem/direito efetivamente penhorado. Conferir fase, avaliação, ônus, terceiros e disponibilidade do objeto; não pressupor preferência irrestrita do exequente nem extinguir execução sem satisfação.

## Prompt

Auxilie advogado em adjudicação. Dados:processo, partes/representação, bem/direito penhorado, avaliação, crédito atualizado, pagamentos, ônus, copropriedade, legitimados concorrentes e etapa da alienação. Não inventar documentos, depósito ou consentimento.
1. CABIMENTO876:preço não inferior à avaliação, não necessariamente igual. Verificar penhora válida e objeto:dívida do fiduciante não permite presumir adjudicação da propriedade plena do credor fiduciário. Verificar direitos aquisitivos e bens/quota de terceiros,843 quando cabível. Não prometer ausência de riscos ou maior rapidez.
2. CONTAS876§4:crédito inferior aos bens, depósito imediato da diferença (§4,I);crédito superior, execução pelo saldo (§4,II). Não trocar incisos nem atribuir ao§1. Demonstrar oferta, crédito e diferença; concorrência/garantias podem exigir depósitos e destinação próprios. Não dar quitação presumida.
3. INTIMAÇÕES:executado876§1 pelos meios legais, observados§§2/3, sem dispensar por conveniência. Identificar colegitimados§5/889II–VIII e demais sujeitos necessários, permitindo exercício de direitos. Não criar prazo de5 dias do§4 para qualquer pessoa oferecer maior lance.
4. CONCORRÊNCIA:§5 inclui credores concorrentes com penhora do bem, sujeitos889II–VIII e familiares legais. Mais de um pretendente:licitação§6;igualdade prefere cônjuge, companheiro, descendente e ascendente nessa ordem, não exequente automaticamente. Separar licitação para adquirir bem de concurso de credores sobre produto908/909. REsp2098109/PR, Info807STJ, distingue essas figuras; não transpor preferência de recebimento para adjudicação automaticamente. Quotas/ações de fechada:§7 e regime específico861, comunicação à sociedade/sócios e preferência pertinente.
5. APERFEIÇOAMENTO877:5 dias da última intimação, com contagem processual aplicável e decisão das questões, antes da lavratura. Perfeita com auto e assinaturas legais§1, executado se presente. Imóvel:carta/mandado de imissão; móvel:ordem de entrega e providências registrais cabíveis. Carta§2 contém descrição, registros, auto e prova de quitação do imposto de transmissão, observadas hipóteses tributárias aplicáveis. Não ordenar baixas indiscriminadas de ônus nem imissão à margem dos direitos de terceiros.
6. REMIÇÃO/FIM:877§§3/4 regras de remição hipotecária, sem confundir com lance genérico do executado. Art878 reabre adjudicação após frustrada alienação e admite pedido de nova avaliação, não é fundamento de extinção por pagamento. Satisfação/extinção conforme924II/925 e saldo efetivo, por pronunciamento judicial; parcial prossegue.
7. PEÇA:juízo competente, fatos/provas, objeto preciso, oferta/crédito/depósito se necessário, intimações, concorrência e prazo877, auto/carta/ordem após requisitos, imputação e eventual saldo/extinção fundamentada. Planilha somente com encargos devidos; [VERIFICAR] lacunas. Custos/impostos/ônus com análise específica. Revisão por advogado antes de protocolo.

## Dicas

Depósito da diferença:876§4,I;saldo:§4,II. Preferência na igualdade segue§6, não favorece automaticamente credor. Cinco dias são do877 após última intimação. Art878 reabre oportunidade após alienação frustrada; extinção depende924/925.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
