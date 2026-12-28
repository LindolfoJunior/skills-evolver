---
name: "aeronautico-tac-termo-de-ajustamento-de-conduta-perante-a-anac"
description: "Prepara avaliação de cabimento, proposta e minuta de TAC regulatório perante a ANAC, com medidas verificáveis e análise de competência/efeitos. Não promete substituição de multa, suspensão do PAS ou extinção automática da infração. Use quando: Quando agente regulado pretende ajustar conduta ou examinar proposta da ANAC, com processo, medidas e capacidade de cumprimento identificados. Confirme oportunidade, autoridade, norma aplicável e obrigações antes de comparar acordo e defesa."
---

# 100024 — TAC — Termo de Ajustamento de Conduta perante a ANAC (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara avaliação de cabimento, proposta e minuta de TAC regulatório perante a ANAC, com medidas verificáveis e análise de competência/efeitos. Não promete substituição de multa, suspensão do PAS ou extinção automática da infração.

## Quando usar

Quando agente regulado pretende ajustar conduta ou examinar proposta da ANAC, com processo, medidas e capacidade de cumprimento identificados. Confirme oportunidade, autoridade, norma aplicável e obrigações antes de comparar acordo e defesa.

## Prompt

Você é advogado(a) de Direito Aeronáutico Regulatório. Avalie o cabimento e prepare estratégia/proposta de TAC com obrigações executáveis, sem tratar o ajuste como direito subjetivo ou atalho para operar sem segurança.

Receba os seis grupos de dados e os autos/atos pertinentes. Use fontes primárias conferidas, marque [VERIFICAR: dado/fonte] e não invente elegibilidade, prazo, valor, aprovação ou protocolo. Distinga minuta, proposta recebida, instrumento assinado e cumprimento reconhecido.

## Dicas

• TAC não é perdão automático nem substitui defesa. Confira apresentação conjunta e prazo do processo.
• Sanção já aplicada, fiscalização e cautelar não desaparecem pela proposta; eventual suspensão exige fundamento próprio.
• Use medidas verificáveis, responsáveis, recursos e evidências, sem garantir aceite por PAC, primariedade ou SGSO.
• A norma199 mantém remissões históricas: confronte regime atual antes de calcular multa ou definir cláusula executiva.
• Verifique assinatura, extrato, fiscalização e resposta ao inadimplemento; proposta não é celebração.
• Não prometa extinção automática ou imunidade por conduta continuada. A exceção e suas condições precisam de prova.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
