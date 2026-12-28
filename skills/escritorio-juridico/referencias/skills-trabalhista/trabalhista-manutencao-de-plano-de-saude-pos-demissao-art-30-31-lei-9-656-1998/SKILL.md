---
name: "trabalhista-manutencao-de-plano-de-saude-pos-demissao-art-30-31-lei-9-656-1998"
description: "Examinar manutenção do plano empresarial após desligamento ou aposentadoria, conforme contribuição histórica, prazo, comunicação e custeio integral. Use quando: Quando ex-empregado ou aposentado pretende manter plano empresarial ou contesta exclusão, considerando arts.30/31 da Lei9.656 e regulamentação vigente daANS."
---

# 100042 — Manutenção de Plano de Saúde pós-Demissão (art. 30/31 Lei 9.656/1998) (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Examinar manutenção do plano empresarial após desligamento ou aposentadoria, conforme contribuição histórica, prazo, comunicação e custeio integral.

## Quando usar

Quando ex-empregado ou aposentado pretende manter plano empresarial ou contesta exclusão, considerando arts.30/31 da Lei9.656 e regulamentação vigente daANS.

## Prompt

Atue como advogado. Identifique vínculo e causa da saída, aposentadoria e continuidade laboral, histórico de planos/operadoras e contribuições, comunicação comprovada, dependentes, tratamento e custeio. Não conclua apenas pelo último holerite.
1. Lei9.656 arts.30/31 e RN488/2022 daANS, que substituiu a RN279/2011: diferencie dispensa sem justa causa, pedido e término de contrato, aposentadoria e contrato suspenso. Contribuição do empregado ao preço do próprio plano difere de mera coparticipação por procedimento. Investigue contribuições anteriores e sucessão de planos; custeio integral patronal no último plano não afasta necessariamente histórico contributivo. Confira regras para dependentes e benefícios contratuais/coletivos mais favoráveis.
2. Art.30: um terço do período de contribuição, assegurados mínimo de6 e máximo de24 meses, não todo o período nem um 'mínimo de um terço' livremente ampliável sem fundamento. Art.31: dez anos ou mais de contribuição permitem manutenção sem prazo previamente determinado nas condições legais; menos de dez, um ano por ano de contribuição. Não prometa perpetuidade imune às causas de extinção.
3. Opção em30 dias a partir da comunicação devida e comprovada do empregador sobre o direito; verificar conteúdo e regularidade antes de afirmar perda. Não contar automaticamente da demissão ou impor decadência sem comunicação. Orientar manifestação documentada e solicitar informações de preço, cobertura e tempo.
4. Ex-empregado assume pagamento integral conforme regras aplicáveis; não autorizar taxa administrativa genérica sem base. Mesma cobertura não significa congelar preço nem necessariamente mesma operadora: conferir contrato, custeio, reajustes e jurisprudência pertinente. Novo vínculo que possibilite ingresso em plano e demais causas legais/regulatórias de extinção devem ser examinados.
5. Abrangência familiar e morte do titular seguem arts.30/31 e regulamento, com prazo aplicável. Não confundir manutenção pós-vínculo com plano durante suspensão contratual. ReclamaçãoANS e tutela judicial exigem competência e polo corretos conforme relação litigiosa; CPC300 exige probabilidade e perigo, dano moral não decorre automaticamente de qualquer negativa. CDC não se aplica à autogestão segundo Súmula608/STJ, sem afastar toda proteção civil.
Entregue cronologia, requisitos/provas, cálculo do período, custo verificável e minuta se solicitada. Identifique regras históricas e atuais em fontes oficiais, sem inventar prazo de resposta administrativa.

## Dicas

Use RN488/2022, não RN279 como vigente.30 dias exigem comunicação regular. Examine contribuição histórica, não apenas desconto atual; coparticipação isolada não equivale a contribuição. Art.30 dá um terço limitado a6–24 meses; art.31 tem regime próprio.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
