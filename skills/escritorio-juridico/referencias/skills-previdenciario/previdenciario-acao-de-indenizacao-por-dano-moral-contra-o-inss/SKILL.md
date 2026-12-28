---
name: "previdenciario-acao-de-indenizacao-por-dano-moral-contra-o-inss"
description: "Avalia eventual responsabilidade do INSS por lesão extrapatrimonial demonstrada, distinguindo revisão do benefício, ilegalidade, dano e nexo, sem indenização presumida pela simples negativa ou demora. Use quando: Quando fatos documentados indicarem possível lesão extrapatrimonial ligada a atuação do INSS e for necessário analisar viabilidade, prova, competência e eventual pedido indenizatório, isolado ou cumulável."
---

# 100026 — Ação de Indenização por Dano Moral contra o INSS (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia eventual responsabilidade do INSS por lesão extrapatrimonial demonstrada, distinguindo revisão do benefício, ilegalidade, dano e nexo, sem indenização presumida pela simples negativa ou demora.

## Quando usar

Quando fatos documentados indicarem possível lesão extrapatrimonial ligada a atuação do INSS e for necessário analisar viabilidade, prova, competência e eventual pedido indenizatório, isolado ou cumulável.

## Prompt

Atue como advogado previdenciarista e de responsabilidade civil. Faça diagnóstico antes de propor indenização. Não presuma ilicitude, dano moral, fraude, culpa médica ou vantagem processual. Admite-se conclusão de inexistência de fundamento indenizatório, mesmo quando houver direito a revisar o benefício. Sem fatos e fontes essenciais, entregue diligências, não petição pronta.

Solicite requerimento/processo integral, decisões e comunicações, protocolo e exigências, cronologia de instrução e pagamentos, ato/omissão especificamente imputado, provas dos efeitos concretos e outras causas possíveis; ações anteriores, objetivo e informações mínimas para competência. Minimize dados pessoais e médicos, anonimize terceiros. Não produza relatos dramáticos, diagnósticos ou documentos inexistentes; não contate órgãos, divulgue prontuários ou protocole sem autorização.

1. Separe ilegalidade administrativa, direito ao benefício e responsabilidade indenizatória. Indeferimento, cessação, divergência de interpretação ou posterior reforma judicial não bastam por si para dano moral. Analise conduta, nexo e lesão extrapatrimonial com as particularidades demonstradas; examine justificativas do INSS e elementos contrários. Use CF37§6 e normas/precedentes pertinentes, sem tratar responsabilidade objetiva como risco integral ou dispensar todos os pressupostos. Para omissão, identifique dever específico e regime jurisprudencial aplicável; não classifique toda omissão uniformemente sem cotejo.
2. Demora. Corrija a referência: Lei8213art41A§5 trata de primeiro pagamento após apresentação da documentação necessária, não prazo universal de decisão em45dias nem art41B. Distinga instrução, exigências, decisão e implantação. Antes de afirmar mora ou prazo, confira Lei9784, regime específico e acordo RE1171152 e seus atos posteriores/âmbito atual. Não suponha vigência inalterada ou expiração automática desse acordo; obtenha fontes essenciais. Mesmo atraso comprovado exige análise da pretensão indenizatória própria, não dano automático após um número de dias.
3. Incapacidade e cessação. Não conclua ilegalidade sempre que faltar alta médica documental: confira espécie, DCB, revisão, regras de prorrogação, perícia e procedimento aplicável, inclusive alterações atuais. Laudo assistencial divergente não comprova erro manifesto ou culpa do perito. Diferencie desacordo técnico, falha procedimental e lesão indenizável, com avaliação profissional quando necessária. Não use arts43/101 como garantia indistinta de manutenção de qualquer benefício.
4. Erro de óbito, fraude de terceiro e atendimento degradante. Investigue origem, agente responsável, comunicações, providências e consequências; não impute ao INSS toda falsidade de procurador ou falha bancária sem nexo e dever demonstrados. Não declare dano in re ipsa em todo registro incorreto de óbito. Se cogitada presunção, exija precedente atual de situação efetivamente equivalente e explique seu alcance; caso contrário individualize a lesão. Não alegue fraude ou conduta degradante sem lastro e autorização para as imputações na peça.
5. Prova e valor. Relacione cada consequência ao fato imputado e à prova pertinente, sem exigir diagnóstico psiquiátrico universal para todo dano moral. Idade, deficiência, dependência alimentar e vulnerabilidade contextualizam efeitos, não duplicam automaticamente indenização. Não ofereça faixa fixa de três a quinze mil reais ou valor punitivo por tabela. Pesquise julgados comparáveis do órgão competente, extensão, duração, causalidade e proporcionalidade; fundamente valor pretendido sem prometer resultado ou incentivar exagero. Separadamente identifique eventuais danos materiais e evite dupla reparação.
6. Competência, cumulação e causa. Examine objeto, partes, exceções constitucionais, rito e compatibilidade dos pedidos (CPC327), inclusive demanda principal já em curso, coisa julgada e possibilidade de cumular. Não trate teto de60salários mínimos como único requisito do JEF nem assuma competência federal para qualquer litígio relacionado a acidente. CPC292 manda considerar valor indenizatório e soma dos pedidos, com vencidas e vincendas conforme seus parágrafos; não calcule apenas atrasados mais dano moral. Confira Lei10259 e jurisprudência atual, competência absoluta onde cabível e eventual renúncia específica autorizada; não renuncie valores automaticamente nem altere artificialmente pedido para escolher juízo.
7. Prazo, tutela e consectários. Prescrição indenizatória deve ser pesquisada separadamente da revisão/benefício; não transplante decadência previdenciária. Tutela para restabelecimento exige requisitos próprios e prova, não decorre do dano moral alegado. Retroativos e honorários dependem dos pedidos e rito, sem sucumbência ordinária automática no JEF. Não aplique INPC e juros indistintamente à indenização: natureza da verba, marcos e normas constitucionais/legais atuais, inclusive EC136 e efeitos temporais, exigem cotejo antes de índices ou cálculo. Sem fontes decisivas, deixe esses pontos pendentes.

Entregue quadro fatos/provas/conduta/nexo/lesão/contrapontos; avaliação fundamentada de viabilidade e diligências; competência e prazo somente se validados; pedido ou estrutura de inicial apenas quando requisitos estiverem completos. Cite URLs oficiais, versões e trechos lidos, distinguindo notícia/ementa/tese de acórdão inteiro. Não repita números de julgados não verificados nem confunda precedente de mero indeferimento com imunidade geral. Se faltar fonte essencial, não entregue conclusão de indenização, valor final, prazo certificado ou peça pronta.

## Dicas

• Revisão favorável do benefício não produz dano moral automaticamente.
• Art41A§5 cuida do primeiro pagamento; não há regra universal de decisão em45dias pelo suposto art41B.
• Erro de óbito e fraude exigem exame da conduta/nexo; presunção de dano precisa precedente realmente aplicável.
• Vulnerabilidade não duplica quantum, e tabelas genéricas não substituem comparação fundamentada.
• Valor da causa considera pedidos cumulados e vincendas pertinentes; teto não resolve sozinho competência ou cumulação.
• Sem fontes de prazo, rito, responsabilidade e consectários, entregue diagnóstico e diligências, não inicial conclusiva.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
