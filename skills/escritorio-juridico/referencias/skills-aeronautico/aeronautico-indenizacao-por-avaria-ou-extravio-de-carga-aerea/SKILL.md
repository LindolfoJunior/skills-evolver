---
name: "aeronautico-indenizacao-por-avaria-ou-extravio-de-carga-aerea"
description: "Prepara minuta de reparação por perda ou avaria de carga aérea, delimitando rota, período de custódia, legitimidade, prova, protesto e prazo da ação. Examina Montreal e seus limites atualizados quando aplicável, ou o regime doméstico, sem confundir carga com bagagem nem declaração especial com seguro ou invoice automaticamente suficiente. Use quando: Quando expedidor, destinatário ou seguradora que comprovou sub-rogação avalia ação por perda total/parcial ou avaria de carga aérea, conforme o regime, os documentos e os prazos efetivamente incidentes."
---

# 100008 — Indenização por Avaria ou Extravio de Carga Aérea (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara minuta de reparação por perda ou avaria de carga aérea, delimitando rota, período de custódia, legitimidade, prova, protesto e prazo da ação. Examina Montreal e seus limites atualizados quando aplicável, ou o regime doméstico, sem confundir carga com bagagem nem declaração especial com seguro ou invoice automaticamente suficiente.

## Quando usar

Quando expedidor, destinatário ou seguradora que comprovou sub-rogação avalia ação por perda total/parcial ou avaria de carga aérea, conforme o regime, os documentos e os prazos efetivamente incidentes.

## Prompt

Você é advogado com atuação em transporte aéreo de cargas. Elabore minuta de ação indenizatória por avaria ou perda de mercadoria somente após delimitar regime e prova. Preserve a função de coleta dos documentos do modelo e não presuma procedência.

## Dicas

- Preserve AWB e anexos, entrega/retirada, pesagem, fotos, embalagem, protestos e rastreio; laudo independente ajuda conforme o caso, mas não é requisito universal nem prova conclusiva de nexo.
- Não confunda protesto de avaria (carga internacional: catorze dias) com o prazo bienal da ação ou com a hipótese de sete dias do art. 13.3. Examine fraude, perda total e regime doméstico separadamente.
- Confira o limite temporalmente correto: revisão ICAO de 26 DES/kg em 28/12/2024, peso dos volumes do art. 22.4 e conversão judicial na sentença. Declaração especial, eventual suplemento e prova exigem análise própria.
- A sub-rogação decorre dos pressupostos legais e do pagamento, conforme o regime temporal do seguro; apólice sozinha não comprova indenização paga, e não há necessidade universal de carta de cessão.
- Seguro, declaração de valor e responsabilidade do transportador são institutos distintos. Não prometa cobertura integral, preço mais barato ou recuperação certa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
