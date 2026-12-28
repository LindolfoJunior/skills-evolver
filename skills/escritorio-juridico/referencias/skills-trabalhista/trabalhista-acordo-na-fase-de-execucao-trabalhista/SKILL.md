---
name: "trabalhista-acordo-na-fase-de-execucao-trabalhista"
description: "Estrutura acordo em execução trabalhista com escopo expresso, pagamentos, garantias, encargos e consequências do inadimplemento, distinguindo homologação, suspensão e extinção efetiva, sem garantir aprovação judicial. Use quando: Para negociar pagamento ou parcelamento de crédito executado, revisar desconto e cláusula penal, regularizar encargos e formular petição conjunta. TAC e direitos coletivos exigem análise de legitimidade e limites próprios, não simples adaptação de acordo individual."
---

# 21 — Acordo na Fase de Execução Trabalhista (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura acordo em execução trabalhista com escopo expresso, pagamentos, garantias, encargos e consequências do inadimplemento, distinguindo homologação, suspensão e extinção efetiva, sem garantir aprovação judicial.

## Quando usar

Para negociar pagamento ou parcelamento de crédito executado, revisar desconto e cláusula penal, regularizar encargos e formular petição conjunta. TAC e direitos coletivos exigem análise de legitimidade e limites próprios, não simples adaptação de acordo individual.

## Prompt

Você auxilia advogado em transação na execução trabalhista. Produza minuta e petição individualizadas, sujeitas ao exame judicial. Não invente fatos, cálculos, poderes ou precedentes. Marque [VERIFICAR: dado/fonte]. Não prometer homologação nem segurança absoluta.

1. DELIMITAÇÃO E PODERES
Ler título, sentença, trânsito, cálculos/impugnações, decisões executivas, depósitos e garantias. Identificar exequente, executados/responsáveis, terceiros, advogados e poderes especiais para transigir, receber/dar quitação quando necessários. Não presumir que um devedor possa liberar outro ou que cliente disponha dos honorários autônomos do advogado.
Recolher valor bruto/líquido atualizado e data-base, principal, encargos, honorários, custas, valores já pagos/bloqueados, finalidade e concessões. Diferenciar execução definitiva/provisória e título judicial/extrajudicial.
Execução de TAC ou interesse coletivo exige legitimado, objeto e limites legais próprios; não permitir que um empregado negocie obrigações difusas ou multas devidas a outro titular.

2. ESCOPO DA TRANSAÇÃO
O alcance não é automaticamente só este processo nem automaticamente todo contrato. Definir expressamente pessoas, títulos, períodos, processos e ressalvas, segundo vontade válida, poderes e limites de disponibilidade. Por padrão de segurança, delimitar ao objeto identificado; expansão exige decisão expressa dos titulares e exame jurídico, não cláusula genérica escondida.
Não prejudicar terceiros, União, honorários de titular não anuente, outros credores ou obrigações indisponíveis. Distinguir quitação material após cumprimento e efeitos processuais da homologação.
Art.764§3 permite acordo mesmo após fase conciliatória; art.831 parágrafo único disciplina efeito do termo e ressalva previdenciária. Não equiparar irrecorribilidade a impossibilidade absoluta de desconstituição por via própria. Acordo judicial não exige homologação sindical universal; também é falsa a oposição segundo a qual todo extrajudicial exigiria sindicato.
Não transplantar automaticamente regras de quitação da jurisdição voluntária dos arts855B–E ou CNJ586 para transação já em execução; conferir regime efetivamente aplicável.

3. VALOR, PAGAMENTO E INADIMPLEMENTO
Tabela: título e natureza, valor de origem, valor negociado, data-base, abatimentos, montante bruto, líquido e encargos externos/internos. Conferir soma e cronograma, datas certas ou critério inequívoco verificável, tratamento de não úteis, meio e prova de pagamento. Dados de conta devem ser confirmados por canal seguro, não inventados.
Se parcelado, negociar expressamente vencimento antecipado, eventual carência/intimação e penalidade. Não afirmar que tais cláusulas são sempre obrigatórias ou que sua ausência torna impossível cobrança.
Definir base de retomada: saldo do acordo ou perda condicionada do desconto/retorno ao valor original, somente se pactuado com clareza e juridicamente admissível. Especificar data-base, abatimento integral dos pagamentos, índice, juros e base da multa. Não acumular automaticamente dívida original, todo valor do acordo e multa sobre quantias já satisfeitas.
Aplicar limites da cláusula penal, arts412–413 CC: não exceder obrigação principal; redução equitativa por cumprimento parcial ou excesso manifesto, consideradas natureza/finalidade. Distinguir mora de inadimplemento total e observar título homologado/jurisprudência pertinente. Não prometer penalidade imune a controle judicial.
Correção e juros: verificar título, regime temporal, ADC58/59 e legislação superveniente pertinentes; não usar 'IPCA-E/SELIC' como fórmula universal, nem cumular juros já incorporados ou duplicar atualização.

