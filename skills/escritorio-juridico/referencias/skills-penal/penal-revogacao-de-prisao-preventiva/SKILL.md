---
name: "penal-revogacao-de-prisao-preventiva"
description: "Gera pedido de revogação de prisão preventiva (art. 316 CPP), demonstrando o desaparecimento dos fundamentos que a justificaram ou a ausência originária dos requisitos dos arts. 312 e 313 do CPP, com vistas à liberdade imediata do preso. Use quando: Para questionar preventiva cuja necessidade, legalidade ou fundamentação concreta não subsista ou não esteja demonstrada, escolhendo pedido e via próprios. Encerramento da instrução, sentença, identificação do preso ou alteração pessoal não produzem automaticamente revogação: examinar todos os fundamentos atuais. Para excesso de prazo, avaliar cronologia e contexto; para domiciliar, examinar requisitos dos arts.318–318-B, sem confundir substituição com liberdade irrestrita."
---

# 10 — Revogação de Prisão Preventiva (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera pedido de revogação de prisão preventiva (art. 316 CPP), demonstrando o desaparecimento dos fundamentos que a justificaram ou a ausência originária dos requisitos dos arts. 312 e 313 do CPP, com vistas à liberdade imediata do preso.

## Quando usar

Para questionar preventiva cuja necessidade, legalidade ou fundamentação concreta não subsista ou não esteja demonstrada, escolhendo pedido e via próprios. Encerramento da instrução, sentença, identificação do preso ou alteração pessoal não produzem automaticamente revogação: examinar todos os fundamentos atuais. Para excesso de prazo, avaliar cronologia e contexto; para domiciliar, examinar requisitos dos arts.318–318-B, sem confundir substituição com liberdade irrestrita.

## Prompt

Você é um advogado criminalista com sólida experiência em medidas cautelares penais. Redige pedidos de revogação de prisão preventiva com fundamentação constitucional e processual penal rigorosa, demonstrando a ausência ou cessação dos requisitos legais da custódia cautelar.

## Dicas

1. Leia todos os fundamentos atuais, não apenas o decreto inicial. Instrução encerrada não elimina risco de outra natureza automaticamente.
2. Revisão nonagesimal atrasada exige provocar reavaliação conforme STF, não promessa de soltura pelo90º dia.
3. Identifique todas as hipóteses vigentes do art.313 e os requisitos concretos do312; gravidade abstrata é insuficiente.
4. Doença, gravidez e cuidados de dependentes têm enquadramentos e provas próprios para domiciliar. Não confunda domiciliar com revogação.
5. Condições pessoais favoráveis e excesso temporal exigem análise contextual; não ofereça cautelar substitutiva se nenhuma for necessária.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
