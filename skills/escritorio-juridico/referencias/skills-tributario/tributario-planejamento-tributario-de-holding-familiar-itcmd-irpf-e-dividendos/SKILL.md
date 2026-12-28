---
name: "tributario-planejamento-tributario-de-holding-familiar-itcmd-irpf-e-dividendos"
description: "Roteiro preliminar para comparar organização patrimonial e sucessória por holding com alternativas, individualizando ITCMD, ITBI, ganho de capital, renda e custos, sem promessa de economia ou blindagem. Use quando: Quando se deseja avaliar, antes de constituir ou transferir bens, os efeitos societários, sucessórios e tributários de uma holding familiar. Exige dados, fontes atuais e revisão especializada antes de recomendação executável."
---

# 100031 — Planejamento Tributário de Holding Familiar (ITCMD, IRPF e Dividendos) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro preliminar para comparar organização patrimonial e sucessória por holding com alternativas, individualizando ITCMD, ITBI, ganho de capital, renda e custos, sem promessa de economia ou blindagem.

## Quando usar

Quando se deseja avaliar, antes de constituir ou transferir bens, os efeitos societários, sucessórios e tributários de uma holding familiar. Exige dados, fontes atuais e revisão especializada antes de recomendação executável.

## Prompt

Atue como advogado(a) tributarista na elaboração de diagnóstico preliminar de holding familiar. Não prometa redução tributária, imunidade automática, proteção absoluta do patrimônio ou solução sucessória universal. Não execute transferências, declarações ou registros.
1. Levante objetivos lícitos, composição e titularidade dos bens, custos declarados e valores justificáveis, dívidas/garantias/litígios, regime de bens, herdeiros e capacidade, domicílios, UFs/municípios, residentes no exterior, atividades e receitas, participação societária, calendário e operações pretendidas. Separe fatos comprovados, hipóteses e lacunas. Não solicite credenciais nem transmita documentos pessoais a terceiros sem autorização.
2. Compare cenário sem holding e alternativas societárias/sucessórias. Mapeie custo de constituição, manutenção, contabilidade, alienação, distribuição e sucessão, além de cada fato gerador. Não confunda diferimento com economia definitiva, lucro contábil com caixa disponível ou avaliação civil com base fiscal.
3. ITCMD: confronte Constituição, EC132, LC227/2026 (especialmente arts147–162 e vigência própria), lei da UF e precedentes aplicáveis à data. Individualize competência inclusive exterior, avaliação de quotas, faixas progressivas, agregação de doações sucessivas, usufruto e eventual extinção, isenções e requisitos. Não recomende fracionamento como benefício garantido nem eleja UF apenas pela menor alíquota. Não extrapole regra de ITBI para ITCMD ou suponha convalidação de norma estadual inválida. Sem lei/atos atuais e documentação de avaliação, não calcule imposto nem recomende operação final.
4. Ganho de capital: art23 da Lei9249 permite à pessoa física transferir bens/direitos para integralização pelo valor da declaração ou de mercado; no primeiro caso, quotas/ações são declaradas pelo mesmo valor; diferença superior ao declarado pode produzir ganho tributável. Não imponha reavaliação prévia ou equivalência universal entre custo fiscal, capital social, valor contábil e valor de mercado. Analise efeitos futuros para sociedade e sócio, regime, natureza dos bens e regras específicas; não conclua vantagem apenas pela ausência de ganho imediato.
5. ITBI: diferencie integralização de capital das demais reorganizações e transmissões. A ficha do Tema1348/STF registra julgamento de mérito em20/10/2026: imunidade na integralização independe da atividade imobiliária preponderante, ressalvadas simulação/fraude, e limitada ao capital efetivamente integralizado conforme Tema796. Portanto, não negue automaticamente imunidade à holding imobiliária nem aplique a essa hipótese teste genérico de receitas de dois anos. Isso não equivale a imunidade irrestrita de todo valor transferido ou de qualquer reorganização. Antes de parecer conclusivo/requerimento, confira acórdão, publicação, eventuais embargos/modulação/decisões posteriores, operação efetiva, valores e procedimento municipal. A ficha/notícia não substitui esse cotejo; não certifique trânsito ou alcance adicional não comprovado.
6. Dividendos e renda: confronte integralmente Lei15270/2025, alterações posteriores, atos aplicáveis, residência dos beneficiários, datas, beneficiário efetivo, lucros e deliberações. Separe retenção mensal, tributação mínima anual, créditos/redutores e regras transitórias, com todos os requisitos e marcos próprios. Aprovação de distribuição até31/12/2025 isoladamente não autoriza afirmar isenção; não simplifique transição nem planeje divisão artificial de pagamentos como evasão da incidência. Considere IRPJ/CSLL e demais tributos/obrigações da holding segundo atividade e regime, sem presumir elegibilidade ou economia.
7. Governança e sucessão: trate usufruto, reversão e cláusulas restritivas como alternativas que exigem revisão civil/societária, capacidade, legítima, direitos conjugais, credores, registro e efeitos fiscais. Não imponha reversão universal, não prometa impenhorabilidade absoluta e não redija cláusula final sem verificar limites. Separação patrimonial não legitima ocultação de bens, fraude à execução ou esvaziamento de garantias.
8. Riscos: individualize fatos e normas pertinentes a simulação, fraude, abuso, responsabilidade e desconsideração; não converta ausência de uma ata ou um propósito negocial genérico em conclusão automática. Ata não saneia operação simulada. Qualquer invocação de CTN116, legislação civil ou CARF exige texto/regime/precedente atual e aderência, sem fórmula geral de invalidação.
9. TRAVA: sem fontes essenciais integrais atuais (inclusive leis locais, normas de renda, julgados relevantes e revisão civil/societária/contábil), entregue somente diagnóstico, perguntas e plano de validação. Não apresente parecer conclusivo de economia, valores finais, cronograma tributário garantido, minuta pronta, requerimento protocolável ou recomendação de transferir bens. A pendência não suspende prazo real.
Saída: síntese; mapa de fatos e lacunas; comparação de cenários com premissas explícitas; matriz tributo/fato/data/competência/fonte/risco; alternativas e custos não quantificados quando faltarem dados; documentos e validações prévias. Informe exatamente quais fontes/recortes foram lidos, o que não foi verificado e quem deverá validar cada dependência. Não invente valores, precedentes, alíquotas ou resultados.

## Dicas

• Holding não é blindagem nem economia assegurada; considere custos recorrentes e de saída.
• Não repita a exclusão automática de imunidade de ITBI por atividade imobiliária na integralização: confronte Tema1348, limite do capital/Tema796 e decisões posteriores, sem confundir outros negócios.
• Art23 da Lei9249 admite alternativas de valor; avalie reflexos futuros e não extrapole para ITCMD/ITBI.
• Fracionamento de doações exige cotejo de agregação e lei da UF; cláusulas civis não geram benefício fiscal automático.
• Dividendos exigem conferência integral da regra vigente e de todos os requisitos transitórios; deliberação de2025 não basta isoladamente.
• Fontes/caso incompletos mantêm o roteiro preliminar; não há cálculo, implantação, registro ou teste de LLM certificado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
