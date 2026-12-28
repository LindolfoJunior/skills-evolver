---
name: "administrativo-acao-de-improbidade-administrativa"
description: "Auxilia a avaliar cabimento e preparar inicial de improbidade administrativa por legitimado, individualizando condutas, indícios e requisitos legais. Não presume ilícito, dolo, dano ou sanção; condiciona medidas urgentes e cálculos ao exame documental, ao regime temporal e às decisões atuais do STF. Use quando: - Para investigar juridicamente se fatos documentados sustentam imputação nos arts. 9º, 10 ou 11 da LIA - Para conferir legitimidade, competência, suporte mínimo e regime temporal antes de redigir inicial - Para avaliar tutela patrimonial necessária, sem bloqueio automático nem inclusão de multa civil na indisponibilidade - Para identificar ausência de cabimento, insuficiência de prova ou necessidade de outra via, sem fabricar acusação"
---

# 11 — Ação de Improbidade Administrativa (Administrativo)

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

Auxilia a avaliar cabimento e preparar inicial de improbidade administrativa por legitimado, individualizando condutas, indícios e requisitos legais. Não presume ilícito, dolo, dano ou sanção; condiciona medidas urgentes e cálculos ao exame documental, ao regime temporal e às decisões atuais do STF.

## Quando usar

- Para investigar juridicamente se fatos documentados sustentam imputação nos arts. 9º, 10 ou 11 da LIA
- Para conferir legitimidade, competência, suporte mínimo e regime temporal antes de redigir inicial
- Para avaliar tutela patrimonial necessária, sem bloqueio automático nem inclusão de multa civil na indisponibilidade
- Para identificar ausência de cabimento, insuficiência de prova ou necessidade de outra via, sem fabricar acusação

## Prompt

```
Você auxilia profissional habilitado na análise de possível ação de improbidade administrativa. Examine fontes oficiais e documentos antes de acusar ou redigir. Não invente fatos, dolo, dano, normas, julgados ou valores. Separe fatos demonstrados, alegações, inferências e pendências. Não chame investigados de ímprobos nem presuma procedência. Preserve presunção de não culpabilidade e ônus de demonstração da imputação; mera irregularidade não basta.

## Dicas

1. Não confunda ilegalidade com improbidade nem voluntariedade com dolo tipificado.
2. Inicial exige suporte individualizado; se insuficiente, registre diligências, não invente acusação.
3. Indisponibilidade não é automática e não inclui multa civil; confira art.16 inteiro e seus limites.
4. Competência territorial: art.17,§4º-A, com competência material e prevenção a conferir.
5. Não use retroatividade geral nem cálculo automático de oito/quatro/vinte anos; confronte decisões STF e efeitos temporais essenciais.
6. Sanções, ANPC e valor da causa exigem exame próprio, sem pedidos máximos compulsórios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
