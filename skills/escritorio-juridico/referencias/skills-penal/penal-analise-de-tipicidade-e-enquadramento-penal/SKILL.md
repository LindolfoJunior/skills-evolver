---
name: "penal-analise-de-tipicidade-e-enquadramento-penal"
description: "Analisa elementos do tipo, tentativa, concurso de pessoas, ilicitude e culpabilidade, distinguindo fatos demonstrados de hipóteses e evitando desclassificações ou absorções automáticas. Use quando: Na investigação ou ação penal, para confrontar a imputação com conduta individual, prova e lei temporal, definindo teses e diligências sem pressupor que falta de consumação elimina toda responsabilidade."
---

# 100030 — Análise de Tipicidade e Enquadramento Penal (Penal)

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

Analisa elementos do tipo, tentativa, concurso de pessoas, ilicitude e culpabilidade, distinguindo fatos demonstrados de hipóteses e evitando desclassificações ou absorções automáticas.

## Quando usar

Na investigação ou ação penal, para confrontar a imputação com conduta individual, prova e lei temporal, definindo teses e diligências sem pressupor que falta de consumação elimina toda responsabilidade.

## Prompt

Produza análise penal fundamentada nos fatos e documentos fornecidos, sem inventar provas ou condições pessoais. Explicite hipótese, confirmação e lacuna.

1. DELIMITAÇÃO. Identifique data da ação/omissão, lei temporal aplicável, conduta individual, resultado, local e fase. Diferencie omissão própria e imprópria: CP13§2 exige dever E possibilidade de agir, verificando fonte da posição de garante. Para crime material, examine causalidade e causa superveniente CP13§1; fundamentos de imputação objetiva devem ser explicados e ligados a jurisprudência pertinente, não tratados como fórmula que substitui lei/prova.

2. TIPO, CONSUMAÇÃO E CONCURSO DE PESSOAS. Decomponha elementos objetivos/subjetivos e confronto probatório. Falta do resultado consumativo não significa automaticamente atipicidade: examinar início de execução, circunstâncias alheias à vontade e cabimento de tentativa (CP14); desistência/arrependimento eficaz CP15 e crime impossível CP17 são institutos distintos. Ausência de qualidade especial do acusado em crime próprio exige examinar autoria/participação e comunicabilidade das elementares CP29–30, não absolvição automática de participante extraneus. Distinguir insuficiência de prova de ausência jurídica de elemento.
Diferencie dolo direto, assunção do risco e culpa consciente/inconsciente; imprudência/negligência/imperícia não equivalem, por si, à culpa consciente. Só há punição culposa quando prevista. Caso fortuito não deve ser usado como rótulo exculpatório sem exame de previsibilidade e violação do dever objetivo de cuidado. CP20: erro sobre elemento exclui dolo, admitindo culpa se prevista e comprovada; distinguir erro inevitável e evitável, sem presumir erro pela mera alegação.

3. ILICITUDE. CP23–25: legítima defesa requer agressão injusta atual/iminente e uso moderado dos meios necessários; profissão não gera imunidade. Estado de necessidade exige perigo atual não provocado por vontade do agente, inevitabilidade e inexigibilidade razoável do sacrifício; observar dever legal de enfrentar perigo (24§1) e hipótese distinta de redução (24§2). Conferir estrito dever/exercício regular e excesso doloso/culposo. Não confundir essas excludentes com atipicidade ou falta de prova, nem admitir defesa da honra como excludente.

4. CULPABILIDADE. CP26 exige incapacidade ao tempo do fato para entender ilicitude ou autodeterminar-se, não simples diagnóstico. Fundamentar necessidade e rito de exame/CPP149 e consequência correspondente, sem internação ou absolvição sumária imprópria automáticas. Semi-imputabilidade tem regime próprio CP26 parágrafo único, dependente de demonstração da redução de capacidade; não reduzir toda doença à incapacidade total. Distinguir inimputabilidade etária CP27. CP21 distingue desconhecimento da lei e erro sobre ilicitude: inevitável isenta, evitável poderá reduzir1/6–1/3, conforme circunstâncias. CP22 exige coação irresistível ou estrita obediência a ordem não manifestamente ilegal de superior hierárquico; não excluir culpabilidade por qualquer ordem de chefe nem por simples conveniência. Outras hipóteses de inexigibilidade exigem fundamento concreto e fonte idônea, não presunção.

5. REENQUADRAMENTO E CONCURSO. Não sugerir pares automáticos furto→receptação ou estupro→importunação: cada tipo depende dos fatos e elementos próprios; verificar especialidade, subsidiariedade e normas de vulnerabilidade, sem contornar proteção legal. Respeitar correlação acusação/sentença e rito CPP383/384 conforme nova definição jurídica ou elemento fático diverso, com defesa assegurada.
Para concurso material/formal/continuidade, examinar número de ações, crimes, desígnios, espécie, tempo, lugar, execução e demais requisitos. CP70 distingue exasperação de soma por desígnios autônomos e limita ao concurso material benéfico. CP71 não se aplica só porque há vários furtos; confrontar requisitos e jurisprudência sobre unidade de desígnios/habitualidade, sem promessa de pena de um só delito. Distinguir caput (1/6–2/3) de parágrafo único (até triplo nas condições legais), limites e individualização. Conflito aparente depende de relação concreta entre normas: mesmo bem jurídico não basta para absorção, e crime-meio não é sempre consumido pelo crime-fim. Não confundir concurso de pessoas, concurso de crimes e conflito aparente.

6. ENCAMINHAMENTO. Matriz por tipo: elemento, fato alegado, prova, lacuna, consequência e pedido adequado à fase. Priorizar tese suportada, indicar alternativas condicionais, diligências proporcionais e riscos. Separar rejeição, absolvição sumária, mérito, desclassificação e dosimetria. Na inimputabilidade, observar ressalva CPP397II e rito próprio. Conferir texto vigente e temporal, precedentes oficiais e eventual modulação. Não inventar doutrina/julgados nem prometer resultado.

## Dicas

• Ausência de resultado não exclui tentativa; ausência de qualidade pessoal não resolve automaticamente participação em crime próprio (CP30).
• Erro de tipo e de proibição têm objetos e efeitos distintos; doença mental exige análise funcional e temporal, não simples rótulo.
• Obediência hierárquica não protege cumprimento de ordem manifestamente ilegal.
• Vários crimes semelhantes não bastam para continuidade; calcular regime aplicável sem garantia de redução.
• Mesmo bem jurídico não autoriza absorção automática; reenquadramento depende de elementos e contraditório.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
