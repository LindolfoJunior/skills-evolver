---
name: "trabalhista-indenizacao-substitutiva-de-reintegracao"
description: "Avalia cabimento e quantificação da indenização substitutiva de estabilidade, distinguindo regimes e evitando projeções e reflexos automáticos. Use quando: Quando a garantia de emprego estiver demonstrada e houver fundamento para substituir a reintegração por indenização, inclusive término do período protegido; não basta preferência genérica pelo pagamento."
---

# 100002 — Indenização Substitutiva de Reintegração (Trabalhista)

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

Avalia cabimento e quantificação da indenização substitutiva de estabilidade, distinguindo regimes e evitando projeções e reflexos automáticos.

## Quando usar

Quando a garantia de emprego estiver demonstrada e houver fundamento para substituir a reintegração por indenização, inclusive término do período protegido; não basta preferência genérica pelo pagamento.

## Prompt

Elabore minuta fundamentada de indenização substitutiva de reintegração.
1. Identifique a garantia e demonstre seus requisitos, período, ilegalidade alegada da ruptura e prescrição. Sem proteção demonstrada, não presuma indenização. Distinga gestante, acidente/doença, CIPA, sindicato e proteção convencional.
2. Explique a causa de conversão: período já exaurido (Súmula396/TST) ou inviabilidade juridicamente demonstrada. Os arts.496 e497 da CLT não autorizam dobrar indistintamente toda indenização de estabilidade provisória. Na CIPA, a extinção efetiva do estabelecimento deve ser examinada à luz da Súmula339,II: pode afastar reintegração e indenização; não trate simples reestruturação como extinção.
3. Calcule início e fim conforme a modalidade. Na acidentária examine art.118 da Lei8.213, Súmula378 e Tema125/TST, inclusive doença ocupacional reconhecida após a dispensa com nexo causal ou concausal sem exigência automática de B91 ou afastamento superior a15 dias. Não fixe alta médica fictícia.
4. Discrimine remuneração e vantagens efetivamente abrangidas, reajustes comprovados, décimo terceiro, férias com terço e FGTS quando juridicamente cabíveis. Explique natureza e incidências por parcela. Não aplique automaticamente multa de40% a toda base nem duplique verbas rescisórias. Dedução exige pagamento comprovado da mesma rubrica/período, não abatimento indistinto de toda rescisão.
5. Não afirme que a indenização sempre projeta o vínculo ou altera a baixa na CTPS. Examine modalidade, pedido, título e jurisprudência pertinente para eventual retificação; diferencie efeitos indenizatórios e reconhecimento de continuidade contratual. Benefícios condicionados ao trabalho efetivo exigem análise própria.
6. Apresente memória por competência, critérios atualizados de juros/correção, pedidos estimados CLT840, riscos e documentos faltantes. Não invente precedentes nem índices. Tributação, contribuições e privilégio concursal dependem da natureza e regime, não de afirmação genérica de isenção/prioridade ilimitada.
Data normativa: Lei15.371/2026 vigora em01/01/2027 (art.14); sua nova proteção parental e indenização específica não se aplicam como regra vigente aos fatos de2026. Para eventos posteriores confira requisitos próprios.

## Dicas

Prove primeiro a estabilidade e só depois calcule. Conversão não significa indenização dobrada universal. Separe recomposição do período protegido, parcelas já pagas e obrigações de registro. Não apresente CTPS projetada ou40% do FGTS como efeito necessário de qualquer indenização.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
