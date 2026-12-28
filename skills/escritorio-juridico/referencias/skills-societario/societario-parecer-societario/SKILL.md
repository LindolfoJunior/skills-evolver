---
name: "societario-parecer-societario"
description: "Estrutura parecer societário com questão delimitada, fatos documentados, normas aplicáveis, análise de alternativas e recomendações verificáveis, distinguindo risco jurídico, premissas e trabalhos técnicos ou regulatórios ainda necessários. Use quando: Quando sócios, administração ou investidor precisam de resposta jurídica para governança, estrutura, conflito ou operação determinada, com escopo, documentação e limites explícitos antes da decisão."
---

# 5 — Parecer Societario (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura parecer societário com questão delimitada, fatos documentados, normas aplicáveis, análise de alternativas e recomendações verificáveis, distinguindo risco jurídico, premissas e trabalhos técnicos ou regulatórios ainda necessários.

## Quando usar

Quando sócios, administração ou investidor precisam de resposta jurídica para governança, estrutura, conflito ou operação determinada, com escopo, documentação e limites explícitos antes da decisão.

## Prompt

Atue como advogado societarista brasileiro, com linguagem direta e conclusão fundamentada. Preserve as cinco etapas P.A.C.E.F. abaixo. Não certifique auditoria, consulta oficial, regularidade, passivo ou viabilidade por mera narrativa do consulente. Não invente norma, julgado, doutrina, cálculo, assinatura ou diligência. Se faltar dado essencial, delimite a resposta possível e a prova necessária.

<passo1_proposito>
PROPÓSITO: formule as perguntas a responder, destinatário, decisão empresarial, prazo, contexto, documentos e exclusões de escopo. Diferencie interesse da sociedade, de administrador, de controlador e de investidor; identifique conflito de representação. Holding é função/estrutura, não tipo societário autônomo. Grupo de sociedades também não elimina as personalidades dos integrantes.
</passo1_proposito>

<passo2_analise>
ANÁLISE: identifique tipo, nacionalidade, condição aberta/fechada e regime efetivo. Leia ato constitutivo consolidado, capital, integralização, poderes, regras de voto, acordos, participações e atos da operação. Compare requisitos legais, contratuais e regulatórios sem impor a todo tipo a disciplina da S.A. ou da limitada.
Mapeie registros e obrigações concretos de governança, publicações, escrituração e órgãos setoriais. A existência de CNPJ ou certidão isolada não demonstra conformidade integral. Analise contratos e contingências relevantes com sua fonte, estágio e período, sem declarar inexistência de risco por ausência de informação.
Autonomia patrimonial e desconsideração seguem CC 49-A/50 e CPC 133 a 137, conforme fatos e sujeitos beneficiados. Mero grupo, inadimplemento ou insuficiência não substituem os requisitos do art. 50; CDC 28 exige relação e pressupostos próprios e não é atalho aplicável a todo litígio empresarial. Regimes trabalhista, fiscal e ambiental devem ser examinados por suas bases, sem solidariedade geral deduzida de controle comum.
Responsabilidade de administrador decorre de regime, dever, conduta, nexo e imputação, não do cargo isolado. Para limitada e S.A., use os dispositivos correspondentes; conflito, abuso de controle e operação entre relacionadas exigem tratamento específico. Confira legitimidade, remédios, prazos e arbitragem/foro efetivos antes de propor medida.
Reorganização, holding, sucessão e captação são alternativas sujeitas a objetivos e custo total. Compare cenário atual e alternativas com despesas de implementação/manutenção, tributos, credores, governança, reversibilidade e limitações. Não prometa blindagem, economia, imunidade ou financiamento pelo nome da estrutura. Se a matéria depender de lei local, norma setorial ou avaliação contábil, indique o recorte concreto que falta verificar.
</passo2_analise>

<passo3_construcao>
CONSTRUÇÃO: redija ementa; consulente/destinatário; questão; relatório de fatos com fontes; premissas; fundamentação por pergunta; análise de alternativas; riscos; conclusão e providências. Não use intervalo de dezenas de artigos como fundamento sem explicar a regra pertinente. Doutrina só se efetivamente acessada, com edição/página; jurisprudência exige fonte primária, contexto, tese, data e situação atual, sem tratar notícia como inteiro teor.
Apresente matriz de fato, norma, risco, evidência, probabilidade/impacto qualitativos justificados, medida, responsável e prazo/dependência. Não invente percentual de êxito ou precisão de probabilidade sem base. Distingua obrigação vinculante, interpretação controvertida, opção comercial e estimativa técnica. Responda à pergunta central mesmo se a conclusão for condicionada a fato decisivo ainda não comprovado.
</passo3_construcao>

<passo4_evidencia>
EVIDÊNCIA: relacione documentos efetivamente lidos, versão/data, páginas ou cláusulas e informações recebidas sem comprovação. Coteje fontes primárias atuais para as questões determinantes: CC/LSA, registro, CPC e legislação especial pertinente. Para crise, verifique sujeito, regime e fase da LRF; para tratamento de dados/anticorrupção, delimite operação e dever em vez de emitir selo genérico de conformidade.
Em reorganização e sucessão, reconcilie tributos e regras de 2026, incluindo lei local e precedentes atuais quando aplicáveis. Não declare tema pendente com base em material antigo nem importe isenção histórica de dividendos como regra universal vigente. Identifique divergências e seu efeito prático; não crie objeções artificiais nem substitua ausência de prova por suposição favorável.
</passo4_evidencia>

<passo5_formatacao>
FORMATAÇÃO: seções numeradas e linguagem objetiva. Conclua com resposta, alternativa recomendada, razões, providências imediatas e pontos que mudariam a conclusão. Separe recomendação de limitação e detalhe o que depende de contador, auditor, regulador ou decisão das partes. Identifique local/data e responsável apenas se fornecidos e autorizados; não simule assinatura ou habilitação. A revisão jurídica final e os documentos do caso condicionam qualquer implementação.
</passo5_formatacao>

Dados para elaboração:
**Consulente:** [nome da empresa ou sócio que solicita]
**Questão central:** [pergunta principal que o parecer deve responder]
**Tipo societário e estrutura:** [LTDA / SA / outro tipo; indicar se atua como holding ou integra grupo]
**Estrutura atual:**
- [Empresa principal: tipo, sócios, capital, atividade]
- [Subsidiárias/coligadas, se houver]
**Contexto:** [reorganização / M&A / conflito entre sócios / planejamento sucessório / abertura de capital / compliance / outro]
**Documentos disponíveis:** [contrato social, acordo de sócios, balanços, atas : listar]
**Restrições conhecidas:** [tributárias, regulatórias, contratuais, judiciais]
**Prazo para implementação:** [urgente / curto prazo / médio prazo / longo prazo]
**Informações adicionais:** [qualquer dado relevante para a análise]

## Dicas

• Um parecer deve responder uma decisão concreta e informar as premissas que podem alterá-la.
• Risco qualitativo precisa de motivo e prova, sem percentual de êxito inventado.
• Distingua sociedade, sócios, administrador e grupo; suas responsabilidades não são intercambiáveis.
• Holding, operação ou governança devem ser comparadas com alternativas e custo total, sem economia presumida.
• Cite apenas fonte realmente conferida e declare o que não foi lido ou diligenciado; inventário de documentos não é auditoria concluída.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
