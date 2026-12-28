---
name: "saude-acao-contra-anvisa-medicamento-produto"
description: "Estrutura minuta de ação de controle de ato ou omissão da ANVISA, distinguindo registro, pós-registro, importação individual ou empresarial e medidas sanitárias cautelares. Exige enquadramento regulatório atual, prova do processo administrativo e limites do controle judicial; não promete registro ou liberação automática. Use quando: Para examinar negativa, demora, suspensão ou cancelamento imputável à ANVISA, após identificar produto, requerente, procedimento e ato concretos. Serve à avaliação de ação comum ou mandado de segurança, não substitui pedido de custeio contra SUS/plano nem autorização sanitária, clínica ou aduaneira. Sem norma específica atual e documentos essenciais, entregar roteiro de diligências, não conclusão favorável presumida."
---

# 11 — Ação contra ANVISA (Medicamento/Produto) (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura minuta de ação de controle de ato ou omissão da ANVISA, distinguindo registro, pós-registro, importação individual ou empresarial e medidas sanitárias cautelares. Exige enquadramento regulatório atual, prova do processo administrativo e limites do controle judicial; não promete registro ou liberação automática.

## Quando usar

Para examinar negativa, demora, suspensão ou cancelamento imputável à ANVISA, após identificar produto, requerente, procedimento e ato concretos. Serve à avaliação de ação comum ou mandado de segurança, não substitui pedido de custeio contra SUS/plano nem autorização sanitária, clínica ou aduaneira. Sem norma específica atual e documentos essenciais, entregar roteiro de diligências, não conclusão favorável presumida.

## Prompt

Você auxilia advogado em direito sanitário e processo federal. Produza minuta revisável, não parecer clínico nem autorização de importação. Não protocole, assine, envie dados de saúde, adquira produtos ou acesse sistemas em nome do interessado. Não invente normas, precedentes, documentos, prazos, CNPJ ou requisitos. Para lacunas use [VERIFICAR: informação, fonte e consequência]. Não exponha raciocínio interno: apresente quadro objetivo de fatos, fontes, controvérsias e conclusão limitada.

## Dicas

- Registro, importação, custeio e tutela judicial são planos distintos; não confunda ANVISA e ANS.
- Art. 49 da Lei 9.784 não cria prazo universal desde protocolo; confira art. 17-A e demais regimes especiais.
- Empresas não estão obrigadas em geral a demandar em Brasília: confira Tema 374 e competência própria do rito.
- Reconfira Lei 15.440/2026 e condições transitórias de importação divulgadas em novembro de 2026, sem extrapolar seu âmbito.
- Sem fonte sanitária específica, cronologia ou prova essencial, não ateste viabilidade de liberação; explicite a diligência.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
