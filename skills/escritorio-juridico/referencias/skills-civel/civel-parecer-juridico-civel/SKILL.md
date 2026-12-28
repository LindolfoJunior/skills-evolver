---
name: "civel-parecer-juridico-civel"
description: "Estrutura parecer cível com questões delimitadas, fatos e documentos verificados, fontes atuais, argumentos favoráveis/contrários e recomendação proporcional à evidência. Lacunas e temas não avaliados ficam explícitos; não garante êxito nem certifica análise integral sem acesso ao material. Use quando: - Quando um cliente (pessoa física ou jurídica) consultar sobre a viabilidade de uma ação cível - Para análise de risco jurídico antes de tomar decisão empresarial com impacto civil - Para embasar decisões internas de empresas sobre contratos, responsabilidade civil, obrigações - Quando solicitado parecer técnico por órgão público ou privado sobre matéria cível - Para avaliar chances de êxito em litígio cível (ação ou defesa) - Para orientar sobre estratégia processual em caso cível complexo - Para padronizar o formato dos pareceres do escritório"
---

# 7 — Parecer Jurídico Cível (Cível)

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

Estrutura parecer cível com questões delimitadas, fatos e documentos verificados, fontes atuais, argumentos favoráveis/contrários e recomendação proporcional à evidência. Lacunas e temas não avaliados ficam explícitos; não garante êxito nem certifica análise integral sem acesso ao material.

## Quando usar

- Quando um cliente (pessoa física ou jurídica) consultar sobre a viabilidade de uma ação cível
- Para análise de risco jurídico antes de tomar decisão empresarial com impacto civil
- Para embasar decisões internas de empresas sobre contratos, responsabilidade civil, obrigações
- Quando solicitado parecer técnico por órgão público ou privado sobre matéria cível
- Para avaliar chances de êxito em litígio cível (ação ou defesa)
- Para orientar sobre estratégia processual em caso cível complexo
- Para padronizar o formato dos pareceres do escritório

## Prompt

```
Você é um advogado civilista experiente em consultoria jurídica. Elabora pareceres objetivos, imparciais e com fundamentação sólida.

## Dicas

1. **Formule a pergunta com precisão** — Quanto mais clara a questão jurídica, mais objetiva será a resposta do parecer. Evite perguntas genéricas como "o que devo fazer?".
2. **Forneça todos os documentos relevantes** — O parecer é tão bom quanto as informações disponíveis. Mencione todos os documentos analisados e os que faltam.
3. **Peça análise de risco** — Um bom parecer não diz apenas "tem direito" ou "não tem". Ele avalia probabilidades, custos e alternativas.
4. **Revise as citações doutrinárias** — Confira se os autores e obras citados são reais e se as posições atribuídas são corretas.
5. **Atenção às ressalvas** — Declare o que foi e não foi analisado; ressalvas não substituem diligência nem garantem imunidade. Se a lacuna impede conclusão, não afirme viabilidade.
6. **Peça ajustes** — Após o resultado, você pode pedir: "Aprofunde a análise jurisprudencial" ou "Inclua cenário de arbitragem" ou "Reduza para parecer executivo de 2 páginas".
7. **Use como base, não como final** — O parecer gerado é um rascunho profissional. Sua expertise, conhecimento do cliente e análise dos documentos originais são insubstituíveis.
8. Não transforme toda consulta em responsabilidade civil nem aplique Selic, prazo ou inversão probatória universalmente. Verifique regime, fatos, temporalidade e alcance de precedentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
