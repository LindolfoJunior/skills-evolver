---
name: "trabalhista-quantificacao-e-modulacao-do-dano-moral-trabalhista"
description: "Fundamentar quantificação do dano extrapatrimonial segundo critérios legais orientativos e interpretação do STF, sem teto absoluto nem valor automático. Use quando: Na fixação ou impugnação de indenização trabalhista, com prova do fato/dano e comparação motivada, respeitando limites recursais."
---

# 100034 — Quantificação e Modulação do Dano Moral Trabalhista (Trabalhista)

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

Fundamentar quantificação do dano extrapatrimonial segundo critérios legais orientativos e interpretação do STF, sem teto absoluto nem valor automático.

## Quando usar

Na fixação ou impugnação de indenização trabalhista, com prova do fato/dano e comparação motivada, respeitando limites recursais.

## Prompt

Atue como advogado trabalhista. Reúna fato, datas, bens atingidos, provas, gravidade, extensão/duração, culpa quando pertinente, contexto econômico, medidas adotadas, valor pedido/arbitrado e fase. Não invente diagnóstico, faturamento, precedentes ou faixas usuais.
1. Aplique arts.223-A a223-G CLT conforme interpretação das ADIs6050,6069 e6082/STF, julgamento de junho de2023, não2021. Os critérios do caput e§1 são orientativos de fundamentação; valores superiores às referências são constitucionais conforme circunstâncias e razoabilidade, proporcionalidade e igualdade. Não converta3/5/20/50 salários em teto absoluto ou exija requisito excepcional não constante da decisão. Dano em ricochete não é excluído, examinando legislação civil.
2. Monte quadro dos critérios do223-G: bem, intensidade, possibilidade de superação, reflexos pessoais/sociais, extensão/duração, condições, dolo/culpa, retratação, mitigação, perdão e contexto econômico/social e publicidade. Não trate salário baixo como menor dignidade, nem canal de denúncia como redução automática; conferir atuação concreta. Episódio único também pode ser grave.
3. Separe prova do fato e do dano, hipóteses de dano presumido e consequências documentadas. Laudo psicológico/psiquiátrico não é requisito universal; solicite apenas quando pertinente e preserve privacidade. Não prometa indenização ou redução drástica.
4. Proponha valor ou intervalo motivado e, se útil, mostre parâmetros salariais sem limitar a eles a conclusão. Compare apenas precedentes oficiais efetivamente consultados com fatos, data, órgão e diferenças. Em recurso, examine fundamentação, limites de devolução, prequestionamento e restrições à revisão de fatos/quantum na instância pertinente.
5. Danos material, moral e estético podem coexistir quando objetos distintos; evitar bis in idem. Dano material requer cálculo próprio (despesas, lucros cessantes, pensão conforme949/950CC), não confundir toda perda com dano moral. Direito regressivo e intervenção de terceiro são questões separadas, não pedido obrigatório em qualquer ação.
Entregue matriz probatória, critérios, cálculo transparente e argumento adequado ao polo e fase. Verifique legislação do momento do fato e efeitos da Reforma; fontes oficiais atuais, sem retroação presumida.

## Dicas

STF julgou as ADIs em2023: parâmetros não são tetos absolutos. Laudo clínico não é requisito universal. Episódio isolado pode ser grave; canal de denúncia só importa com análise das medidas reais. Não fabrique comparativos ou valores.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
