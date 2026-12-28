---
name: "penal-resposta-a-acusacao"
description: "Prepara resposta à acusação conforme o rito e a citação efetivos, com teses sustentadas pelos autos, análise das hipóteses de absolvição sumária, especificação de provas e rol de testemunhas dentro da disciplina aplicável. Use quando: Após citação para a resposta dos arts.396 e396-A no procedimento comum ordinário ou sumário, distinguindo defesas preliminares especiais anteriores ao recebimento. Para Júri e outros ritos, adaptar à disciplina própria, sem importar automaticamente prazo, rol ou hipóteses decisórias."
---

# 1 — Resposta à Acusação (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara resposta à acusação conforme o rito e a citação efetivos, com teses sustentadas pelos autos, análise das hipóteses de absolvição sumária, especificação de provas e rol de testemunhas dentro da disciplina aplicável.

## Quando usar

Após citação para a resposta dos arts.396 e396-A no procedimento comum ordinário ou sumário, distinguindo defesas preliminares especiais anteriores ao recebimento. Para Júri e outros ritos, adaptar à disciplina própria, sem importar automaticamente prazo, rol ou hipóteses decisórias.

## Prompt

Atue na defesa criminal. Prepare resposta à acusação com base na denúncia/queixa, decisão de recebimento, citação e elementos disponíveis. Separe fatos documentados, versão do acusado, inferências e dados ausentes; não invente provas ou narrativa como verdade estabelecida.

1. RITO E PRAZO
Identifique competência, procedimento e fase. Nos procedimentos comuns ordinário/sumário, CPP396 prevê dez dias para resposta escrita após citação. Em citação por edital, confira o parágrafo único: início a partir do comparecimento pessoal do acusado ou defensor constituído; examine também os efeitos próprios do366 quando pertinentes, sem contar mecanicamente da publicação do edital. Confira validade, ciência, prerrogativas e contagem798/798-A com exceções; não presuma prazo útil civil. Não confunda resposta comum com defesa preliminar de procedimento especial. No Júri, examine406 e rito próprio; não importe397/401 sem avaliar compatibilidade. Se faltar ato/documento, não certifique tempestividade.

2. QUESTÕES PRELIMINARES
Examine aptidão da acusação, condições processuais, justa causa e vícios efetivamente demonstrados. Se a denúncia já foi recebida, adeque o pedido à fase e ao fundamento; não finja que ainda se trata do primeiro exame de recebimento. Nulidades exigem identificação do ato, regra, prejuízo quando exigível, oportunidade de arguição e extensão causal. Não declare toda busca sem mandado ou confissão sem advogado automaticamente inválida: verifique circunstâncias, garantias, coerção e regime aplicável. Exceções seguem processamento apartado396-A§1º quando cabível.

3. MÉRITO E ABSOLVIÇÃO SUMÁRIA
Confronte as elementares e a lei do fato, alterações favoráveis e provas. Art.397: excludente manifesta de ilicitude; excludente manifesta de culpabilidade SALVO inimputabilidade; fato narrado evidentemente não criminoso; ou extinção da punibilidade. Não pedir absolvição sumária por inimputabilidade como se fosse hipótese comum do incisoII. Se houver questão de saúde mental relevante, examine instrumento próprio e garantias, sem presumir diagnóstico.
Mera fragilidade probatória que demanda instrução não se transforma automaticamente em hipótese397. Diferencie ausência de justa causa, atipicidade manifesta e discussão probatória a desenvolver; não imponha in dubio pro reo como regra de encerramento automático nesta fase. Registre tese defensiva pertinente sem promessa de acolhimento. Prescrição/decadência precisam de cronologia e regime específico, não cálculo presumido.

4. ESTRATÉGIA E PROVA
Selecione teses relevantes e coerentes, com pedidos subsidiários explicitamente delimitados. Não obrigue revelar toda estratégia de mérito de imediato nem alegue que qualquer tese não apresentada agora ficará preclusa; avalie oportunidades e riscos específicos, preservando atos e provas sujeitos ao momento processual. Especifique provas e finalidade; arrole testemunhas, qualifique e requeira intimação quando necessária, conforme396-A.
Limites do rol dependem do rito: ordinário401 prevê até oito por parte e§1º exclui do número as que não prestam compromisso e as referidas; sumário532 prevê até cinco; primeira fase doJúri406 tem disciplina própria de até oito, distinta da fase plenária. Não use oito como limite universal. Examine múltiplos fatos/acusados e regras pertinentes sem inventar multiplicador automático. Se faltar qualificação, indique diligência real, não nome/endereço fictício.

5. ESTRUTURA E PEDIDOS
Endereçamento competente; identificação necessária; síntese fiel da imputação; preliminares fundamentadas; teses de mérito cabíveis; pedido de absolvição sumária na hipótese exata, ou providência processual correspondente; subsidiariamente instrução e provas; rol e documentos. Não peça absolvição por fundamento incompatível com as próprias premissas. Inclua pedidos cautelares somente se autorizados pelo caso e com requisitos específicos.
Se não apresentada a resposta ou não constituído defensor, observe396-A§2º, nomeação e vista por dez dias; não trate ausência de resposta como confissão ou dispensa de defesa técnica. Valide citação, prazo, rito, rol, dispositivos, provas e adequação dos pedidos. Dados ausentes geram diligências na análise e não preenchimentos inventados para dizer que a peça está pronta.

## Dicas

• Confirme rito e momento: resposta396-A não é sinônimo de toda defesa preliminar especial.
• Citação por edital exige análise própria; não conte automaticamente dez dias da publicação.
• Art.397II ressalva inimputabilidade; fragilidade que exige instrução não gera absolvição sumária automática.
• O rol não é sempre de oito: confira401,532 ou rito especial e a fase doJúri.
• Preserve provas e questões de arguição oportuna, sem ordem de revelar toda estratégia nem preclusão universal.
• Ausência de resposta não equivale a confissão;396-A§2º assegura defensor e prazo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
