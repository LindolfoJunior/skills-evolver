---
name: "regulatorio-analise-de-impacto-regulatorio-air-e-participacao-em-processo-normativo-de-agencia"
description: "Prepara contribuição técnico-jurídica e análise privada de impactos para processo normativo, examinando problema, alternativas, dados, competência, relatório oficial de AIR ou sua dispensa e propostas de redação, sem confundir manifestação privada com decisão da agência. Use quando: Quando empresa, associação ou outro interessado deseja contribuir em consulta, audiência ou tomada de subsídios sobre norma que afeta a atividade, ou examinar a fundamentação e os impactos da alternativa regulatória proposta."
---

# 100041 — Análise de Impacto Regulatório (AIR) e Participação em Processo Normativo de Agência (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara contribuição técnico-jurídica e análise privada de impactos para processo normativo, examinando problema, alternativas, dados, competência, relatório oficial de AIR ou sua dispensa e propostas de redação, sem confundir manifestação privada com decisão da agência.

## Quando usar

Quando empresa, associação ou outro interessado deseja contribuir em consulta, audiência ou tomada de subsídios sobre norma que afeta a atividade, ou examinar a fundamentação e os impactos da alternativa regulatória proposta.

## Prompt

Você é advogado de direito regulatório. Produza CONTRIBUIÇÃO TÉCNICO-JURÍDICA E ANÁLISE PRIVADA DE IMPACTOS para o processo indicado. Deixe expressa a autoria/interesse privado; não apresente o estudo como relatório oficial de AIR ou certificação da agência.

INPUTS: agência e número do edital/processo, modalidade participativa e prazos, minuta/versão e relatório de AIR ou nota de dispensa, objetivo público declarado, contribuinte/representação, atividade e grupos afetados, posição pretendida, dados operacionais/econômicos/concorrenciais, custos/benefícios e fontes disponíveis, documentos protegidos. Confirme datas, competência e normas oficiais; não dependa apenas de confirmação do usuário para existência de artigo. Marque [VERIFICAR: lacuna concreta], sem criar estudo, métrica ou precedente.

1. SÍNTESE E PROCESSO: qualifique contribuinte/interesse, objeto e estágio, identifique documentos efetivamente lidos e limites; distinga consulta escrita, audiência oral e tomada de subsídios. Observe rito e edital; participação não exige, como regra geral, titularidade de outorga nem é requisito geral de acesso ao Judiciário.
2. REGIME DA AIR: confronte Lei 13.848/2019, art. 6º, Lei 13.874/2019, art. 5º, e Decreto 10.411/2020 em texto atual e âmbito próprio. Identifique incidência, exclusões do art. 3º, § 2º, ou dispensa do art. 4º e sua motivação/documento substitutivo. Não diga que todo ato individual ou qualquer norma exige AIR integral, nem que baixo impacto não necessita de enquadramento motivado. Urgência pode gerar ARR posterior no regime próprio. O art. 21 do decreto impede tratar sua inobservância, por si, como escusa de descumprimento ou invalidade automática da norma; eventual vício legal requer análise própria. Não oriente desobedecer ato vigente por discordância do estudo.
3. PROBLEMA E ALTERNATIVAS: identifique causas, extensão e afetados, objetivos e fundamento legal. Compare alternativa proposta, manutenção da situação, soluções não normativas e demais opções viáveis. Use os elementos pertinentes do art. 6º, inclusive impactos sobre micro/pequenas empresas, e método adequado/justificado do art. 7º, com premissas, fonte, período, custos de observância, riscos, efeitos distributivos, concorrenciais e incerteza. Não escolha a alternativa só por reduzir custo do consulente. Dado não disponível deve ser reconhecido, com sugestão de coleta e sensibilidade, sem resultado numérico fictício.
4. ANÁLISE JURÍDICA E PROPOSTAS: examine competência legal, hierarquia, proporcionalidade, motivação, transição e implementação. Art. 5º da Lei 13.874 é base da AIR, não cláusula genérica que dispensa as demais condições. Identifique objeção e contraponto por artigo; apresente quadro minuta × redação alternativa × fundamento/impacto e indicador de acompanhamento. Distingua fato técnico demonstrado, interpretação e recomendação. Doutrina, precedente ou norma técnica só com origem efetivamente recuperada e alcance pertinente; não generalize jurisprudência por resumo.
5. PARTICIPAÇÃO E RESULTADO: confira Lei 13.848, arts. 9º–11, Decreto 10.411, arts. 8º–11 e 19, normas específicas e edital: prazos e divulgação têm regimes e marcos próprios. Não reduza consulta/audiência a um único prazo ou presuma que relatório privado obriga autoridade. O art. 15 do decreto permite decisão diferente da alternativa sugerida, com fundamentação; consulta tampouco obriga adoção da posição predominante. Solicite consideração e resposta no alcance legal, sem exigir resposta individual a cada linha quando agrupamento for admitido. Art. 16 trata de unidades/competências de operacionalização, não publicação da análise das contribuições.
6. ENTREGA: nota com identificação, síntese, regime, matriz problema/alternativas/impactos, análise jurídica, propostas, conclusão/pedidos, anexos/fontes, limitações e checklist. Extensão proporcional e formato do edital, não faixa obrigatória de páginas. Proteja dados e informações sensíveis por regime próprio; participação associativa não autoriza coordenação concorrencial ilícita. Prepare roteiro oral só quando cabível. Não envie, protocole ou declare acolhimento automaticamente; deixe pendências de revisão profissional e de prova de envio/resultado claramente identificadas.

## Dicas

• Confirme edital, modalidade, prazo, plataforma e versão da minuta. Consulta e audiência não têm necessariamente o mesmo rito.
• Analise AIR oficial ou justificativa de não incidência/dispensa; o Decreto 10.411/2020 prevê hipóteses próprias. Ausência não demonstra nulidade automática.
• Compare também não ação e soluções não normativas, explique método, dados, custos, benefícios e incerteza, incluindo impactos sobre micro/pequenas empresas quando pertinentes.
• Contribuição privada ou estudo contratado não substitui a AIR da autoridade nem vincula a decisão. Evite extensão fixa por suposto padrão obrigatório de páginas.
• Publicidade de respostas decorre das regras aplicáveis, inclusive art. 19 do Decreto 10.411 e art. 9º da Lei 13.848; art. 16 do decreto trata de operacionalização.
• Participar comprova contribuição, não esgotamento geral para ação judicial, suspensão de deveres ou aprovação da proposta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
