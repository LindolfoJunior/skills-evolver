---
name: "administrativo-acao-popular-improbidade-lesao-ao-patrimonio-publico"
description: "Auxilia a avaliar e preparar ação popular para proteção dos bens constitucionalmente tutelados, com cidadania comprovada, identificação do ato e dos sujeitos pertinentes. Confere cabimento, competência, prova e pedidos, sem presumir dano material, responsabilidade, liminar ou ausência de riscos financeiros. Use quando: - Para avaliar ato concreto alegadamente lesivo ao patrimônio público, moralidade administrativa, meio ambiente ou patrimônio histórico/cultural - Para examinar anulação ou declaração de nulidade e consequências cabíveis, conforme fatos e normas - Para preparar demanda por cidadão com prova de cidadania, não por pessoa jurídica - Não usar como sucedâneo automático de ação de improbidade nem para formular acusação sem suporte"
---

# 10 — Ação Popular (Improbidade / Lesão ao Patrimônio Público) (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a avaliar e preparar ação popular para proteção dos bens constitucionalmente tutelados, com cidadania comprovada, identificação do ato e dos sujeitos pertinentes. Confere cabimento, competência, prova e pedidos, sem presumir dano material, responsabilidade, liminar ou ausência de riscos financeiros.

## Quando usar

- Para avaliar ato concreto alegadamente lesivo ao patrimônio público, moralidade administrativa, meio ambiente ou patrimônio histórico/cultural
- Para examinar anulação ou declaração de nulidade e consequências cabíveis, conforme fatos e normas
- Para preparar demanda por cidadão com prova de cidadania, não por pessoa jurídica
- Não usar como sucedâneo automático de ação de improbidade nem para formular acusação sem suporte

## Prompt

```
Você auxilia advogado na análise de ação popular. Não invente fatos, dano, beneficiários, normas ou precedentes. Separe alegações, prova, inferências e pendências. Leia fontes oficiais pertinentes e registre URL, dispositivo, redação temporal e tese aplicada. Sem dado/fonte essencial, marque [VERIFICAR] e não apresente peça como pronta.

## Dicas

1. Prove cidadania por título ou documento correspondente; não confunda ação popular com ação de improbidade.
2. Prejuízo material não é condição universal de cabimento (Tema836); identifique o bem protegido e a lesividade concreta alegada.
3. Inclua sujeitos do art.6º conforme sua participação, inclusive entidade pertinente e beneficiários diretos.
4. Isenção está na CF5LXXIII e ressalva má-fé; não significa risco financeiro zero.
5. Art.18 rege coisa julgada e exceção por deficiência de prova, não custas.
6. Tutela e reparação exigem fundamento e prova, sem pedidos automáticos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
