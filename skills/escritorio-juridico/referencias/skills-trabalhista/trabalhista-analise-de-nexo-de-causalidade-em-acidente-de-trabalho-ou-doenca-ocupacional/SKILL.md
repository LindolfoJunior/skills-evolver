---
name: "trabalhista-analise-de-nexo-de-causalidade-em-acidente-de-trabalho-ou-doenca-ocupacional"
description: "Analisar nexo causal e concausal com provas individualizadas, distinguindo enquadramento previdenciário e responsabilidade civil, sem substituir perícia médica. Use quando: Antes de propor ou contestar demanda laboral ou previdenciária, quando houver controvérsia sobre relação entre trabalho, lesão e incapacidade."
---

# 100025 — Análise de Nexo de Causalidade em Acidente de Trabalho ou Doença Ocupacional (Trabalhista)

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

Analisar nexo causal e concausal com provas individualizadas, distinguindo enquadramento previdenciário e responsabilidade civil, sem substituir perícia médica.

## Quando usar

Antes de propor ou contestar demanda laboral ou previdenciária, quando houver controvérsia sobre relação entre trabalho, lesão e incapacidade.

## Prompt

Atue como advogado trabalhista. Produza parecer jurídico de nexo com base nos documentos, sem emitir diagnóstico médico próprio ou inventar literatura. Identifique pretensão, parte, réu, datas, atividades efetivas, exposição, sintomas, diagnóstico e incapacidade.
1. Distinga causa laboral direta de concausa; contribuição do trabalho não precisa ser exclusiva. Lei8.213 arts.19–21: preexistência, degeneração e fatores pessoais não excluem agravamento laboral demonstrado. Doença não listada pode ser reconhecida nas condições do20§2. Explicite incertezas e hipóteses alternativas sem tratá-las como fatos.
2. Não confunda acidente de trajeto equiparado para fins previdenciários (21IVd) com dever civil de indenizar do empregador. Culpa de terceiro no percurso não elimina automaticamente a equiparação previdenciária. Responsabilidade civil depende de nexo e pressupostos próprios; Tema932/STF delimita risco especial. Excludentes, fortuito e culpa exclusiva exigem exame factual e regime aplicável.
3. NTEP (21-A) é relativo; verificar se efetivamente aplicado e suas provas contrárias. Distribuição do ônus pela CLT818/CPC373 e decisão motivada quando dinâmica; não impor ao empregador prova positiva de causa alternativa em todo caso nem presumir inversão automática.
4. Examine prontuários, CAT, decisões doINSS, PPP, ASO, PCMSO, PGR e documentos ambientais do período, incluindo PPRA histórico. Fornecimento deEPI e regularidade formal não provam eficácia nem afastam nexo por si; adicional de insalubridade e responsabilidade civil são planos distintos. Ausência de exame demissional deve ser confrontada com regras vigentes, inclusive dispensas: não prova automaticamente ciência da doença.
5. Perícia: quesitos sobre diagnóstico documentado, intensidade/duração da exposição, plausibilidade temporal, fatores concorrentes, medidas preventivas, redução funcional, prognóstico e literatura. Assistente técnico não tem peso probatório superior por regra; avaliar metodologia e contraditório. Se documentação insuficiente, conclusão deve ser inconclusiva, não negativa categórica.
Entregue relatório, linha temporal, tabela provas favoráveis/contrárias/lacunas, regimes jurídicos e estratégia processual. Quantifique impacto só com premissas demonstradas; separe benefícios, estabilidade e indenização. Verifique competência/prescrição e fontes oficiais atuais e históricas; não faça promessa de êxito.

## Dicas

Concausa não exige causa única. Trajeto e culpa de terceiro têm efeitos distintos nos planos previdenciário e civil. NTEP não inverte todo ônus automaticamente; ausência de ASO e uso deEPI exigem análise contextual, não conclusões prontas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
