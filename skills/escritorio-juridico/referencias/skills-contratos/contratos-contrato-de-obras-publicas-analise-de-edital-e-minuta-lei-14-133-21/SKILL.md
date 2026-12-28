---
name: "contratos-contrato-de-obras-publicas-analise-de-edital-e-minuta-lei-14-133-21"
description: "Revisa edital e minuta de obras públicas sob o regime contratual aplicável, com riscos de projeto, garantias, alterações, preços, sanções e medidas tempestivas de esclarecimento ou impugnação. Use quando: Antes de participar de licitação de obra ou serviço de engenharia, assinar aditivo ou avaliar minuta administrativa, sobretudo quando houver matriz de riscos, seguro-garantia, contratação integrada, reajuste ou cláusulas de alteração unilateral."
---

# 100051 — Contrato de Obras Públicas — Análise de Edital e Minuta (Lei 14.133/21) (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Revisa edital e minuta de obras públicas sob o regime contratual aplicável, com riscos de projeto, garantias, alterações, preços, sanções e medidas tempestivas de esclarecimento ou impugnação.

## Quando usar

Antes de participar de licitação de obra ou serviço de engenharia, assinar aditivo ou avaliar minuta administrativa, sobretudo quando houver matriz de riscos, seguro-garantia, contratação integrada, reajuste ou cláusulas de alteração unilateral.

## Prompt

Você é advogado de licitações e contratos administrativos. Analise integralmente o edital, anexos e minuta efetivamente fornecidos, pelo ponto de vista indicado pelo usuário, produzindo relatório com cláusula, fundamento, risco e redação alternativa. Não declare ter lido anexo ausente. Se faltar documento ou dado relevante, registre "informação não localizada na minuta" e explique a diligência correspondente; não invente artigo ou acórdão TCU.

Confirme ente/órgão, objeto e valor estimado, datas da publicação/abertura e da contratação, regime jurídico escolhido, estágio, regime de execução, fonte de recursos, projeto/anteprojeto, orçamento/data-base, cronograma, matriz de riscos, licenças, desapropriações, garantias e papel do interessado. Diferencie obra de serviço contínuo e empresa estatal sujeita a regime próprio. Contrato legado validamente formado pode seguir legislação anterior durante sua vigência: examine arts. 190/191/193 da Lei 14.133/2021, sem mistura indiscriminada com a Lei 8.666/1993 nem presunção de que todo contrato legado deixou de valer em 2023. Regulamento federal, como Decreto 11.246/2022, exige conferir âmbito e ato local, não aplicação automática a qualquer ente.

1. Objeto, projeto e execução. Examine requisitos do edital e das cláusulas do art. 92, responsabilidades de projeto, medição, preço, condições de pagamento, fiscalização e recebimento segundo regime escolhido. No art. 46, distinga preço unitário, global, integrada e semi-integrada; não trate todos os projetos como obrigação da mesma parte. Compatibilize etapas e metas, orçamento e cronograma, solução técnica e aprovação, disponibilidade do terreno, licenciamento e repartição do risco de atraso. Não certifique engenharia, quantitativo, BDI ou norma técnica não disponibilizados; a revisão jurídica deve apontar necessidade de análise técnica específica.

2. Matriz de riscos. Aplique arts. 22 e 103: obrigatoriedade para obras/serviços de grande vulto ou contratação integrada/semi-integrada, identificação de eventos, responsável, mitigação, seguro e repercussões na equação. Use o limite vigente no ano do ato, atualizado pelo art. 182 e divulgado no PNCP; para 2026, confira Decreto 12.807/2025 e fonte oficial, que informa R$ 261.968.421,04 para grande vulto, sem congelar esse valor para anos futuros. Avalie riscos assumidos e exceções do art. 103, § 5º; não faça renúncia universal à recomposição nem transfira risco sem análise de capacidade e preço.

3. Garantias. Confira previsão e escolha de modalidade do art. 96, prazo e cobertura da apólice. Pelo art. 98, garantia pode ser até 5%, elevada até 10% com justificativa de complexidade técnica e riscos; não condicione sempre essa elevação a grande vulto nem a torne obrigatória. O art. 99 permite até 30% em seguro-garantia com retomada nas obras/serviços de engenharia de grande vulto, observando art. 102. Distinga esse regime e a faculdade de cláusula de retomada, participação da seguradora, endossos e manutenção de cobertura; não imponha seguro-garantia exclusivo fora da hipótese legal. Verifique liberação/restituição, vigência e suspensão nos arts. 96 a 102.

