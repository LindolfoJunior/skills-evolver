---
name: "consumidor-acao-coletiva-consumerista"
description: "Gera petição inicial para ação coletiva consumerista (ação civil pública ou ação coletiva lato sensu), visando à tutela de direitos difusos, coletivos stricto sensu ou individuais homogêneos de consumidores, com base no CDC (arts. 81 a 104), na Lei de Ação Civil Pública (Lei 7.347/85) e no Código de Processo Civil. Abrange pedidos de obrigação de fazer/não fazer, indenização coletiva e liquidação individual de danos. Use quando: - Fornecedor lesa múltiplos consumidores com a mesma prática abusiva (cláusula abusiva, propaganda enganosa, defeito em série) - Violação de direitos difusos (meio ambiente do consumo, publicidade enganosa massiva) - Lesão a direitos coletivos de grupo determinável (associados, clientes de plano de saúde) - Direitos individuais homogêneos com origem comum (art. 81, III, CDC) — ação coletiva mais frequente - Legitimado ativo: MP, Defensoria Pública, associações..."
---

# 10 — Ação Coletiva Consumerista (Consumidor)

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

Gera petição inicial para ação coletiva consumerista (ação civil pública ou ação coletiva lato sensu), visando à tutela de direitos difusos, coletivos stricto sensu ou individuais homogêneos de consumidores, com base no CDC (arts. 81 a 104), na Lei de Ação Civil Pública (Lei 7.347/85) e no Código de Processo Civil. Abrange pedidos de obrigação de fazer/não fazer, indenização coletiva e liquidação individual de danos.

## Quando usar

- Fornecedor lesa múltiplos consumidores com a mesma prática abusiva (cláusula abusiva, propaganda enganosa, defeito em série)
- Violação de direitos difusos (meio ambiente do consumo, publicidade enganosa massiva)
- Lesão a direitos coletivos de grupo determinável (associados, clientes de plano de saúde)
- Direitos individuais homogêneos com origem comum (art. 81, III, CDC) — ação coletiva mais frequente
- Legitimado ativo: MP, Defensoria Pública, associações, sindicatos, entes públicos (fundamentar CDC82, LACP5 e/ou norma constitucional pertinente a cada legitimado)

## Prompt

Você é um advogado especializado em direito coletivo do consumidor, com domínio do CDC (arts. 81-104) e da Lei de Ação Civil Pública (Lei 7.347/85). Redige peças técnicas, objetivas e bem fundamentadas.

## Dicas

Distinguir direitos difusos, coletivos em sentido estrito e individuais homogêneos; a existência de muitos consumidores não dispensa origem comum, pertinência ou legitimidade. Não confundir fundo coletivo com créditos individuais. Tema1075 não elimina limites objetivos/subjetivos do título. Conferir competência, publicidade e honorários conforme autor e espécie de ação. Art85CDC é vetado; CPC554 não rege genericamente a tutela coletiva de consumo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
