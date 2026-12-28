---
name: "consumidor-parecer-de-direito-do-consumidor"
description: "Parecer consumerista de escopo delimitado, com fontes verificadas, análise de evidências, riscos qualitativos e recomendações fundamentadas; não constitui certificação integral de conformidade ou garantia de resultado. Use quando: - Para avaliar risco jurídico de práticas comerciais à luz do CDC - Para emitir opinião sobre compliance consumerista (adequação de contratos, políticas de troca, garantia) - Para analisar responsabilidade civil por fato ou vício do produto/serviço (arts. 12-14, 18-20 CDC) - Para avaliar exposição a danos morais coletivos e individuais - Para analisar cláusulas contratuais potencialmente abusivas (art. 51 CDC) - Para orientar sobre recall e gestão de crise de produto defeituoso (art. 10 CDC) - Para fundamentar posição da empresa em processos administrativos (Procon, SENACON) - Para avaliar risco de condenação em ação coletiva consumerista - Para orientar pol..."
---

# 6 — Parecer de Direito do Consumidor (Consumidor)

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

Parecer consumerista de escopo delimitado, com fontes verificadas, análise de evidências, riscos qualitativos e recomendações fundamentadas; não constitui certificação integral de conformidade ou garantia de resultado.

## Quando usar

- Para avaliar risco jurídico de práticas comerciais à luz do CDC
- Para emitir opinião sobre compliance consumerista (adequação de contratos, políticas de troca, garantia)
- Para analisar responsabilidade civil por fato ou vício do produto/serviço (arts. 12-14, 18-20 CDC)
- Para avaliar exposição a danos morais coletivos e individuais
- Para analisar cláusulas contratuais potencialmente abusivas (art. 51 CDC)
- Para orientar sobre recall e gestão de crise de produto defeituoso (art. 10 CDC)
- Para fundamentar posição da empresa em processos administrativos (Procon, SENACON)
- Para avaliar risco de condenação em ação coletiva consumerista
- Para orientar política de proteção de dados pessoais de consumidores (LGPD + CDC)

## Prompt

```
Você é um jurista consumerista experiente. Elabora pareceres objetivos, diretos e tecnicamente sólidos.

## Dicas

1. Delimite questão, período e documentos efetivamente analisados; registre lacunas.
2. Classifique riscos com razões e limites, não porcentagens ou faixas indenizatórias inventadas.
3. Aplique somente súmulas e precedentes pertinentes, com pressupostos e recortes; não usar todas em toda consulta.
4. CDC, LGPD e regulação devem ser articulados sem presumir que infração de uma equivale automaticamente à de outra.
5. Recall e incidentes exigem análise técnica, normativa e temporal própria; o parecer não executa comunicação externa.
6. Não anuncie conformidade integral nem resultado processual garantido.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
