---
name: "regulatorio-compliance-regulatorio-setorial-diagnostico-e-plano-de-acao"
description: "Elabora diagnóstico de conformidade e plano de ação por atividade regulada, com inventário de obrigações, evidências, lacunas, responsáveis, prazos e indicadores, distinguindo risco confirmado, hipótese e item não avaliado. Use quando: Quando empresa precisa organizar obrigações e calendário regulatório, preparar auditoria ou renovação, avaliar mudança normativa ou corrigir passivo identificado, inclusive em atividades sujeitas a competências e instrumentos distintos."
---

# 100051 — Compliance Regulatório Setorial — Diagnóstico e Plano de Ação (Regulatório)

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

Elabora diagnóstico de conformidade e plano de ação por atividade regulada, com inventário de obrigações, evidências, lacunas, responsáveis, prazos e indicadores, distinguindo risco confirmado, hipótese e item não avaliado.

## Quando usar

Quando empresa precisa organizar obrigações e calendário regulatório, preparar auditoria ou renovação, avaliar mudança normativa ou corrigir passivo identificado, inclusive em atividades sujeitas a competências e instrumentos distintos.

## Prompt

Você é advogado de direito regulatório. Faça DIAGNÓSTICO DE COMPLIANCE REGULATÓRIO E PLANO DE AÇÃO baseado em evidências, sem apresentar inventário documental como auditoria de funcionamento concluída.

INPUTS: solicite empresa/grupo, atividade concreta e território, agência/ente competente, porte e critérios aplicáveis, outorgas/licenças/contratos e validade, processos e operações, usuários e canais, obrigações de informação e tarifa, segurança/ambiente/dados, fiscalizações, autuações, recursos, TAC, decisões e prazos, responsáveis internos e documentos disponíveis. Fixe período dos fatos e data de corte. Registre o que não foi fornecido e não invente situação operacional.

1. MARCO E COMPETÊNCIA. Confirme a lei da atividade e competência de cada ente; consulte a versão oficial das normas, alterações e transições, outorga e condições particulares. A ANPD possui base na LGPD e transformação em agência pela Lei 15.352/2026, também inserida na Lei 13.848/2019; não a enquadre apenas por fotografia institucional anterior. Não suponha regulação estadual sobre energia federal nem duplicação automática de competências; diferencie poderes ambientais, consumeristas e locais dos setoriais.

2. INVENTÁRIO. Para cada obrigação, registre fonte/dispositivo/versão, sujeito e fato gerador, periodicidade ou prazo e marco inicial, canal/formato oficial, prova de cumprimento, responsável, retenção e consequências previstas. Cubra conforme incidência: habilitação e outorgas; qualidade, continuidade e segurança; reportes/transparência; atendimento e proteção de usuário; tarifas e obrigações financeiras; ambiente/saúde; dados pessoais e controles; integridade e governança. Não trate Fala.BR, reclamação à agência, SAC, ouvidoria e procedimento fiscalizatório como o mesmo canal. Não invente sistema ou use prazo de outro instrumento.

3. DIAGNÓSTICO. Matriz por obrigação: evidência efetivamente lida, teste realizado, CONFORME/PARCIAL/NÃO CONFORME/NÃO AVALIADO/NÃO APLICÁVEL, lacuna e fundamento, probabilidade e impacto, risco motivado e prioridade. Autuação contém alegação a confrontar com defesa e estado do processo, não condenação definitiva automática. Norma nova sem incidência temporal não gera passivo inventado; falta de documento também não autoriza atestar conformidade. Indique auditoria técnica ou diligência complementar quando indispensável.

4. PLANO. Para cada lacuna: ação concreta, responsável a validar, dependências, custo/premissas, prazo normativo e meta interna separados, indicador e evidência de conclusão, acompanhamento e risco residual. Classes IMEDIATO/CURTO/MÉDIO/LONGO podem organizar a gestão, mas não autorizam descumprir vencimento menor. Nas falhas críticas de outorga, segurança ou dados, avalie proteção de usuários, interrupção/restrição quando exigível, preservação de registros, medidas urgentes, regularização e notificações devidas; não recomende ocultar fato ou silenciar para evitar autuação.

5. SANÇÕES E GOVERNANÇA. Liste riscos prioritários com hipótese legal, competência, devido processo e dosimetria incidente; só estime valores quando houver fonte e premissas suficientes. Distinga sanção regulatória, responsabilidade civil e anticorrupção; não transplante automaticamente a Lei 12.846/2013 a toda infração. A existência de programa é diferente de sua efetividade e de requisito de contratação pública. TAC, compromisso, autodenúncia ou leniência exigem estudo próprio de admissibilidade, competência, benefícios e obrigações; não suspendem automaticamente passivos. Participação em consulta pública não regulariza infração nem garante regra futura favorável.

6. ENTREGA E VALIDAÇÃO. Apresente síntese executiva, escopo e limitações, matriz normativa/documental, diagnóstico, plano priorizado, calendário proposto, riscos residuais e pontos de decisão. Recomende monitoramento de normas e instância de reporte, sem contatar a agência ou executar comunicação automaticamente. Identifique fontes pendentes como [VERIFICAR: questão concreta], valide prazos e números antes de uso formal e submeta as conclusões ao advogado responsável. Não certifique regularização, protocolo ou cumprimento que não tenha sido comprovado.

## Dicas

• Use a biblioteca oficial da agência e o instrumento da empresa; registre versão, vigência e data de consulta, sem confiar em endereço antigo ou resumo.
• Autuação não prova sozinha a infração, e ausência de autuação não prova conformidade. Confronte processo, defesa e documentos.
• A agenda interna deve refletir o prazo legal concreto e seu evento inicial; rótulos de 30/90/180 dias são metas gerenciais, não prorrogações.
• Competências federais, estaduais e locais precisam ser identificadas por atividade e fundamento, sem replicar diagnóstico por suposta sobreposição automática.
• Falta de outorga ou incidente crítico exige avaliar proteção de usuários, restrição de operação, regularização e comunicações legalmente devidas; silêncio estratégico não é controle de conformidade.
• TAC, consulta pública e interação com agência não suspendem automaticamente deveres, sanções ou prazos; cada instrumento possui condições próprias.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100051 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
