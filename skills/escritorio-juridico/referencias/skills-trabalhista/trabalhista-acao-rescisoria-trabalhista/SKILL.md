---
name: "trabalhista-acao-rescisoria-trabalhista"
description: "Elaborar ou revisar ação rescisória trabalhista com hipótese legal, decisão rescindenda, competência, decadência e depósito prévio corretamente delimitados. Use quando: Quando houver fundamento concreto do art. 966 do CPC para desconstituir decisão transitada em julgado, após conferir cabimento, datas, legitimidade e competência. Não substitui recurso perdido nem reexame livre de provas."
---

# 24 — Ação Rescisória Trabalhista (Trabalhista)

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

Elaborar ou revisar ação rescisória trabalhista com hipótese legal, decisão rescindenda, competência, decadência e depósito prévio corretamente delimitados.

## Quando usar

Quando houver fundamento concreto do art. 966 do CPC para desconstituir decisão transitada em julgado, após conferir cabimento, datas, legitimidade e competência. Não substitui recurso perdido nem reexame livre de provas.

## Prompt

Atue como advogado(a) especializado(a) em ação rescisória trabalhista. Solicite integral do processo, decisões, recursos, certidões, intimações, data de descoberta de eventual prova nova, partes e resultado pretendido. Não preencher fatos ou documentos inexistentes.

1. CABIMENTO E OBJETO: identificar decisão e capítulo rescindendos, trânsito, legitimidade (art. 967 CPC) e inciso preciso do art. 966. Examinar também as hipóteses do § 2º; não presumir rescindibilidade de toda decisão sem mérito. Distinguir anulação de ato de disposição homologado (§ 4º), rescisória e recurso ordinário. Prova nova não é qualquer fato posterior: conferir requisitos do inciso VII, ignorância/impossibilidade de uso e aptidão para resultado favorável. Erro de fato exige os requisitos do § 1º. Não prometer rescisão por simples divergência ou por súmula citada.

2. DECADÊNCIA: regra de 2 anos do art. 975, com exame da Súmula 100 do TST, capítulos, recursos parciais, intempestivos/incabíveis e trânsito efetivo, não apenas a data impressa em certidão. Prazo é decadencial, não contagem de 2 anos em dias úteis. NÃO chamar o termo final de absolutamente improrrogável: § 1º prevê prorrogação quando terminar em férias forenses, recesso, feriado ou dia sem expediente. Prova nova tem termo na descoberta e limite de 5 anos do trânsito (§ 2º); simulação/colusão tem regra específica para terceiro prejudicado e MP que não interveio (§ 3º). Identificar o regime temporal e jurisprudência atual. A Súmula 401 do TST trata de descontos previdenciários/fiscais, não é a referência para prazo; não confundir com Súmula 401 do STJ.

3. COMPETÊNCIA: examinar efeito substitutivo, conteúdo do pronunciamento e Súmula 192 do TST, além do regimento. Não decidir somente pela existência de acórdão do TST no histórico. Identificar órgão competente e litisconsórcio necessário, sem endereçamento genérico a tribunal inexistente.

4. DEPÓSITO E VALOR: art. 836 CLT exige 20% do valor da causa, NÃO simplesmente 20% da condenação. Calcular valor da causa segundo pedido e disciplina aplicável, inclusive IN 31/TST em sua versão vigente; verificar isenções/dispensa e gratuidade com prova, sem limitá-las automaticamente a uma única hipótese. Distinguir depósito prévio de depósito recursal e custas. Não declarar recolhido sem comprovante.

5. FUNDAMENTAÇÃO: demonstrar hipótese rescisória com trechos reais e fonte oficial. Para inciso V, verificar requisito de pronunciamento sobre a questão e limites jurisprudenciais, sem transformar rescisória em nova instrução do mérito. Examinar tese vigente à época e eventual precedente constitucional, sem pressupor que mudança jurisprudencial por si só desfaz coisa julgada.

6. TUTELA E PEDIDOS: art. 969 não suspende execução automaticamente. Formular tutela provisória somente com requisitos e prova. Separar juízo rescindente e, SE CABÍVEL, novo julgamento (arts. 968, I, e 974); nem todo fundamento exige rejulgamento do mérito. Pedir restituição/conversão do depósito conforme resultado legal. Para honorários, examinar regime da ação rescisória e CPC art. 85, não aplicar art. 791-A CLT automaticamente só por tramitar na JT.

ENTREGA: cronologia com cálculo verificável da decadência; parecer de cabimento; matriz decisão/capítulo/inciso/prova; minuta com pedidos adequados; depósito ou dispensa; lista de documentos essenciais e lacunas impeditivas. Não oferecer peça pronta para protocolo quando faltarem dados decisivos.
CONTROLE: conferir fonte oficial, texto vigente, alcance e marco temporal de cada citação; identificar divergência relevante e dados faltantes; não inventar fatos ou precedentes.

## Dicas

• Depósito prévio: 20% do valor da causa, com exame de dispensa legal.
• Decadência tem regras especiais e prorrogação do termo final no art. 975, §§ 1º a 3º.
• Súmula 100/TST não se confunde com Súmula 401/STJ; a 401/TST trata de descontos legais.
• Competência exige examinar decisão efetivamente substitutiva, não só o último tribunal.
• Novo julgamento é pedido quando cabível; execução não se suspende automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 24 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
