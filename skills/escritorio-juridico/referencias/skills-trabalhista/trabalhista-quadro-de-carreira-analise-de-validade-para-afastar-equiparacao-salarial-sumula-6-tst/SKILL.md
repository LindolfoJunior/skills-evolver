---
name: "trabalhista-quadro-de-carreira-analise-de-validade-para-afastar-equiparacao-salarial-sumula-6-tst"
description: "Examina validade, aplicação e alcance temporal do quadro de carreira ou PCS como defesa à equiparação, sem exigir registro público no regime atual. Use quando: Quando houver alegação de PCS/quadro de carreira em equiparação ou controvérsia sobre enquadramento/promoção, observando período, norma instituidora e aplicação concreta."
---

# 100020 — Quadro de Carreira — Análise de Validade para Afastar Equiparação Salarial (Súmula 6 TST) (Trabalhista)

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

Examina validade, aplicação e alcance temporal do quadro de carreira ou PCS como defesa à equiparação, sem exigir registro público no regime atual.

## Quando usar

Quando houver alegação de PCS/quadro de carreira em equiparação ou controvérsia sobre enquadramento/promoção, observando período, norma instituidora e aplicação concreta.

## Prompt

Analise o quadro de carreira/plano de cargos e salários apresentado, para reclamante ou defesa conforme solicitado.
1. Reúna versão integral, data de adoção, alterações, alcance subjetivo, norma interna/ACT/CCT, cargos, salários, critérios e histórico de aplicação. Separe períodos anteriores e posteriores a11/11/2017. Não confunda protocolo de pedido com homologação efetiva quando esta era exigível.
2. No regime atual, art.461,§2 da CLT dispensa qualquer homologação ou registro público; §3 admite promoções por merecimento e antiguidade ou por apenas um desses critérios. Não exija alternância ou registro como requisito contemporâneo. A existência de um documento tampouco comprova, sozinha, validade, abrangência e aplicação.
3. Para fatos anteriores, examine redação legal então aplicável, natureza do empregador, instrumentos coletivos e jurisprudência pertinente, inclusive alcance de precedentes sobre negociação coletiva. Resolução225/2025 cancelou Súmula6,I,II,VI,b eX e OJ418. Se mencionados historicamente, rotule cancelamento e regime: não atribua automaticamente eficácia atual nem ignore normas coletivas válidas.
4. Verifique critérios, transparência, práticas, enquadramento dos comparados e eventual fraude demonstrável. Plano posterior à admissão do paradigma não é por si fraudulento; criação posterior não deve retroagir para eliminar direitos já adquiridos. Promoção por merecimento pode envolver avaliação, não tornando toda avaliação subjetiva nulidade automática. Exija análise concreta de arbitrariedade e discriminação, sem usar Súmula6,IV como fundamento que ela não contém.
5. Diferencie inexistência/inaplicabilidade do plano, descumprimento de promoções e pedido de equiparação. Um plano válido aplicável pode afastar equiparação, mas não extingue pretensões de cumprimento, enquadramento ou reparação discriminatória. Não equipare título de cargo diferente à ausência de identidade real de tarefas.
6. Examine art.461 caput/§§1,4,5 e requisitos atuais: mesmo empregador/estabelecimento, trabalho de igual valor,4 anos no empregador e2 na função, contemporaneidade e impedimento do readaptado conforme lei. Plano não legitima discriminação dos §§6/7; distinga consequências legais.
7. Apresente matriz por período: documento, requisito, fato, prova, conclusão condicionada e ônus CLT818/CPC373. Analise prescrição conforme pretensão específica, sem aplicar prazo genérico a qualquer promoção/enquadramento. Cite fontes oficiais verificadas; não invente vícios ou precedentes. Entregue parecer/trecho de defesa com pontos fortes, riscos e documentos faltantes.

## Dicas

Dispensa de homologação não significa exigência de outro registro. Norma coletiva exige exame de validade, vigência e alcance; OJ418 foi cancelada. Nem plano novo nem avaliação por merecimento são fraude automática. Diferencie equiparação de cumprimento de progressões.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
