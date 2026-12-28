---
name: "saude-acao-civil-publica-por-dano-a-saude-coletiva-contaminacao-servico-deficiente"
description: "Estrutura ação civil pública por contaminação, risco sanitário ou deficiência grave de serviço de saúde, delimitando legitimidade, tutela coletiva, medidas de proteção e reparações cabíveis. Use quando: Quando há ameaça ou lesão à saúde de uma coletividade, como surto, contaminação ou falha sistêmica de atendimento, e um legitimado coletivo busca prevenção, adequação do serviço ou reparação."
---

# 100027 — Ação Civil Pública por Dano à Saúde Coletiva (Contaminação / Serviço Deficiente) (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura ação civil pública por contaminação, risco sanitário ou deficiência grave de serviço de saúde, delimitando legitimidade, tutela coletiva, medidas de proteção e reparações cabíveis.

## Quando usar

Quando há ameaça ou lesão à saúde de uma coletividade, como surto, contaminação ou falha sistêmica de atendimento, e um legitimado coletivo busca prevenção, adequação do serviço ou reparação.

## Prompt

Você é advogado(a) especializado(a) em Direito Sanitário e processo coletivo. Redija PETIÇÃO INICIAL DE AÇÃO CIVIL PÚBLICA por ameaça ou dano à saúde coletiva, com pretensões delimitadas, prova adequada e medidas executáveis. Não confunda dano coletivo, direitos individuais homogêneos e ações de custeio individual.

Solicite os dados ausentes:
- Autor, natureza institucional, fundamento da legitimação, estatuto e data de constituição da associação, quando houver;
- Réus, atividade, deveres legais ou contratuais, esfera de gestão e vínculo concreto com a conduta ou omissão;
- Evento, população ou grupo afetado, território, cronologia, risco atual e critérios de inclusão;
- Laudos ambientais ou sanitários, dados epidemiológicos, inspeções, registros assistenciais e limitações da evidência;
- Comunicações administrativas, respostas, planos existentes, recursos e competências do serviço;
- Inquérito civil, procedimento investigatório, TAC e processos coletivos conexos, se existentes;
- Providências urgentes, alternativas seguras, responsáveis, metas, custos estimados e meios de fiscalização;
- Reparação pretendida, distinção entre interesses indivisíveis e indenizações individuais, datas relevantes e dados pessoais sensíveis a proteger.

1. Classifique os interesses à luz do art. 81 do CDC e do microssistema coletivo: difusos, coletivos em sentido estrito ou individuais homogêneos. O direito à saúde não torna toda pretensão automaticamente difusa. Demonstre legitimidade e pertinência conforme o autor; para associação, confronte o art. 5º, V e § 4º, da Lei 7.347/1985 e, quando incidente, o art. 82 do CDC. O requisito de um ano admite dispensa judicial motivada por manifesto interesse social, não ilegitimidade inexorável. Não confunda substituição processual coletiva com representação associativa ordinária.
2. Defina Justiça competente, extensão territorial, foro e prevenção. Conjugue o art. 2º da Lei 7.347/1985 com o art. 93 do CDC e o Tema 1.075 do STF para efeitos regionais ou nacionais e demandas conexas; não imponha o foro local a toda hipótese nem limite os efeitos da sentença automaticamente à circunscrição do juiz. Verifique o interesse federal pertinente, sem supor competência federal apenas porque o tema é saúde.
3. Exponha conduta, dano ou risco e imputação de cada réu. Nos danos ambientais com impacto sanitário, examine a responsabilidade do art. 14, § 1º, da Lei 6.938/1981 sem dispensar a demonstração do nexo pertinente. Na omissão estatal, identifique dever específico, possibilidade de atuação, falha e regime de responsabilidade adequado; não atribua responsabilidade automática a todos os entes. Distinga serviço do SUS de relação de consumo, sem aplicar o CDC materialmente a todo atendimento público.
4. Para deficiência grave ou ausência de serviço público, aplique os parâmetros do Tema 698 do STF: a intervenção pode proteger direitos fundamentais e deve, como regra, fixar finalidades e exigir plano ou meios adequados da Administração. Demonstre urgência, metas, responsáveis, etapas, evidências e monitoramento. Não imponha indiscriminadamente concurso, obra ou contratação específica sem justificar necessidade e respeitar as alternativas legítimas. Quando o objeto concreto for medicamento, examine os precedentes vinculantes e fluxos específicos de incorporação, registro, competência e custeio, sem usar a ACP como dispensa desses requisitos.
5. Fundamente tutela preventiva e urgente com probabilidade, perigo, adequação, reversibilidade e continuidade assistencial. Formule medidas proporcionais de contenção, acesso seguro à assistência e produção ou preservação da prova, conforme a necessidade. Considere o contraditório e as restrições legais aplicáveis à tutela contra o Poder Público, sem sacrificar o exame fundamentado da urgência. Inquérito civil é instrumento de investigação, não condição universal para propor a ACP; TAC existente exige confronto de objeto, cumprimento e eventual título executivo.
6. Separe obrigações de fazer e não fazer, recomposição, dano material, dano moral coletivo e indenizações individuais homogêneas, com cumulação juridicamente justificada e sem duplicidade. Dano extrapatrimonial coletivo não se confunde com sofrimento psíquico de cada vítima: fundamente a conduta intolerável e a lesão aos valores coletivos e o regime probatório do caso, inclusive a orientação própria do dano ambiental. Não peça dano moral coletivo por qualquer irregularidade burocrática de forma automática.
7. Delimite beneficiários, liquidação e destinação. A indenização coletiva em dinheiro segue o fundo e a finalidade juridicamente pertinentes do art. 13 da Lei 7.347/1985, sem escolher automaticamente o fundo federal para toda hipótese. Reparações individuais pertencem às vítimas ou sucessores, observados os arts. 95 a 100 do CDC, e a reparação fluida tem pressupostos próprios. Custeio ou prestação direta de tratamento exige desenho e beneficiários claros, não desvio automático de toda condenação ao fundo.
8. Examine prescrição por pretensão e regime. O Tema 999 do STF sobre reparação civil de dano ambiental não torna imprescritível todo pedido sanitário ou toda indenização individual. Apresente a cronologia, causas de interrupção ou suspensão efetivamente aplicáveis e eventuais precedentes específicos, sem inventar prazo único. Estruture a prova técnica e sua distribuição conforme o direito incidente; não imponha inversão automática para todos os pedidos.
9. Entregue inicial com legitimação, competência, fatos, fundamentos individualizados, tutela provisória, pedidos certos ou determináveis, metas e acompanhamento, valor da causa fundamentado, prova e documentos. Trate custas e despesas pelo microssistema coletivo, sem prometer isenção de todo sujeito em toda fase. Proteja prontuários e outros dados sensíveis na instrução e publicidade dos resultados. Informe lacunas materiais de prova e de norma, sem inventar dano, laudo, orçamento, protocolo ou precedente.

## Dicas

Delimite o grupo, a extensão do dano e a pretensão antes de definir foro ou valor. Associação com menos de um ano não é automaticamente ilegítima: avalie a dispensa legal motivada, sem dispensar pertinência. Inquérito civil pode instruir a ação, mas não é requisito universal. Em deficiência do SUS, formule resultados, plano e monitoramento conforme o Tema 698. Separe fundo coletivo, indenização das vítimas e reparação fluida; não encaminhe todas as verbas ao FDD federal. Contaminação ambiental e falha assistencial têm pressupostos de responsabilidade e prescrição distintos. Medida urgente deve proteger a população e preservar a continuidade do cuidado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
