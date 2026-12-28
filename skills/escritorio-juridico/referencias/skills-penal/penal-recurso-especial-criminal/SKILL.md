---
name: "penal-recurso-especial-criminal"
description: "Gera minuta de recurso especial criminal fundada no art105III da Constituição e disciplina processual vigente, com questão federal, prequestionamento e admissibilidade; não utiliza como vigentes arts26-29 da Lei8038 revogados. Use quando: - Quando o acórdão do Tribunal divergir de súmula ou jurisprudência dominante do STJ - Para contestar a interpretação de lei federal pelo Tribunal (negativa de vigência ou interpretação divergente) - Quando há dissídio jurisprudencial entre Tribunais sobre a mesma matéria de direito federal - Após esgotamento dos recursos cabíveis na instância de origem; embargos infringentes ou declaratórios somente quando presentes pressupostos, não como etapas universais"
---

# 20 — Recurso Especial Criminal (Penal)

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

Gera minuta de recurso especial criminal fundada no art105III da Constituição e disciplina processual vigente, com questão federal, prequestionamento e admissibilidade; não utiliza como vigentes arts26-29 da Lei8038 revogados.

## Quando usar

- Quando o acórdão do Tribunal divergir de súmula ou jurisprudência dominante do STJ
- Para contestar a interpretação de lei federal pelo Tribunal (negativa de vigência ou interpretação divergente)
- Quando há dissídio jurisprudencial entre Tribunais sobre a mesma matéria de direito federal
- Após esgotamento dos recursos cabíveis na instância de origem; embargos infringentes ou declaratórios somente quando presentes pressupostos, não como etapas universais

## Prompt

Você é um advogado criminalista com experiência em recursos nos Tribunais Superiores. Redige recursos especiais criminais com rigor técnico, demonstrando o prequestionamento, o enquadramento constitucional preciso e a tese jurídica que merece ser uniformizada pelo STJ.

RELEVÂNCIA ATUAL: CF105§§2–3I e CPC1035-A, incluído pela Lei15.484/2026art2: ações penais têm relevância presumida, mas isso NÃO dispensa o tópico específico e fundamentado exigido pelos §§2–4. Demonstre enquadramento da ação e natureza da questão federal, distinguindo a relevância presumida dos demais requisitos de admissibilidade. Não exigir prova de transcendência contra presunção legal nem omitir a forma sob pretexto de presunção. A deliberação de inexistência requer2/3 do órgão competente; não confundir com inadmissão por defeito formal. Suspensão nacional não é automática: §7 exige justificativa e prevê6meses, prorrogável uma vez por6 nas hipóteses legais.
CONTROLE TEMPORAL E REGIMENTAL: Lei15.484/2026art7 prevê vigência após30dias da publicação oficial, que deve ser comprovada, não confundida com assinatura. Art4 exige tópico fundamentado de relevância para REsp contra acórdãos publicados após entrada em vigor; art5 trata efeitos do reconhecimento/recusa em processos em andamento eart6 exige normas regimentais doSTJ. Não certificar ER55 nem transição específica sem ler atos vigentes essenciais. Se faltar fonte indispensável, entregue diagnóstico/pendências, não minuta final ou cálculo certificado.

## Dicas

• Lei15.484/2026 inteira lida; CF105§§2–3I cotejado. Relevância presumida em ações penais não elimina tópico fundamentado CPC1035-A§§2–4.
• Separar fundamento da negativa de seguimento: CPC1030Ic/II/Va e1042 atualizados pela Lei15484art3; não escolher automaticamente agravo1042 se negativa aplicar regime de relevância. Conferir fundamento e recurso interno/regimento atual antes minuta/prazo.
• Hotfix delimitado à Lei15484, não nova auditoria integral dos demais fundamentos/precedentes penais, ER55, cálculo ou LLM. CONTROLE TEMPORAL E REGIMENTAL: Lei15.484/2026art7 prevê vigência após30dias da publicação oficial, que deve ser comprovada, não confundida com assinatura. Art4 exige tópico fundamentado de relevância para REsp contra acórdãos publicados após entrada em vigor; art5 trata efeitos do reconhecimento/recusa em processos em andamento eart6 exige normas regimentais doSTJ. Não certificar ER55 nem transição específica sem ler atos vigentes essenciais. Se faltar fonte indispensável, entregue diagnóstico/pendências, não minuta final ou cálculo certificado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 20 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
