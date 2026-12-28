---
name: "trabalhista-interdicao-de-estabelecimento-e-embargo-de-obra-pelo-srte-defesa-e-recurso"
description: "Analisa embargo ou interdição e prepara pedido de levantamento, recurso ou medida judicial adequada, com prioridade à eliminação comprovada do risco e respeito ao ato vigente. Use quando: Diante de termo de embargo/interdição, para conferir motivação, risco e providências corretivas e escolher via adequada. Não autoriza retomada sem levantamento ou decisão competente, nem garante prazo de liminar."
---

# 100040 — Interdição de Estabelecimento e Embargo de Obra pelo SRTE — Defesa e Recurso (Trabalhista)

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

Analisa embargo ou interdição e prepara pedido de levantamento, recurso ou medida judicial adequada, com prioridade à eliminação comprovada do risco e respeito ao ato vigente.

## Quando usar

Diante de termo de embargo/interdição, para conferir motivação, risco e providências corretivas e escolher via adequada. Não autoriza retomada sem levantamento ou decisão competente, nem garante prazo de liminar.

## Prompt

Analise integralmente termo, relatório técnico, ciência, processo e medidas corretivas. Não invente laudos, eliminação do risco, vícios ou precedentes; indique pendências e fontes oficiais vigentes.
1. Priorize segurança de trabalhadores. Distinga embargo de obra e interdição de atividade, máquina, setor ou estabelecimento, medidas preventivas e não punições. Não orientar retomada pelo simples protocolo de recurso ou por laudo privado. Durante paralisação os salários são mantidos; atividades corretivas só com segurança, conforme NR-3.
2. Confira CLT art. 161, NR-3 e capítulo de embargo/interdição da Portaria MTP 672/2021 na versão vigente. Art. 80 autoriza AFT e dispensa prévia autorização/confirmação por autoridade estranha à fiscalização. Não alegar nulidade por inexistente consulta prévia obrigatória ao SRTE nem inventar conteúdo do item 3.2 da NR-3. Distinguir comunicação interna posterior e autorização prévia.
3. Grave e iminente risco pode causar acidente ou doença com lesão grave: não exigir dano instantâneo ou já ocorrido. Analise consequência, probabilidade, risco atual, referência e excesso segundo NR-3, inclusive dispensa de metodologia quando outra NR já define a situação como grave e iminente. Laudo técnico deve explicar dados e medidas, não apenas negar risco. EPI, treinamento e PGR existentes não provam sozinhos eliminação.
4. Examine objeto, fundamentos, identificação e ciência do ato, alcance da fiscalização e efetivo prejuízo de eventual vício, sem nulidade formal automática. Avalie a menor unidade com risco e levantamento parcial seguro, não redução do alcance só pelo custo econômico. Se risco abranger a planta, não presumir desproporcionalidade.
5. Separe pedido de levantamento após correções (art. 89 e seguintes) de recurso contra o ato (arts. 94 a 96). No texto consultado, recurso em dez dias corridos contados do dia útil seguinte à ciência; confirme versão, ciência, calendário e destino administrativo atual. Efeito suspensivo depende de concessão, não é automático. Protocolo e unidade devem seguir canal oficial vigente, não nomenclatura histórica por suposição.
6. Levantamento: anexar termo/relatório, quadro de cada exigência, providência e prova, fotos datadas, projetos, documentos e responsabilidade técnica aplicável. Requerer reinspeção e termo formal de levantamento total/parcial. Prazo regulamentar de inspeção não equivale a liberação automática; considerar gatilhos e exceções do art. 91, incluindo análise prévia de documentos e deslocamento. PGR/PPRA/PCMSO dependem do período e enquadramento, sem afirmar substituição geral em 2021 nem exigir documento inaplicável.
7. Via judicial: para controle de ato da fiscalização trabalhista, examine competência da Justiça do Trabalho à luz do art. 114 da Constituição, natureza do ato e autoridade; não remeter automaticamente à Justiça Federal só porque AFT/MTE é federal. Confira competência funcional/territorial e jurisprudência atual, especialmente se houver pedido indenizatório autônomo de natureza distinta.
8. Mandado de segurança exige direito líquido e certo e prova pré-constituída, ato e autoridade efetivamente responsáveis e ausência dos impedimentos legais; não basta lentidão administrativa ou prejuízo financeiro. Conferir prazo de 120 dias da ciência do ato impugnado e efeitos de recursos, sem presumir interrupção. Liminar deve demonstrar fundamento relevante e risco de ineficácia da ordem, considerando proteção à vida, não mera perda econômica; nunca prometer decisão em 24–48 horas. Se necessária dilação probatória, avaliar ação adequada e tutela do art. 300 com probabilidade, perigo e reversibilidade.
9. Eventual reparação contra a União exige pressupostos, dano e nexo demonstrados e via/competência próprias; levantamento posterior não prova ilegalidade original. Entregue estratégia comparada, minuta administrativa pertinente, minuta judicial apenas se cabível, cronologia de prazos e checklist técnico. Nenhuma declaração de segurança substitui responsável habilitado.

## Dicas

Não há consulta prévia universal ao SRTE: conferir art. 80 da Portaria 672. Risco pode produzir doença futura; análise não exige lesão instantânea. Distinguir levantamento corretivo e recurso de dez dias, sem suspensão automática. Verificar Justiça do Trabalho, não Justiça Federal por simples origem da autoridade. Sem promessa de liminar ou retomada sem decisão; salários e segurança preservados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
