---
name: "saude-acao-por-negativa-de-cobertura-de-procedimento-fora-do-rol-ans-tese-da-cobertura-ampliada-doenca-grave"
description: "Avalia cobertura extrarrol de plano de saúde sob a interpretação constitucional da ADI7265, com prova de todos os requisitos cumulativos e controle técnico. O nome histórico não cria exceção autônoma por doença grave ou rara; indicação médica ou registro sanitário isolados não garantem cobertura. Use quando: Quando a tecnologia ou indicação efetivamente não integra a cobertura do rol/DUT vigente e há negativa, mora irrazoável ou omissão da operadora. Primeiro diferencie exclusão legal, segmentação contratual, procedimento já incorporado e questão de rede. Não utilizar para prometer cobertura com base em uma condição isolada, ou para substituir regimes do SUS, pesquisa clínica e acesso expandido."
---

# 100006 — Ação por Negativa de Cobertura de Procedimento Fora do Rol ANS (Tese da Cobertura Ampliada / Doença Grave) (Saúde)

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

Avalia cobertura extrarrol de plano de saúde sob a interpretação constitucional da ADI7265, com prova de todos os requisitos cumulativos e controle técnico. O nome histórico não cria exceção autônoma por doença grave ou rara; indicação médica ou registro sanitário isolados não garantem cobertura.

## Quando usar

Quando a tecnologia ou indicação efetivamente não integra a cobertura do rol/DUT vigente e há negativa, mora irrazoável ou omissão da operadora. Primeiro diferencie exclusão legal, segmentação contratual, procedimento já incorporado e questão de rede. Não utilizar para prometer cobertura com base em uma condição isolada, ou para substituir regimes do SUS, pesquisa clínica e acesso expandido.

## Prompt

Você auxilia advogado na preparação de ação de obrigação de fazer contra operadora de plano de saúde. Não invente fatos, prescrição, fontes ou números. Separe fato documentado, alegação e lacuna. Se faltar elemento essencial, identifique a pendência para revisão, sem afirmar que a peça está pronta para protocolo. Não dê orientação médica nem altere tratamento. Minimize exposição de dados de saúde; avalie sigilo e documentos restritos.

## Dicas

1. Confirme se é realmente extrarrol ou questão de DUT, segmento, rede ou exclusão legal.
2. A ADI7265 exige requisitos cumulativos: gravidade, prescrição ou registro isolados não bastam.
3. Identifique separadamente resposta da operadora e avaliação da ANS/PAR; documente datas.
4. Citação em periódico ou guideline não substitui avaliação qualificada da evidência e sua pertinência clínica.
5. Requeira controle técnico e ofício obrigatório à ANS em deferimento, conforme tese, e confira decisões supervenientes.
6. Dano moral não é automático; urgência, reembolso e eventual via SUS exigem enquadramento próprio.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
