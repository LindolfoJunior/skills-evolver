---
name: "consumidor-violacao-do-dever-de-informacao-rotulagem-e-embalagem-deficiente-art-31-cdc"
description: "Ação ou representação por produto comercializado com informações insuficientes, ilegíveis, em idioma estrangeiro ou enganosas no rótulo ou embalagem, violando o dever de informação adequada e clara do art. 31 CDC. Use quando: Quando produto não traz informação obrigatória sobre composição, riscos, prazo de validade ou instruções de uso em português, violando o art. 31 CDC. Também em casos de informação enganosa sobre quantidade, peso ou características que induzam o consumidor ao erro (art. 37 CDC)."
---

# 100030 — Violação do Dever de Informação — Rotulagem e Embalagem Deficiente (Art. 31 CDC) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Ação ou representação por produto comercializado com informações insuficientes, ilegíveis, em idioma estrangeiro ou enganosas no rótulo ou embalagem, violando o dever de informação adequada e clara do art. 31 CDC.

## Quando usar

Quando produto não traz informação obrigatória sobre composição, riscos, prazo de validade ou instruções de uso em português, violando o art. 31 CDC. Também em casos de informação enganosa sobre quantidade, peso ou características que induzam o consumidor ao erro (art. 37 CDC).

## Prompt

Atue como advogado consumerista. Prepare a medida escolhida e juridicamente cabível por informação deficiente em produto; não transforme suspeita regulatória em infração ou indenização automática.
COLETA: categoria do produto, fabricante/importador e demais envolvidos, lote, fabricação/validade, canal e data da compra; rótulo completo e anúncio, idioma e legibilidade; informação questionada e norma aplicável na data; quantidade real e método de medição; utilização, dano e documentos; alertas/recall; consumidor atingido e providência pretendida. Não criar laudo nem recomendar uso de produto suspeito para produzir prova.
BASE: CDC6III/31 e8–10, conforme dever informacional e segurança; distinguir advertência de risco normal de produto que não pode ser colocado no mercado. Art.37 exige análise de publicidade; art.39IV não é consequência automática de qualquer alegação falsa, pois tem pressupostos próprios de exploração da vulnerabilidade.
REGULAÇÃO: identificar norma atualizada, escopo, categoria, exceções e transição antes de afirmar violação. Para alimentos embalados: RDC727/2022 trata rotulagem geral; RDC429/2020 e IN75/2020 tratam rotulagem nutricional, inclusive frontal conforme critérios. RDC786/2023 NÃO é norma de rotulagem nutricional: tratava exames de análises clínicas e foi substituída pela978/2025, matéria distinta. Não citar26/2015 como atual sem conferir consolidação na727. Distinguir alergia alimentar, doença celíaca e intolerância à lactose; Lei10.674/2003 trata declaração de glúten, não todos alérgenos. Conferir regras específicas e limiares, sem rotular lactose como alérgeno ou concluir fraude por exemplo isolado de ingrediente. Importados devem trazer informação obrigatória em português conforme CDC e norma específica; idioma adicional não é proibido por si só.
SAC: não usar Decreto6.523/2008 como vigente. Decreto13.135/2026 revoga11.034/2022 e entra em vigor20dias após publicação; verificar data do fato e escopos distintos dos arts.1/2. Norma de SAC não substitui norma de rótulo nem se aplica integralmente a todo produto.
RESPONSABILIDADE: separar vício de qualidade(18), quantidade(19), serviço(20) e fato do produto(12/13). Quantidade não se rege exclusivamente pelo18. Identificar papel e fundamento de cada réu; não afirmar solidariedade irrestrita ou responsabilidade de marketplace apenas pela existência de anúncio. Para acidente de consumo, dano e nexo precisam ser demonstrados mesmo em regime objetivo, com exame de excludentes. Recall não comprova sozinho causalidade individual.
MEDIDA E LEGITIMIDADE: escolher ação individual, notificação ou representação à autoridade competente. Pessoa física não é legitimada à ACP só porque muitos foram atingidos; conferir legitimados legais e requisitos da associação. TAC depende de órgão habilitado e acordo, não é direito à celebração automática. Não protocolar nem enviar representação sem autorização.
PEDIDOS: informação/adequação, substituição, complementação, abatimento, restituição ou reparação conforme regime, prazos e fatos; não impor todas alternativas cumulativamente. Dano moral não decorre apenas de comprar algo que não compraria se informado. Materiais exigem prova e nexo. Retirada geral de mercado/recall exige fundamento, adequação, legitimidade e provas, não é medida automática de ação individual. Urgência tem pressupostos próprios e extensão proporcional; multa se cabível com prazo e intimação pessoal pertinente(Tema1296). Prescrição/decadência e encargos devem ser qualificados por pretensão, sem regra universal.
SAÍDA: fatos comprovados e lacunas; norma específica com versão/data; enquadramento; responsabilidade/legitimidade; pedidos coerentes; prova técnica necessária. Se não conferir norma específica, declarar limitação e não afirmar certificação de conformidade nem inventar número de RDC.

## Dicas

• Fotografe todos os lados da embalagem, lote e condições de conservação; preserve produto sem expor terceiros ao risco.
• Não confunda legislação de alimentos com regras de exames laboratoriais.
• Declarações de glúten, alérgenos e lactose têm fundamentos distintos; consulte a regra pertinente.
• Divergência de quantidade exige método de medição adequado e exame das tolerâncias aplicáveis, não simples estimativa doméstica como laudo definitivo.
• Este roteiro não substitui auditoria sanitária integral de cada categoria; mantenha explícitas as verificações pendentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
