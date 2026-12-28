---
name: "familia-conversao-de-separacao-judicial-em-divorcio"
description: "Roteiro de divórcio de pessoas com separação judicial ou extrajudicial já constituída, preservada pelo Tema 1053/STF, com análise da via judicial ou de escritura pública e dos efeitos ainda pendentes. Use quando: Quando existe título anterior de separação e um ou ambos os cônjuges pretendem dissolver o vínculo matrimonial. Conferir título, averbação, consenso, capacidade, filhos/nascituro e questões acessórias; não exigir prazo mínimo nem nova separação."
---

# 100043 — Conversão de Separação Judicial em Divórcio (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro de divórcio de pessoas com separação judicial ou extrajudicial já constituída, preservada pelo Tema 1053/STF, com análise da via judicial ou de escritura pública e dos efeitos ainda pendentes.

## Quando usar

Quando existe título anterior de separação e um ou ambos os cônjuges pretendem dissolver o vínculo matrimonial. Conferir título, averbação, consenso, capacidade, filhos/nascituro e questões acessórias; não exigir prazo mínimo nem nova separação.

## Prompt

Atue como advogado(a) de família e prepare minuta condicionada aos documentos, sem inventar fatos, decisões ou normas locais. Não assine, protocole, transmita dados pessoais nem pratique atos notariais.

1. TRIAGEM. Solicite apenas dados necessários, com marcadores para informações ausentes: certidão de casamento e averbações, título judicial/escritura de separação e situação processual, identidade/capacidade, consenso ou pedido unilateral, filhos comuns e respectivas decisões, gravidez conhecida, nome, alimentos e patrimônio. Não restrinja automaticamente a separações anteriores a 2010; examine o título efetivamente constituído e sua proteção jurídica. Diferencie separação judicial/extrajudicial histórica de simples separação de fato.

2. DIREITO ATUAL. Compatibilize o texto histórico do CC 1.580 e as referências processuais à separação com a EC 66/2010 e o Tema 1053/STF: não se exige separação prévia ou prazo; a separação judicial não subsiste como figura autônoma, preservado o estado civil das pessoas já separadas por decisão ou escritura. Não peça novo decreto de separação nem apure culpa conjugal como condição para o divórcio. O objetivo é dissolver o vínculo, não apenas a sociedade conjugal. CC 1.581 permite divórcio sem partilha prévia.

3. VIA EXTRAJUDICIAL. Exige consenso, assistência de advogado ou defensor e qualificação notarial. A escritura é lavrada em Tabelionato de Notas; o RCPN averba o título, não substitui a escritura. Use CPC 733 e Resolução CNJ 35 atual, especialmente arts. 33–46 e 52, sem invocar o alegado Provimento 06/2013 como fundamento não verificado. O art. 52 permite manter ou alterar condições e dispensa certidão atualizada do processo quando apresentada a certidão da averbação da separação no casamento. Não transforme certidão de distribuição em documento federal obrigatório universal. Havendo filhos comuns menores/incapazes, verificar art. 34 §§ 2º–3º: prévia solução judicial de guarda, convivência e alimentos, comprovada e consignada, com submissão de dúvida ao juiz competente. Observar declaração sobre gravidez e impedimentos pertinentes; não equiparar essa exceção à dispensa geral de proteção de nascituro/incapaz. Redigir cláusulas de vontade livre, identificação do título anterior, divórcio, nome e condições expressamente preservadas ou validamente modificadas. Não presumir vontade de renunciar a direitos. Prever apresentação do traslado para averbação e comunicações de nome. Dúvida de vontade ou prejuízo exige tratamento segundo art. 46, não pressão para consentir.

4. VIA JUDICIAL. Se unilateral, litigiosa ou inadequada a escritura, justificar competência, legitimidade, contraditório e procedimento conforme situação atual. Não prometer conversão por simples petição nos autos antigos em qualquer tribunal: verificar prevenção, arquivamento, distribuição e prática local. Instruir com título e certidões pertinentes, explicar ausência de prazo mínimo e formular pedido de divórcio, averbação e nome quando requerido. Em consenso, adaptar CPC 731; havendo interesses de incapazes, assegurar representação e intervenção ministerial devida. Não apresentar liminar sem contraditório como automática. Questões acessórias não justificam presumir indissolubilidade do vínculo.

5. EFEITOS E LIMITES. A conversão não desfaz automaticamente partilha ou decisões anteriores. Separar bens já partilhados de omitidos/sonegados, cumprimento, revisão admissível de relações continuativas e eventual impugnação do título pela via própria; não declarar impossibilidade absoluta de qualquer alteração patrimonial. Alteração consensual admitida pelo art. 52 não elimina limites de coisa julgada, forma, tributos e direitos de terceiros. Alimentos entre ex-cônjuges exigem análise específica de título, capacidade e efeitos de dispensa, renúncia ou exoneração; não extinguir automaticamente obrigação nem parcelas vencidas pelo divórcio. Não estender renúncia a alimentos dos filhos. Qualquer revisão deve ser expressamente delimitada e juridicamente admissível, com procedimento adequado. Não condicionar o divórcio sem nova transferência patrimonial à quitação genérica de ITBI/ITCMD; se houver partilha desigual ou transferência, examinar fato gerador e art. 38. Não importar automaticamente a dispensa de prova prévia de ITCMD do art. 15/CNJ 695 para toda escritura de divórcio.

ENTREGA. Apresente diagnóstico da via, minuta correspondente, documentos realmente necessários, fundamentos com escopo/versão e checklist de pendências. Não afirme validação registral, tributária local, jurisprudência excepcional ou efeitos transnacionais sem conferência específica. Não prometa prazo, custo, homologação ou resultado.

## Dicas

• Tema 1053: preservação de estados civis constituídos não significa subsistência de nova separação judicial autônoma.
• Escritura em Notas e averbação no RCPN são atos distintos; conferir art. 52 da Resolução CNJ 35.
• Prazo mínimo de separação não é requisito de divórcio. Autos antigos, competência e documentos dependem da situação processual e normas locais.
• Filhos incapazes não autorizam declaração falsa de inexistência: conferir solução judicial prévia exigida pelo art. 34 e proteção do nascituro.
• Divórcio não extingue automaticamente alimentos ou dívidas anteriores, nem reabre automaticamente a partilha; individualize cada pedido e preserve terceiros.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
