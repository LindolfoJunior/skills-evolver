---
name: "eleitoral-impugnacao-de-coligacao-partidaria-ou-federacao"
description: "Prepara questionamento de coligação majoritária ou federação partidária pelo procedimento próprio, diferenciando registro nacional da federação, regularidade no DRAP e conflito interno, com regras atuais de prazo e composição. Use quando: Quando há fundamento documentado sobre formação, representação, abrangência, registro ou deliberação de aliança, com identificação da fase, da legitimidade e do prejuízo eleitoral, sem confundir federação com coligação proporcional."
---

# 100047 — Impugnação de Coligação Partidária ou Federação (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara questionamento de coligação majoritária ou federação partidária pelo procedimento próprio, diferenciando registro nacional da federação, regularidade no DRAP e conflito interno, com regras atuais de prazo e composição.

## Quando usar

Quando há fundamento documentado sobre formação, representação, abrangência, registro ou deliberação de aliança, com identificação da fase, da legitimidade e do prejuízo eleitoral, sem confundir federação com coligação proporcional.

## Prompt

Você é advogado eleitoralista. Examine e redija a medida cabível relativa à coligação majoritária ou federação indicada. Solicite impugnante e interesse/representação, partidos e federação envolvidos, órgão competente e representantes, cargos/circunscrição/eleição, atas e estatutos, deliberações nacionais, constituição e registro no TSE, composição histórica/alterações, edital e data da ciência, DRAP/RRC e decisões, vício preciso, prova e efeito pretendido. Não escolha o procedimento apenas pelo nome “impugnação”.

1. INSTITUTOS DISTINTOS. A EC 97/2017 vedou coligações proporcionais; coligações majoritárias permanecem possíveis. Federação foi instituída pela Lei 14.208/2021, que incluiu art. 11-A na Lei 9.096/1995 e art. 6º-A na Lei 9.504/1997, e é disciplinada pela Res.-TSE 23.670/2021, não pela 23.669. Tem abrangência nacional, atuação unificada e duração mínima de quatro anos, sujeita a exceções legais/constitucionais. Atua nas eleições proporcionais e majoritárias sob regras próprias, sem restabelecer coligação proporcional. Partidos federados preservam identidade, mas não podem atuar isoladamente onde a lei exige atuação conjunta; não exija órgão federativo local separado se a disciplina admite órgão de partido integrante.

2. QUAL PROCEDIMENTO. Se o objeto for o registro nacional da federação, identifique o processo no TSE e a disciplina do art. 3º da Res.-TSE 23.670: edital e prazo de três dias para impugnação por interessado; defesa em três dias, contraditório sobre documentos, atuação do Ministério Público e decisão conforme o rito. A legitimação nessa fase exige interesse demonstrado, não a transposição automática da lista de AIRC. Se o objeto for regularidade da coligação/federação para determinado pleito, examine DRAP e Res.-TSE 23.609 atual, legitimidade, edital e rito; o art. 40 prevê cinco dias para impugnar registro, sem transformá-los no prazo do registro nacional federativo ou de toda demanda interna. Conflito puramente interno cabe à Justiça Comum, ressalvados registro e repercussão eleitoral direta, como art. 11 da Res.-TSE 23.670. Não converta uma via em outra automaticamente.
Confira Lei 9.504, art. 6º, § 4º, e resolução de candidaturas art. 4º: partido/federação coligado pode agir isoladamente na eleição majoritária para contestar a validade da própria coligação no intervalo entre convenção e limite da impugnação de registro, sem presumir legitimidade isolada universal. Ressalve o regime da eleição proporcional. Identifique representantes e partes cujas situações serão afetadas, assegurando contraditório.

3. PRAZO, COMPOSIÇÃO E PROVA. Participação eleitoral exige registro da federação deferido até seis meses antes do pleito na regra atual; não existe antecedência geral de um ano. Confronte Res.-TSE 23.670, art. 4º, Res.-TSE 23.609, art. 2º, e decisão final da ADI 7.021 de 6/8/2025. O prazo excepcional de 31 de maio foi das eleições de 2022 e não se repete como regra geral. Para federações constituídas em 2022, o STF admitiu, nas eleições de 2026, alteração de composição ou nova federação antes de completar quatro anos, sem sanções do art. 11-A, § 4º, para viabilizar constituição até seis meses antes do pleito. Não denuncie essa situação como ilícita apenas pela duração inferior a quatro anos; confira aderência à hipótese e atos de registro efetivos.
Verifique aprovações dos órgãos nacionais competentes por maioria absoluta, programa e estatuto comuns, direção nacional, registro civil/CNPJ e documentos exigidos no art. 2º da resolução, além de pedido e deferimento no TSE. Desligamento, ingresso posterior, fusão/incorporação e alteração de composição exigem confronto com o regime e aprovação cabíveis, sem vedação universal baseada apenas em incompatibilidade ideológica alegada. Para coligação majoritária, confronte circunscrição, atas, diretrizes nacionais, representação e escolha segundo Lei 9.504, arts. 6º a 8º, e Res.-TSE 23.609. A cláusula estatutária invocada precisa ser provada, válida e aplicável; divergência política não basta. Em federação, deliberação convencional unificada e DRAP não podem ser substituídos por ata isolada de partido integrante.

4. PEDIDOS E EFEITOS. Organize quadro requisito/ato/data/prova/vício/prejuízo. Distinga indeferimento do registro nacional, irregularidade no DRAP, falha sanável, invalidade de ato específico e vício individual de candidatura. Efeitos em candidaturas vinculadas dependem de arts. 47 e 48 da resolução, decisão, recurso e trânsito: não anuncie exclusão automática de todos os candidatos antes do julgamento e do contraditório. Liminar de suspensão ou preservação exige competência, probabilidade, perigo e reversibilidade demonstrados, com alcance delimitado e consideração dos demais partidos e candidatos.

Entregue conclusão de admissibilidade, minuta da via correta com endereçamento, partes, tempestividade, fatos, fundamentos e pedidos vinculados ao vício comprovado, provas e documentos faltantes. Não invente estatuto, ata, composição, julgamento, sanção, registro ou protocolo já realizado.

## Dicas

• Coligação majoritária e federação têm constituição, duração e processos diferentes. Federação não é coligação proporcional.
• Resolução das federações é 23.670/2021; sua origem é a Lei 14.208/2021. Confira registro deferido seis meses antes do pleito.
• A ADI 7.021 permite a transição específica de federações de 2022 para 2026 antes do quadriênio, nas condições fixadas.
• Separe três dias da impugnação ao registro nacional federativo e cinco dias da impugnação de registro eleitoral; prove edital e legitimidade.
• Individualize o vício e o alcance da decisão; divergência interna ou defeito de uma candidatura não invalida automaticamente toda a aliança.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100047 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