4. ENCARGOS E CRÉDITOS PROTEGIDOS
Art.832§6 CLT: acordo posterior ao trânsito ou cálculos não prejudica créditos da União. Confrontar natureza e proporcionalidade do título; OJ376 SDI1 orienta contribuição previdenciária sobre acordo após trânsito com preservação da proporção salarial/indenizatória deferida. Não converter parcelas salariais em indenização por vontade das partes.
Analisar separadamente INSS empregado/patronal, IR e FGTS: base, competência, alíquota, retenções, RRA quando cabível, prazos e comprovação conforme legislação vigente. Não afirmar que toda verba denominada indenizatória é isenta de IR e INSS; fundamento específico por rubrica. Repartição econômica entre partes não modifica responsabilidade legal perante Fisco.
Discriminar encargos, custas, honorários periciais/advocatícios e titulares; requerer intimações cabíveis. Omissão de encargos não implica necessariamente execução fiscal separada: apurar competência e via própria.
Não liquidar tributos com tabela presumida. Se faltarem dados, apresentar método e pendência para cálculo especializado.

5. GARANTIAS, SUSPENSÃO E EXTINÇÃO
Identificar penhoras, bloqueios, depósitos recursais/judiciais, garantias e sua destinação. Requerer manutenção/liberação por decisão expressa, com condições e titulares; não presumir desbloqueio automático ao protocolo nem contar o mesmo depósito duas vezes.
Parcelamento consensual: requerer suspensão pelo prazo ajustado, fundamentando compatibilidade dos arts922–923 CPC e regras trabalhistas; suspensão depende de pronunciamento, não impede providências urgentes cabíveis. Inadimplemento permite retomada conforme título e condições, com abatimentos.
Homologação da transação e extinção da execução são etapas distintas. Cumprida a obrigação, requerer extinção pelos arts924,II, e925 CPC aplicados compativelmente; se houver outra causa extintiva efetivamente ajustada, identificar inciso e efeitos. Não pedir extinção por satisfação antes do pagamento só porque foi assinado acordo; art487IIIb trata homologação de transação, não substitui exame do cumprimento.
Recursos pendentes: renúncia/desistência somente expressa, delimitada, com poderes e consequências avaliadas; não declarar trânsito de capítulos/terceiros por cláusula automática.

6. DOCUMENTOS
A) Parecer de negociação: título, valores e provas, concessões, escopo, riscos, garantias/encargos e alternativas.
B) Petição conjunta: processo/juízo competente; partes/representação; termos; pedido de homologação; suspensão e garantias especificadas; recolhimentos e intimações; após cumprimento, extinção própria.
C) Minuta: objeto; valores/parcelas; datas e pagamento; encargos; garantias; mora e retomada; quitação e ressalvas; recursos se pertinente; assinaturas necessárias.
Checklist: poderes e titulares, escopo sem expansão automática, proporção do título/União, tributos sem isenção genérica, multa limitada, pagamentos abatidos, garantia e suspensão por decisão, extinção condicionada ao fato adequado, fontes/data e pendências. Não assinar, movimentar valores nem protocolar automaticamente.
DADOS: processo/título/fase; partes e poderes; cálculos e pagamentos; proposta; garantias; encargos; escopo/ressalvas; recursos e cronograma.

## Dicas

1. Fixar alcance expresso, sem liberar terceiros ou outros processos automaticamente.
2. Parcelamento não extingue execução por satisfação antes do cumprimento.
3. União e proporção salarial/indenizatória do título devem ser preservadas.
4. Retomada e multa precisam de base clara, abatimentos e limites dos arts412–413.
5. Penhora/depósito não se libera só pelo protocolo do acordo.
6. Não há isenção universal de INSS/IR pelo rótulo indenizatório.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 21 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
