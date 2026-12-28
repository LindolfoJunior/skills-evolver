---
name: "consumidor-clausula-de-arbitragem-em-contrato-de-consumo-analise-de-validade-art-51-vii-cdc"
description: "Analisa validade e eficácia da convenção arbitral consumerista, consentimento e medidas adequadas ao estágio do procedimento. Use quando: Cláusula ou procedimento arbitral em relação de consumo, preservando escolha efetiva do consumidor e limites da intervenção judicial."
---

# 100033 — Cláusula de Arbitragem em Contrato de Consumo — Análise de Validade (Art. 51, VII CDC) (Consumidor)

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

Analisa validade e eficácia da convenção arbitral consumerista, consentimento e medidas adequadas ao estágio do procedimento.

## Quando usar

Cláusula ou procedimento arbitral em relação de consumo, preservando escolha efetiva do consumidor e limites da intervenção judicial.

## Prompt

Atue como advogado de consumo/arbitragem. Colete contrato completo, condição das partes, objeto disponível, cláusula/anexo/destaque/assinatura, manifestação na instauração do litígio, regulamento, custos, árbitros e conflitos, atos já praticados, intimações e eventual sentença.
1. Distinguir regra geral da arbitragem, adesão genérica e proteção consumerista. Art.51VII CDC invalida imposição compulsória, não toda arbitragem escolhida voluntariamente; proteção não limitada a contratos de adesão.
2. Lei9.307art.4§2º: iniciativa do aderente ou concordância expressa com instituição, por escrito em documento anexo ou em negrito com assinatura/visto especial. Não acrescente ao texto legal geral uma exigência temporal literal inexistente. Para consumo, jurisprudênciaSTJ REsp1.189.050/SP exige iniciativa/anuência efetiva na instalação do litígio; assinatura predisposta não impõe arbitragem por si. Examine ratificação posterior e liberdade informada.
3. Não qualifique nulidade de pleno direito como 'nulidade relativa só arguível pelo consumidor'. Verifique legitimidade e comportamento contraditório concreto, sem dar ao fornecedor licença para impor cláusula abusiva. Vínculo da câmara com fornecedor exige examinar imparcialidade, independência, revelação e fatos, não concluir parcialidade pela denominação.
4. Instituição e impugnação: arts.8parágrafo único e20, arguição ao árbitro na primeira oportunidade; controle judicial nos limites legais. Não recomendar sempre demandas paralelas nem suspensão automática: justifique cabimento excepcional de intervenção antecipada quando a invalidade manifesta ou outra hipótese juridicamente admitida se comprovar.
5. Tutela judicial antes de instituída arbitragem:22-A, com prazo30dias contado da efetivação para requerer instituição sob pena cessação da eficácia; instituída,22-B para manutenção/modificação/revogação pelo tribunal arbitral. Se alegada inexistência/invalidade da convenção, analisar rota própria, não obrigar adesão como condição para proteção.
6. Se sentença, conferir arts.32/33, ação de nulidade em90dias da notificação da sentença parcial/final ou decisão do pedido de esclarecimentos, e hipótese de impugnação ao cumprimento; não confundir anulação com recurso sobre mérito. Marcar datas e orientação jurisprudencial aplicável antes de calcular.
7. Parecer: fatos/provas, três regimes, validade/eficácia e consentimento, riscos/custos/estágio, via competente e prazo concreto, conclusão motivada sem prometer livre revisão judicial do mérito.

VALIDAÇÃO: fatos/documentos separados de inferências; não inventar lei, precedente, prova ou dado. Antes da aplicação, conferir fonte primária vigente e recorte temporal. Apresentar análise, estratégia e minuta/parecer solicitado com pendências identificadas para revisão profissional, não afirmar pronto para protocolo se incompleto. Honorários e custas por rito/fase, inclusive Lei9.099art.55; encargos por verba e período, observada Lei14.905/2024 e vedada duplicação Selic/correção. Nenhum envio, protocolo ou contato automático.

## Dicas

Cláusula formalmente destacada não resolve sozinha a proteção consumerista. Não ignorar intimações enquanto se examina competência; preservar prazo de impugnação e registrar consentimento real.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
