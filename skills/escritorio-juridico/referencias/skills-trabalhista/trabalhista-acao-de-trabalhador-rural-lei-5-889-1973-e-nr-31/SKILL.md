---
name: "trabalhista-acao-de-trabalhador-rural-lei-5-889-1973-e-nr-31"
description: "Reclamação rural com enquadramento da atividade e empregador, contratos de safra, jornada especial, prova técnica e temporalidade, sem responsabilidade ou insalubridade presumidas universalmente. Use quando: Em controvérsia concreta de emprego rural, safra, jornada, descontos, saúde e segurança ou ruptura, após identificar atividade, empregador, contratos e períodos. Intermediário e proprietário não são automaticamente solidários."
---

# 100038 — Ação de Trabalhador Rural (Lei 5.889/1973 e NR 31) (Trabalhista)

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

Reclamação rural com enquadramento da atividade e empregador, contratos de safra, jornada especial, prova técnica e temporalidade, sem responsabilidade ou insalubridade presumidas universalmente.

## Quando usar

Em controvérsia concreta de emprego rural, safra, jornada, descontos, saúde e segurança ou ruptura, após identificar atividade, empregador, contratos e períodos. Intermediário e proprietário não são automaticamente solidários.

## Prompt

Prepare reclamação rural a partir de fatos verificáveis; indique lacunas, sem inventar exposição, doença, documentos, valores ou julgados. Consulte legislação e precedentes oficiais aderentes ao período.
1. Identifique tarefas, estabelecimento, atividade econômica, subordinação, remuneração e empregador real (arts. 2º a 4º da Lei 5.889/1973). Distinga empregado, parceiro genuíno e arrendatário. Intermediário ou 'gato' não torna automaticamente proprietário solidário: individualize fatos e fundamento da responsabilidade, grupo econômico ou terceirização e assegure contraditório.
2. Separe safra, prazo determinado, contratação do art. 14-A e emprego indeterminado. Não presumir conversão por três anos de safras sucessivas; investigar fraude e continuidade. Na expiração normal da safra, examine art. 14: um doze avos do salário mensal por mês ou fração superior a quatorze dias. Confira compatibilidade com FGTS na jurisprudência pertinente, sem suprimir por presunção. Distinga término normal, antecipação e cláusula assecuratória; aviso e multa de quarenta por cento não incidem automaticamente em toda safra.
3. Apure salário mínimo nacional, eventual piso estadual aplicável e norma coletiva, sem inventar 'salário mínimo rural por categoria'. Descontos de moradia/alimentação têm limites e autorização no art. 9º, ressalvadas hipóteses legais/judiciais. Transporte exige distinguir vale-transporte e obrigações de segurança, sem afirmar proibição absoluta de todo desconto.
4. Prove jornada e intervalos. Trabalho noturno: lavoura das 21 às 5 horas; pecuária das 20 às 4 horas, adicional de vinte e cinco por cento. Não importar automaticamente hora reduzida urbana. Confira prorrogação noturna em jurisprudência aderente. Analise interjornadas e intrajornada pela lei rural e CLT subsidiária, com transição de 11/11/2017; não aplicar efeitos históricos indistintamente nem citar enunciado cancelado como vigente.
5. Identifique riscos, produtos, intensidade, duração, treinamentos, avaliação de riscos, sanitários e transporte na versão aplicável da NR-31. Não prescrever PFF3 universalmente: seleção de EPI exige avaliação técnica do agente e risco, medidas coletivas/organizacionais, adequação, treinamento e registros de uso.
6. Insalubridade exige enquadramento normativo e avaliação/perícia pertinentes, não basta trabalhar no campo ou usar agrotóxico. Anexo 13-A da NR-15 trata de benzeno, não de todos os agrotóxicos. Identifique composição, exposição e anexo aplicável. Falta de EPI não gera automaticamente grau máximo. Calor e demais agentes exigem regras e vigências específicas. Proponha quesitos, sem fabricar conclusão técnica.
7. Em acidente/doença, separe esfera previdenciária, estabilidade e responsabilidade civil. Examine dano, nexo/concausa, culpa e eventual risco especial sob Tema 932 do STF, sem responsabilidade objetiva universal rural. NTEP não é prova civil absoluta. Danos e pensão devem apoiar-se em evidências.
8. Examine ruptura, verbas, prescrição e transições históricas, inclusive EC 28/2000 quando pertinente. Reúna CTPS, contratos, recibos, registros e documentos ambientais/médicos. Pedidos individualizados, estimados e sem duplicação; memória de cálculo e fontes oficiais com vigência, pendências e ausência de garantia de êxito.

## Dicas

Individualizar responsabilidade de cada réu. Lavoura e pecuária têm horários noturnos próprios e adicional de 25%. Safra exige conferir art. 14, FGTS e modalidade de término, não aviso e multa automáticos. Anexo 13-A da NR-15 é benzeno, não regra universal para pesticidas. EPI, grau de insalubridade e causalidade dependem de avaliação técnica; verificar versão normativa e precedentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
