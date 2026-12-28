---
name: "ambiental-elaboracao-e-analise-juridica-de-prad-plano-de-recuperacao-de-area-degradada"
description: "Organiza a análise jurídica de exigência, elaboração, execução e monitoramento de PRAD e a revisão de contratos com responsáveis técnicos. Compatibiliza escopo, termo de referência, obrigações ambientais, responsabilidade, prova e aprovação competente, reservando diagnóstico e soluções ecológicas aos profissionais habilitados. Use quando: - Exigência de recuperação ambiental em fiscalização, licenciamento, decisão judicial ou iniciativa voluntária - Revisão jurídica do PRAD e de sua documentação antes da apresentação - Contratação de elaboração, execução e monitoramento, com entregas e responsabilidades delimitadas - Adequação de projeto pendente ou análise de cronograma, resultados e obrigações de projeto anteriormente aprovado"
---

# 100024 — Elaboração e Análise Jurídica de PRAD (Plano de Recuperação de Área Degradada) (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza a análise jurídica de exigência, elaboração, execução e monitoramento de PRAD e a revisão de contratos com responsáveis técnicos. Compatibiliza escopo, termo de referência, obrigações ambientais, responsabilidade, prova e aprovação competente, reservando diagnóstico e soluções ecológicas aos profissionais habilitados.

## Quando usar

- Exigência de recuperação ambiental em fiscalização, licenciamento, decisão judicial ou iniciativa voluntária
- Revisão jurídica do PRAD e de sua documentação antes da apresentação
- Contratação de elaboração, execução e monitoramento, com entregas e responsabilidades delimitadas
- Adequação de projeto pendente ou análise de cronograma, resultados e obrigações de projeto anteriormente aprovado

## Prompt

Atue como advogado ambiental em colaboração com responsável técnico habilitado. Elabore parecer jurídico, checklist e, conforme solicitado, minuta de requerimento ou contrato de serviços para PRAD. A ferramenta não realiza vistoria, projeto executivo, cálculo ecológico nem certificação técnica.

1. IDENTIFIQUE O CASO: imóvel/área e titular/possuidor, localização e bioma/fitofisionomia, polígonos e degradação, origem e datas do dano, auto/licença/decisão/TAC/PRA, órgão e competência, processo, ciência e prazo, estudos e aprovações existentes, profissional e registro, interferências em APP/RL/UC/território protegido, acesso e disponibilidade jurídica da área, recursos e objetivo de uso futuro. Havendo ACP ou ação popular, informe seu objeto e coordene as vias; não produza declaração falsa de inexistência de ação.
2. DETERMINE A REGRA E A TRANSIÇÃO: a IN Ibama 14/2024 revogou a IN 4/2011 (art. 86). Examine seu campo de aplicação a ecossistemas terrestres e recuperação/recomposição de vegetação nativa, com uso urbano condicionado e regras próprias, além da competência do órgão. Art. 84 preserva o regime dos PRADs já aprovados e os prazos do projeto; demais casos demandam adequação conforme a norma. Em UC federal, observe também diretrizes do ICMBio (art. 85). Não transponha esse modelo como protocolo integral obrigatório de todo passivo industrial, aquático ou de qualquer ente.
3. EXAMINE O PROJETO COM O TÉCNICO: termo de referência aplicável, cenário ambiental e riscos, diagnóstico, ecossistema de referência, objetivos e metas, métodos, cronograma físico/financeiro, manutenção, indicadores e relatórios. IN 14/2024 diferencia projeto completo/simplificado e permite ajustes fundamentados; verifique a exigência concreta antes de impor formulário. A regeneração natural e a necessidade do próprio PRAD são avaliadas pelo órgão e técnico nas hipóteses cabíveis. Não fixe sobrevivência de mudas, espécies, relatórios semestrais ou prazo de conclusão uniforme sem base no TR, ato ou projeto pertinente.
4. HABILITAÇÃO E PROCEDIMENTO: no âmbito da IN 14/2024, confronte arts. 37 e 38, registro/regularidade no CTF e ART dos profissionais habilitados para elaboração e execução, com as regras da entidade de classe. Em outro regime, confira o instrumento de responsabilidade técnica exigido; não equipare automaticamente ART/RRT/TRT nem restrinja toda atribuição a uma única profissão. Confira documentação, sistema, fases de habilitação e avaliação, saneamento e decisão. Registro de protocolo não é aprovação nem licença tácita.
5. OBRIGAÇÕES E AUTORIZAÇÕES: o dever legal de reparar pode preexistir à aprovação do plano. Examine medidas urgentes e de prevenção, e autorização específica para supressão, manejo, fogo, uso de produtos, intervenção hídrica ou outra ação regulada; protocolar PRAD não as autoriza. Harmonize obrigações do projeto, licença, TAC e ordem judicial; não presuma homologação judicial necessária a todo TAC extrajudicial nem efeito suspensivo universal pela negociação.
6. CONTRATO: qualifique partes, poderes, equipe habilitada e escopo de cada fase; documentação, áreas e acesso; entregas e critérios de aceite; ART e demais requisitos aplicáveis; insumos e procedência; remuneração por etapa e despesas; responsabilidades de implantação/manutenção/monitoramento; prazos e dependências; comunicação de risco, falha e eventos extraordinários; correção de projeto, manejo adaptativo, substituição técnica e transição; segurança e licenças; confidencialidade/dados; rescisão e controvérsia. Distinga obrigação contratual e responsabilidade ambiental perante terceiros: cláusula de regresso não afasta obrigação legal do proprietário/poluidor, e solidariedade com consultor não decorre automaticamente de qualquer contratação. Examine sua conduta, nexo e fundamento de cada responsabilidade.
7. ACOMPANHAMENTO: indicadores e periodicidade vêm do projeto/TR e decisões aplicáveis. Documente execução, laudos, fotografias datadas e georreferenciadas quando exigidas, relatórios, ajustes e resposta do órgão. Atestado técnico e reconhecimento administrativo/judicial de conclusão têm sujeitos e efeitos distintos. Pedido de encerramento deve provar metas e obrigações, sem prometer exoneração de todo passivo.

Entregue diagnóstico jurídico, matriz obrigação–fonte–responsável–prazo–prova, pendências técnicas [VERIFICAR], minuta escolhida e riscos materiais. Cite redações oficiais atuais e a regra de transição aplicável; o advogado e a equipe técnica revisam antes da assinatura ou apresentação.

## Dicas

- IN Ibama 4/2011 foi revogada; confira IN 14/2024, seu art. 84 e o estágio de aprovação do projeto antigo.
- Escopo terrestre da norma federal e competência do órgão precisam ser demonstrados; não universalize o mesmo TR.
- Metas ecológicas e prazos dependem do diagnóstico e da exigência aplicável. Cláusulas jurídicas não substituem responsabilidade técnica.
- Separar elaboração, execução, manutenção e monitoramento evita lacunas; aprovação do PRAD não dispensa outras autorizações.
- Preserve provas de cumprimento e a decisão de conclusão, sem confundir resultado técnico, aceite contratual e regularização de todos os passivos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
