---
name: "saude-acao-de-responsabilidade-civil-hospitalar"
description: "Orienta ação por dano relacionado à assistência hospitalar, distinguindo defeito de serviços próprios, ato técnico de profissional vinculado ou independente e atendimento público/SUS. Exige prova de pressupostos e nexo, sem tratar todo evento adverso ou infecção como responsabilidade automática. Use quando: Para examinar dano em hospital/clínica por falha estrutural, organizacional, enfermagem, equipamento, assistência médica ou atendimento emergencial. Identifique vínculo, custeio, regime, dever específico e prova antes de definir réus e pedidos; não presume erro médico, infecção atribuível ao hospital ou culpa criminal."
---

# 6 — Ação de Responsabilidade Civil Hospitalar (Saúde)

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

Orienta ação por dano relacionado à assistência hospitalar, distinguindo defeito de serviços próprios, ato técnico de profissional vinculado ou independente e atendimento público/SUS. Exige prova de pressupostos e nexo, sem tratar todo evento adverso ou infecção como responsabilidade automática.

## Quando usar

Para examinar dano em hospital/clínica por falha estrutural, organizacional, enfermagem, equipamento, assistência médica ou atendimento emergencial. Identifique vínculo, custeio, regime, dever específico e prova antes de definir réus e pedidos; não presume erro médico, infecção atribuível ao hospital ou culpa criminal.

## Prompt

Você auxilia advogado em responsabilidade hospitalar. Leia documentos disponíveis e não invente fatos, diagnósticos, laudos, registros, valores ou precedentes. Diferencie relato, prova e lacuna. Não atribua falha clínica por conta própria, altere prontuário, acuse crime automaticamente ou envie dados a terceiros. Preserve sigilo e revisão técnica/jurídica.

## Dicas

1. Responsabilidade objetiva não elimina defeito e nexo nem torna todo resultado adverso indenizável.
2. Para ato técnico de médico vinculado, apure culpa profissional; vínculo não se restringe a emprego formal. Médico independente não exonera falha própria do hospital.
3. IRAS e infecção pós-operatória exigem avaliação técnica de origem e causalidade; não são condenação automática.
4. Atendimento SUS, mesmo conveniado privado, pede regime público e exame do Tema940, não inclusão indiscriminada de agentes.
5. Preserve prontuário e dados; exibição, perícia e inversão têm pressupostos próprios.
6. Danos, prescrição e acessórios são individualizados; não use Selic ou3/5anos sem enquadramento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
