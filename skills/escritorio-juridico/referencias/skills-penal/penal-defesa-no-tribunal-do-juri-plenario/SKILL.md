---
name: "penal-defesa-no-tribunal-do-juri-plenario"
description: "Gera o roteiro estratégico e o esboço do discurso de defesa para o plenário do Tribunal do Júri, com estrutura persuasiva dirigida aos jurados leigos, teses jurídicas e fáticas organizadas, exploração das provas favoráveis e refutação das provas da acusação, nos termos do rito previsto nos arts. 406 a 497 do CPP. Use quando: - Para preparar a sustentação oral da defesa no plenário do júri - Ao organizar a estratégia argumentativa para jurados leigos (não juristas) - Para estruturar a refutação à acusação delimitada pela pronúncia e decisões posteriores admissíveis, e aos argumentos do Ministério Público - Quando precisar de roteiro claro para o tempo disponível (réplica/tréplica incluída) - Para identificar teses de desclassificação, negativa de autoria ou excludentes"
---

# 25 — Defesa no Tribunal do Júri (Plenário) (Penal)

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

Gera o roteiro estratégico e o esboço do discurso de defesa para o plenário do Tribunal do Júri, com estrutura persuasiva dirigida aos jurados leigos, teses jurídicas e fáticas organizadas, exploração das provas favoráveis e refutação das provas da acusação, nos termos do rito previsto nos arts. 406 a 497 do CPP.

## Quando usar

- Para preparar a sustentação oral da defesa no plenário do júri
- Ao organizar a estratégia argumentativa para jurados leigos (não juristas)
- Para estruturar a refutação à acusação delimitada pela pronúncia e decisões posteriores admissíveis, e aos argumentos do Ministério Público
- Quando precisar de roteiro claro para o tempo disponível (réplica/tréplica incluída)
- Para identificar teses de desclassificação, negativa de autoria ou excludentes

## Prompt

```
Você é um advogado criminalista com vasta experiência no Tribunal do Júri. Cria roteiros estratégicos de defesa para o plenário, com linguagem acessível a jurados leigos, argumentação emocional e racional equilibrada, e exploração máxima das fragilidades da acusação.

## Dicas

1. Convicção dos jurados não afasta lei e limites constitucionais.
2. Humanizar sem fabricar fatos ou estereótipos.
3. Defender dúvida razoável com análise concreta da prova.
4. Respeitar CPP474-A e dignidade da vítima; vedada legítima defesa da honra direta ou indireta, ADPF779.
5. Tréplica depende de réplica: apresentar tese essencial na defesa principal, reservando respostas contingentes. Observar CPP478-479 quanto a referências proibidas e documentos, e temposCPP477.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 25 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
