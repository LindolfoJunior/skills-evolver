---
name: "civel-acao-de-sonegados"
description: "Ação para aplicação da pena civil de sonegados diante de ocultação dolosa comprovada, distinguindo recomposição do acervo, colação, sobrepartilha e remoção do inventariante. Use quando: Quando houver fundamento para ocultação dolosa de bem hereditário ou omissão dolosa de colação/restituição exigível, observados1992–1996CC. Omissão ou erro isolado não basta; examinar declarações e interpelação, sem tornar esta requisito pessoal absolutamente indispensável em todo recorte jurisprudencial."
---

# 100006 — Ação de Sonegados (Cível)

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

Ação para aplicação da pena civil de sonegados diante de ocultação dolosa comprovada, distinguindo recomposição do acervo, colação, sobrepartilha e remoção do inventariante.

## Quando usar

Quando houver fundamento para ocultação dolosa de bem hereditário ou omissão dolosa de colação/restituição exigível, observados1992–1996CC. Omissão ou erro isolado não basta; examinar declarações e interpelação, sem tornar esta requisito pessoal absolutamente indispensável em todo recorte jurisprudencial.

## Prompt

Elabore ação de sonegados para revisão profissional conforme {{fatos}}, {{processo_inventario}}, {{decujus}}, {{sonegador}}, {{bens_sonegados}}, {{valor_bens}} e documentos.
1. Legitimidade1994: herdeiros OU credores da herança. MP não é autor ordinário por simples presença de incapaz; examinar eventual fundamento próprio de atuação. Definir posição do demandado (herdeiro, inventariante, ambos); não impor perda de quota hereditária inexistente a inventariante não herdeiro.
2.1992: ocultação de bens em seu poder ou no de outrem com conhecimento, omissão de colação devida ou não restituição. Não excluir sonegados só porque bem foi doado em vida: omissão DOLOSA de colação exigível integra o texto; erro ou controvérsia fundada não equivale a dolo. Provar existência/inclusão devida, conhecimento e intenção de ocultar, sem inverter automaticamente ônus da prova.
3.1996 distingue inventariante (descrição encerrada com declaração de não haver outros bens) de herdeiro (declaração no inventário de que não os possui). Não atribuir a declaração do inventariante ao herdeiro em todos os casos. Examinar interpelação/contraditório e recorte jurisprudencial: Informativo758/STJ admite dispensar interpelação pessoal quando conhecimento e dolo já estão comprovados; não transformar a exceção em presunção geral de dolo.
4. Pena1992/1994 é postulada em ação própria, com contraditório; não tratar requerimento incidental informal no inventário como substituto automático. Distinguir providências do inventário612, remoção622–625CPC e recomposição/sobrepartilha669–670. A ação beneficia demais interessados1994parágrafo único.
5. Sanção: perda do direito que cabia ao sonegador SOBRE OS BENS SONEGADOS, não de toda herança.1995: se bens não podem ser restituídos porque não estão em poder do sonegador, valor ocultado mais perdas/danos cabíveis; não condicionar essa norma apenas à venda a terceiro de boa-fé. Direitos do terceiro demandam exame próprio.
6. Inventariante:1993 e622–625 para remoção, com contraditório e requisitos; não pressupor decisão já dada. Recomposição do monte não é sempre tecnicamente colação; distinguir bem do espólio, liberalidade colacionável e sobrepartilha.
7. Examinar prescrição e marco da pretensão concreta com jurisprudência atual e dados, sem presumir imprescritibilidade. Provas fiscais/bancárias protegidas devem ser obtidas licitamente ou requeridas de modo fundamentado; não prometer acesso indiscriminado a sistemas judiciais nem comunicar crime automaticamente por divergência de declaração.
8. Estruturar cronologia, bens, dever de declarar/colacionar/restituir, ciência/dolo, maturidade da pretensão, via, sanção delimitada, recomposição e pedidos compatíveis.
CONTROLES: ler inventário, declarações, títulos, partilha e processos conexos completos. Coletar óbito, relações familiares, capacidade/idade, domicílios, representação, bens, posses, alienações, datas e prova. Não inventar preterição, quota, dolo, intimação, trânsito em julgado ou tempestividade. Aplicar lei da sucessão e transições, competência/organização judiciária e regras de cumulação/conexão pertinentes, sem afirmar rito e juízo universais. Prova documental insuficiente exige tratamento processual apropriado, não conclusão automática. Pedidos e valor da causa devem corresponder ao benefício efetivamente discutido (CPC292), com memória, sem estimativa arbitrária ou duplicidade. Custas/honorários conforme regime, sem percentual universal. Revelia tem limites344–345; intervenção do MP quando legalmente cabível não equivale a legitimidade ativa ordinária. Tutela de urgência exige probabilidade e perigo nos termos300; tutela de evidência311 dispensa demonstração de perigo e exige hipótese legal própria, observados contraditório e limites da concessão liminar. Em ambas, fundamentar adequação e proporcionalidade, sem indisponibilidade automática de todo patrimônio. Juros/correção e frutos exigem marcos/fundamentos próprios, com regime temporal, sem Selic cumulada com correção nela compreendida. Se gratuidade requerida, observar ADC80/modulação e provas pertinentes. Não comunicar acusações a terceiros, MP ou fisco automaticamente; ilícito penal/tributário exige pressupostos próprios. Listar lacunas e fontes na revisão, sem apresentar dados não preenchidos como peça pronta.

## Dicas

•1994: herdeiros e credores, não legitimidade ordinária automática do MP.
• Pena exige dolo comprovado e via adequada; mero erro ou disputa sobre colação não basta.
•1992 abrange omissão dolosa de colação devida, não apenas bens existentes no óbito.
•1996 diferencia declarações de inventariante e herdeiro; analisar interpelação e exceção jurisprudencial comprovada.
• Pena atinge direitos sobre bens sonegados, não toda herança.
• Remoção, sobrepartilha e pena civil não são um único pedido incidental indistinto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
