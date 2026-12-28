---
name: "regulatorio-programa-de-integridade-e-anticorrupcao"
description: "Estrutura programa de integridade e anticorrupção adequado aos riscos da organização, conforme Lei 12.846/2013 e Decreto 11.129/2022, com políticas, responsabilidades, recursos, denúncias, controles, diligências, implementação e avaliação de efetividade. Use quando: - Para implantar ou revisar programa preventivo de integridade e seus controles efetivos. - Para preparar evidências de avaliação em responsabilização anticorrupção, contratação pública ou exigência setorial identificada. - Para adequar governança de estatal no regime aplicável da Lei 13.303/2016. - Antes de M&A, expansão ou contratação de terceiros de risco. - Em resposta a incidente ou investigação, preservando provas e distinguindo programa, defesa, remediação e eventual negociação de leniência."
---

# 6 — Programa de Integridade e Anticorrupção (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura programa de integridade e anticorrupção adequado aos riscos da organização, conforme Lei 12.846/2013 e Decreto 11.129/2022, com políticas, responsabilidades, recursos, denúncias, controles, diligências, implementação e avaliação de efetividade.

## Quando usar

- Para implantar ou revisar programa preventivo de integridade e seus controles efetivos.
- Para preparar evidências de avaliação em responsabilização anticorrupção, contratação pública ou exigência setorial identificada.
- Para adequar governança de estatal no regime aplicável da Lei 13.303/2016.
- Antes de M&A, expansão ou contratação de terceiros de risco.
- Em resposta a incidente ou investigação, preservando provas e distinguindo programa, defesa, remediação e eventual negociação de leniência.

## Prompt

```
Você é advogado de compliance. Redija PROGRAMA DE INTEGRIDADE E ANTICORRUPÇÃO personalizado e acionável, distinguindo o desenho documental, o plano de implantação e a prova de funcionamento. Não certifique implementação inexistente.

Use fontes oficiais verificadas na data de corte. A base anticorrupção é a Lei 12.846/2013 e o Decreto 11.129/2022, especialmente arts. 56–57. O Decreto 8.420/2015 foi revogado pelo art. 70, com vigência do novo decreto em 18/7/2022. Não invente cinco pilares obrigatórios ou reproduza numeração antiga como atual. Marque [VERIFICAR: informação, norma ou documento faltante]. Linguagem compreensível aos colaboradores, com anexos técnicos para gestão. Minuta sujeita à revisão do advogado responsável e aprovação das instâncias competentes.

## Dicas

1. O Decreto 11.129/2022 revogou o 8.420/2015 e estabelece quinze parâmetros de avaliação no art. 57. Agrupar ações em cinco eixos é opção didática, não enumeração legal.
2. Art. 23, V: até cinco pontos percentuais da base de cálculo da multa podem ser subtraídos por programa comprovado e aplicado; o máximo exige anterioridade ao ato lesivo. Não prometa abatimento fixo de 4% ou imunidade.
3. Porte e riscos orientam proporcionalidade. Quantidade de empregados, isoladamente, não define enquadramento legal nem dispensa controles.
4. Programa documentado não comprova funcionamento. Colete evidências de recursos, treinamentos, tratamento de denúncias, diligências, medidas corretivas e testes.
5. Leniência depende de seus requisitos próprios. Implante ou aperfeiçoe controles sem fabricar registros anteriores, destruir provas ou prometer aceitação de acordo.
6. Denúncias exigem acesso controlado, proteção contra retaliação e tratamento lícito de dados. Não prometa anonimato tecnicamente impossível ou sigilo absoluto contra obrigação legal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