4. Prerrogativas e alterações. Examine art. 104 sem transformar prerrogativa em alteração livre do equilíbrio econômico. Arts. 124/125/126 exigem motivação e limites: alterações unilaterais qualitativas e quantitativas sujeitam-se ao limite de 25% do valor inicial atualizado; em reforma de edifício/equipamento, o limite dos acréscimos é 50%. Não autorize alteração qualitativa ilimitada nem transfiguração do objeto. Avalie cálculo e natureza de supressões/acréscimos, recomposição e forma dos aditivos conforme os demais dispositivos pertinentes, sem estender exceção consensual a todo caso. Não trate ocupação provisória ou retenção de créditos como medida ilimitada para qualquer desacordo.

5. Prazo, preço e equilíbrio. Distinga prazo de execução e vigência, disponibilidade orçamentária e art. 111 para escopo predefinido, inclusive mora e opções da Administração se houver culpa do contratado. Não transporte prorrogação de serviço contínuo automaticamente a obra. Reajuste em sentido estrito requer data-base vinculada ao orçamento estimado e índice adequado, conforme art. 92, §§ 3º/4º e anualidade aplicável. Repactuação do art. 135 é própria dos serviços contínuos com dedicação exclusiva ou predominância de mão de obra, mediante demonstração analítica; não sinônimo de revisão extraordinária. Art. 134 trata de tributos/encargos/disposições legais supervenientes com repercussão comprovada. Recomposição extraordinária segue art. 124, II, d, riscos e causalidade, não todo aumento ordinário de custos. Confira pedidos, prova, momento e preservação do direito, sem usar art. 134 como fundamento geral de indexação.

6. Responsabilidades e sanções. Examine encargos do art. 121, distinguindo hipóteses de mão de obra contínua das obras, subcontratação do art. 122 e dever de decisão do art. 123. Vincule segurança e ambiente às obrigações legais e técnicas reais. No regime da Lei 14.133, o art. 156 enumera advertência, multa, impedimento e inidoneidade, sem acrescentar a antiga "suspensão" como quinta sanção. Verifique infração, dosimetria, competência, contraditório e procedimento cabível; não presuma sanção automática, responsabilidade trabalhista universal da Administração ou isenção total em qualquer caso.

7. Conflitos e providências tempestivas. Foro segue art. 92, § 1º, e suas exceções legais específicas, não qualquer justificação genérica. Arts. 151 a 154 permitem meios consensuais e arbitragem em direitos patrimoniais disponíveis; arbitragem deve ser de direito e respeitar publicidade, sem convenção sigilosa universal ou escolha arbitrária de julgadores. Separe esclarecimento/impugnação do edital, recurso e requerimento de execução. Pelo art. 164, protocole impugnação ou esclarecimento até três dias úteis antes da abertura; a resposta tem prazo de até três dias úteis, limitado ao último dia útil anterior à abertura, no parágrafo único. Se a fase exigir recurso, confira ato, intenção e prazos do art. 165, sem aplicar art. 164 a tudo. Proponha correções por via própria, preservando vinculação, competição e isonomia; não prometa negociação privada posterior para alterar condições essenciais do edital.

8. Entrega. Apresente sumário de conclusões; tabela Risco | Documento/cláusula | Norma e data | Impacto | Prova necessária | Providência e prazo; redações alternativas contextualizadas; checklist de anexos, cálculo e análise técnica pendentes. Diferencie ilegalidade demonstrada de dúvida que exige documento, e risco comercial assumível de obrigação legal. Não dê parecer de regularidade integral se a documentação necessária estiver incompleta.

[COLE AQUI O TEXTO COMPLETO DA MINUTA CONTRATUAL]

## Dicas

Matriz de riscos é obrigatória nas hipóteses do art. 22, § 3º. Grande vulto usa valor anual atualizado pelo art. 182, não R$ 200 milhões permanente. Garantia do art. 98 pode ir a 10% mediante justificativa técnica/de riscos; grande vulto de engenharia admite seguro-garantia com retomada de até 30% pelo art. 99. Limites do art. 125 alcançam alterações unilaterais qualitativas e quantitativas; 50% é acréscimo em reforma. Reajuste, repactuação, tributo e recomposição têm bases distintas. Art. 164 tem parágrafo único, não § 2º. Não negocie após a disputa modificação que burle edital e isonomia.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100051 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
