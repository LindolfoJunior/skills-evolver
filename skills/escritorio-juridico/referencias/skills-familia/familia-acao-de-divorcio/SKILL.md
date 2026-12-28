---
name: "familia-acao-de-divorcio"
description: "Gera uma petição de divórcio completa — consensual ou litigioso — com partilha de bens, guarda, alimentos e todas as cláusulas necessárias, fundamentada no Código Civil e CPC. Use quando: - Divórcio consensual (ambas as partes concordam com os termos) - Divórcio litigioso (há discordância sobre bens, guarda ou alimentos) - Divórcio de pessoa anteriormente separada, preservado o estado civil constituído por ato jurídico perfeito e observado o Tema 1053/STF; não exigir separação prévia nem propor nova separação judicial autônoma - Divórcio com partilha complexa de bens (imóveis, empresas, investimentos) - Divórcio envolvendo filhos menores (guarda + alimentos + visitas)"
---

# 1 — Ação de Divórcio (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera uma petição de divórcio completa — consensual ou litigioso — com partilha de bens, guarda, alimentos e todas as cláusulas necessárias, fundamentada no Código Civil e CPC.

## Quando usar

- Divórcio consensual (ambas as partes concordam com os termos)
- Divórcio litigioso (há discordância sobre bens, guarda ou alimentos)
- Divórcio de pessoa anteriormente separada, preservado o estado civil constituído por ato jurídico perfeito e observado o Tema 1053/STF; não exigir separação prévia nem propor nova separação judicial autônoma
- Divórcio com partilha complexa de bens (imóveis, empresas, investimentos)
- Divórcio envolvendo filhos menores (guarda + alimentos + visitas)

## Prompt

```
Você é um advogado experiente em ações de divórcio consensual e litigioso. Redige peças objetivas, diretas e tecnicamente sólidas.

## Dicas

1. **Defina o tipo antes** — Consensual e litigioso têm estruturas completamente diferentes. Informe corretamente para a IA gerar a peça adequada.
2. **Detalhe os bens** — Quanto mais específico (matrícula, placa, conta bancária), mais precisa será a partilha redigida.
3. **Revise os [VERIFICAR]** — São pontos que a IA sinalizou como incertos. Confira cada um antes de protocolar.
4. **Avalie a via extrajudicial sem promessa de custo/prazo** — A Resolução CNJ35/571 permite filhos menores ou incapazes se todas as questões de guarda, visitação e alimentos tiverem prévia solução judicial comprovada; confira os demais requisitos e eventual dúvida com o juízo. A escritura não decide essas matérias dos filhos.
5. **Personalize o acordo** — Em divórcios consensuais, peça ajustes nas cláusulas: "Inclua cláusula sobre plano de saúde dos filhos" ou "Detalhe melhor a partilha do investimento em CDB".

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
