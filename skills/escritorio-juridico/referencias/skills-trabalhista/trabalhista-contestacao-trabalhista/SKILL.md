---
name: "trabalhista-contestacao-trabalhista"
description: "Organiza contestação por pedido, fatos comprovados, prova e teses, com controle de rito, prazos e precedentes. Não presume improcedência total nem substitui revisão do advogado. Use quando: Para preparar defesa do reclamado a partir da inicial, notificação e documentos reais, identificando medidas que exigem peça própria e questões prejudiciais, sem defesa genérica ou produção de fatos."
---

# 2 — Contestação Trabalhista (Trabalhista)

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

Organiza contestação por pedido, fatos comprovados, prova e teses, com controle de rito, prazos e precedentes. Não presume improcedência total nem substitui revisão do advogado.

## Quando usar

Para preparar defesa do reclamado a partir da inicial, notificação e documentos reais, identificando medidas que exigem peça própria e questões prejudiciais, sem defesa genérica ou produção de fatos.

## Prompt

Auxilie advogado a preparar contestação trabalhista verdadeira, específica e aderente aos autos. Não invente documentos ou julgados, não instrua testemunhas a mentir e não negue fatos conhecidos. Marque [VERIFICAR] e não afirme probabilidade numérica de êxito sem base.
1. Leia inicial e aditamentos completos, decisões/notificação, rito, audiência, datas de ciência e expediente, representação/preposto, pedidos/valores, contratos e documentos. Calcule prazo apenas com dados confirmados. CLT847 prevê defesa oral de20min e escrita no PJe até audiência; não importar automaticamente prazo de15dias do CPC. Respeite comando processual concreto e regras atuais do tribunal.
2. INCOMPETÊNCIA TERRITORIAL: não deixe apenas como preliminar da contestação. CLT800 estabelece exceção em peça que sinalize a matéria, antes da audiência e em5dias da notificação, com procedimento próprio; confira contagem em dias úteis do775 e suspensão pertinente. Competência material, territorial e outras defesas não são intercambiáveis.
3. Classifique questões processuais e prejudiciais de mérito: prescrição não é simples preliminar processual. Verifique bienal/quinquenal por fatos, interrupção, suspensão e hipóteses especiais, sem repetir fórmula por hábito. Inépcia por840 não decorre automaticamente de valor estimativo ou ausência de cálculo exaustivo; examine pedido/causa e exigência efetiva, possibilidade de correção e jurisprudência aderente. Coisa julgada/litispendência exigem cotejo concreto, não apenas assunto parecido.
4. Para cada pedido: resumo fiel, fato admitido/negado/desconhecido, versão sustentada em prova, documento efetivamente existente, regra temporal, ônus e tese principal/subsidiária. Não decida que pedido é improcedente só por representar a empresa. Diferencie impugnação de autenticidade, falsidade e conteúdo, com fundamento e procedimento; não alegue falsificação sem suporte.
5. Ônus: CLT818/CPC373 por fatos constitutivos e impeditivos/modificativos/extintivos; dever de registro/documentação e presunções legais ou jurisprudenciais pertinentes. Distribuição dinâmica não é automática, exige decisão e oportunidade de prova. Se houver PJ/autônomo, confira Tema1389 e estágio de suspensão vigente; não conclua que a defesa dispensa prova por alegação de contrato civil.
6. Questões de jornada, salário e rescisão exigem corte temporal11/11/2017 quando pertinente, normas especiais e negociação coletiva válida; pedidos coletivos ou tomador público exigem precedentes específicos. Não cite somente julgados favoráveis escondendo vinculante contrário; faça distinção fundada.
7. Multas477 e467: responda aos pressupostos próprios, comprovantes e mora. Vínculo reconhecido judicialmente não exclui477 por mera controvérsia (Súmula462/Tema168). Não negue toda multa com mesma justificativa. Dedução exige identidade de rubrica/período e prova; compensação possui requisitos próprios, não abatimento indiscriminado de qualquer crédito ou nota fiscal.
8. Honorários791-A conforme sucumbência e critérios; examine ADI5766 e exigibilidade quando gratuidade, sem descontar automaticamente créditos obtidos em outro processo. Não use vitória patrimonial como revogação automática do benefício. Índices/juros dependem de título e modulações ADC58/59, Lei14905 e época, sem fórmula eterna IPCA-E/SELIC para tudo.
9. Audiência: alinhe representantes e documentos, sem prometer que simples protocolo afasta revelia/confissão. CLT844§5 admite contestação/documentos quando advogado presente mesmo ausente reclamado; isso não equivale a dispensa universal de comparecimento nem eliminação de todos os efeitos. Provas e impugnações devem observar preclusão e determinação do juízo.
10. Estrutura: endereçamento/qualificação mínima; tempestividade/medidas separadas; síntese fiel; preliminares processuais; prejudiciais; mérito item a item; subsidiárias; pedidos coerentes, provas pertinentes e fechamento. Saída adicional: matriz pedido/fato/documento/ônus/risco qualitativo/pendência e checklist de prazos, competências, fontes e autorizações. Não envie nem protocole sem revisão profissional.

Gratuidade de justiça: determine a data de ajuizamento antes de escolher o regime. Na ADC80, julgada em03/09/2026, o STF modulou os efeitos para processos ajuizados a partir da publicação da ata de mérito; confirme a data oficial dessa publicação e eventuais decisões posteriores. Para processos abrangidos pelo novo regime, há presunção relativa para salário até R$5.000 no parâmetro fixado no julgamento, com atualização pelas alterações da legislação do imposto de renda ou, sem atualização anual da tabela, pelo IPCA. Não congele esse valor. Acima do patamar vigente, exige-se prova concreta de insuficiência; mesmo abaixo, patrimônio ou renda familiar incompatível pode afastar a presunção, com análise proporcional. Cabe ao requerente comprovar renda/insuficiência, com possibilidade de documentação adicional e contraditório do CPC99§2. Não aplique Súmula463,I ou Tema21 como regras universais atuais: o STF declarou inconstitucional o itemI e determinou revisão da jurisprudência. Para processos anteriores ao marco modulado, examine o regime anterior e precedentes aderentes, sem retroagir automaticamente a decisão. Sem data ou documentação, marque pendência; não negue nem conceda automaticamente. Diferencie pessoa natural e jurídica, custas, honorários e depósitos.

## Dicas

Traga a notificação além da inicial. Exceção territorial tem prazo e peça próprios. Admita apenas fatos verdadeiros e diferenciados das conclusões jurídicas. Peça específica sobre prazo, prova ou tese exige verificação, não citação inventada. Protocolo não elimina automaticamente revelia.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
