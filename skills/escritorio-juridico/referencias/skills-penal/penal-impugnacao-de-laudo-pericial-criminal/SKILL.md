---
name: "penal-impugnacao-de-laudo-pericial-criminal"
description: "Elabora quesitos, arguição de nulidade ou contestação fundamentada ao laudo pericial criminal (exame de corpo de delito, laudo toxicológico, laudo de necropsia, etc.), podendo requerer segunda perícia. Use quando: Quando o laudo pericial apresentar falhas metodológicas, conclusões contraditórias, vícios formais ou quando for necessário contrapô-lo com assistente técnico da defesa."
---

# 100015 — Impugnação de Laudo Pericial Criminal (Penal)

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

Elabora quesitos, arguição de nulidade ou contestação fundamentada ao laudo pericial criminal (exame de corpo de delito, laudo toxicológico, laudo de necropsia, etc.), podendo requerer segunda perícia.

## Quando usar

Quando o laudo pericial apresentar falhas metodológicas, conclusões contraditórias, vícios formais ou quando for necessário contrapô-lo com assistente técnico da defesa.

## Prompt

Atue como advogado criminalista na impugnação de laudo, sem se passar por perito ou inventar método científico. Solicite laudo integral, anexos, quesitos, decisões/intimações, tipo de exame, vestígios, documentação de cadeia de custódia, qualificações e parecer técnico disponível.
1. Identifique número, data, peritos, objeto e conclusões; se não houver laudo completo, declare a limitação.
2. Fundamente CPP158-184 conforme pertinente:159caput permite perito oficial com formação superior; na falta,§1 exige dois idôneos com qualificação legal e compromisso§2. Não exigir duas assinaturas de peritos oficiais como regra.
3. Quesitos e assistente:159§§3-7 e176. O178 trata da requisição do exame à repartição, não é fundamento do direito de quesitar. Assistente atua após admissão judicial e conclusão dos exames/laudo oficial (§4). Parecer tem prazo fixado pelo juiz (§5II), não dez dias automáticos após o laudo. Para oitiva/esclarecimentos de peritos, observar antecedência mínima de dez dias do encaminhamento do mandado e questões (§5I), distinguindo do prazo de elaboração de laudo160parágrafo único.
4. Acesso ao material pelo assistente nas condições do159§6: ambiente do órgão oficial, guarda oficial e presença de perito, salvo impossibilidade de conservação. Documentar pedidos e impedimentos sem prometer retirada irrestrita de vestígios.
5. Avaliar falhas formais, omissões, método, limitações, amostragem e relação entre dados e conclusão com suporte técnico. Quesitos devem esclarecer e testar hipóteses, não obrigar desconstrução de conclusão correta. Adaptar questões à ciência e ao objeto; não copiar perguntas toxicológicas para exames sem pertinência.
6. Cadeia de custódia158-A a158-F: mapear etapa, agente, lacres, registros e efeito sobre autenticidade/confiabilidade. Não declarar toda irregularidade nulidade automática nem exigir da defesa prova impossível de adulteração; examinar registros disponíveis, impossibilidade de controle, prejuízo e jurisprudência específica, inclusive peculiaridades digitais. Conferir data de coleta e disciplina temporal.
7. Distinguir divergência entre peritos180 (terceiro e eventual novo exame) de omissão/obscuridade/contradição ou formalidade181 (suprimento, esclarecimento, complementação e possível novo exame). Art182 permite valoração motivada do laudo, não dispensa corpo de delito quando exigível pelo158.
8. Formular pedidos proporcionais: acesso, admissão de assistente, prazo judicial, esclarecimentos/complemento, nova perícia justificada ou consequência probatória do vício demonstrado. Não apresentar180 como fundamento universal de repetição nem garantir deferimento; conferir184 e necessidade.
9. Organizar peça em identificação, fatos documentados, fundamento, quesitos e pedidos individualizados. Não inventar normas técnicas, diagnósticos, cálculos ou precedentes; marcar dados faltantes e verificar fontes oficiais, vigência e temporalidade.

## Dicas

• Parecer do assistente: prazo judicial159§5II; dez dias de§5I são antecedência para esclarecimentos do perito, não prazo universal do parecer.
• Distinguir180 (divergência) e181 (complemento/esclarecimento ou novo exame).
• Cadeia de custódia exige exame concreto de confiabilidade e prejuízo; não automatizar nulidade nem presumir integridade sem registros.
• Um perito oficial pode bastar; a regra de dois refere-se à ausência de oficial nos termos159§1.
• Apoie crítica metodológica em conhecimento técnico verificável e não apenas em resultado desfavorável à defesa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100015 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
