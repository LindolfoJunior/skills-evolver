---
name: "civel-reconhecimento-de-prescricao-intercorrente-na-execucao"
description: "Análise temporal e petição de prescrição intercorrente em execução civil, distinguindo CPC/1973, redação original do CPC/2015 e Lei14.195/2021, com cronologia, contraditório e regime de ônus próprio. Use quando: Quando os autos indicarem possível consumação de prescrição no curso de execução civil ou cumprimento de sentença. Não confundir mera antiguidade do processo, abandono processual e prescrição; execução fiscal exige disciplina própria."
---

# 100029 — Reconhecimento de Prescrição Intercorrente na Execução (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise temporal e petição de prescrição intercorrente em execução civil, distinguindo CPC/1973, redação original do CPC/2015 e Lei14.195/2021, com cronologia, contraditório e regime de ônus próprio.

## Quando usar

Quando os autos indicarem possível consumação de prescrição no curso de execução civil ou cumprimento de sentença. Não confundir mera antiguidade do processo, abandono processual e prescrição; execução fiscal exige disciplina própria.

## Prompt

Atue em processo civil, conferindo os autos antes de propor reconhecimento de prescrição intercorrente. Não invente datas, precedentes ou períodos. Sem certidão/andamentos suficientes, produza diligências necessárias, não declaração de prazo consumado.

1. TRIAGEM E REGIME TEMPORAL
Identifique título, pretensão, obrigado, prazo material e natureza civil ou fiscal. Súmula150/STF não impõe dez anos a toda sentença. Cheque exige marco da expiração do prazo de apresentação; nota promissória exige identificar obrigado e vencimento. Separe execução fiscal (LEFart40 e precedentes próprios), sem transplantar Temas566-571 ou1229 à execução civil.
Reconstrua fases sob CPC/1973, CPC/2015 original e a partir da vigência da Lei14.195/2021, em27/08/2021. Respeite atos e situações consolidados, sem aplicar retroativamente a nova contagem. IAC1/STJ, REsp1.604.412/SC, refere-se ao regime anterior e exige leitura de suas teses/âmbito; não o apresente como substituto da redação atual.

2. CRONOLOGIA DOCUMENTADA
Tabela: evento | data | documento | regime | efeito sobre prazo | fundamento.
Identifique ciência da primeira tentativa infrutífera de localização do devedor OU bens; suspensão/arquivamento e intimações; diligências e resultado efetivo; citação/intimação do devedor, constrições, acordos e causas legais de suspensão/interrupção; demora atribuível ao Judiciário; termo final e contraditório.

3. REGIME ATUAL DO ART.921
IncisoIII alcança não localização do executado ou bens penhoráveis. O §4º fixa como marco a ciência da primeira tentativa infrutífera e admite suspensão por uma única vez, pelo máximo de um ano do §1º. Não reiniciar um ano para cada pesquisa nem exigir abandono subjetivo do credor no regime novo.
Diligência infrutífera/requerimento isolado não equivale a interrupção. Verifique §4º-A: efetiva citação, intimação do devedor ou constrição de bens penhoráveis; prazo não corre durante formalidades necessárias nas condições legais, desde que o credor cumpra prazos legais/judiciais. Examinar utilidade e suficiência do resultado à luz do caso e precedentes, sem declarar todo bloqueio irrisório bastante.
Regimes anteriores exigem análise própria de suspensão e inércia, conforme precedentes pertinentes; a longevidade isolada não basta. O REsp2.166.788/RJ, julgado11/11/2025, distingue diligências infrutíferas sob regime atual e irretroatividade.
Não atribuir ao §1º uma exigência universal de intimação pessoal. Antes do reconhecimento, ouvir as partes em15dias (art.921§5º) e permitir demonstração de causas impeditivas/interruptivas. Examinar §6º sobre prejuízo e §7º para cumprimento do art.523, sem dispensar contraditório.

4. CÁLCULO E PEDIDOS
Demonstrar prazo da pretensão e cada intervalo com premissas explícitas. Não confundir interrupção da pretensão antes da execução com prescrição intercorrente; não somar indiscriminadamente causas do art.202CC.
Se consumada, requerer reconhecimento e extinção (art.924V), após contraditório, e levantamento das constrições cabíveis. Sob art.921§5º atualizado, extinção sem ônus às partes; não pedir honorários/custas automaticamente nem usar provocação da parte para contornar a regra. Conferir regime temporal da sucumbência conforme data da sentença/ato equivalente e jurisprudência (REsp2.025.303/DF), distinguindo regra de contagem e regra de ônus.
Se não consumada, explicar por que e indicar providência processual adequada, sem forçar tese favorável.

5. ENTREGA
Resumo de viabilidade, linha temporal, cálculo auditável, fontes oficiais com data e peça apenas com fundamentos efetivamente comprovados. Jurisprudência de2025/2026 deve ser conferida quanto a regime e fatos; não usar ementas descontextualizadas. Revisão profissional antes do protocolo.

## Dicas

• Não equipare pedido de pesquisa à efetiva localização/constrição; analise regime e resultado.
• Não use sentença=dez anos ou cheque=seis meses do vencimento como regras universais.
• Lei14.195/2021 não retroage sobre situações consolidadas; separar marcos.
• Regra atual de extinção sem ônus não muda só porque houve petição do executado.
• Ouvir ambas as partes e examinar causas comprovadas antes de concluir.
• Ausência de dados impede cálculo conclusivo; preserve documentos e limitações.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
