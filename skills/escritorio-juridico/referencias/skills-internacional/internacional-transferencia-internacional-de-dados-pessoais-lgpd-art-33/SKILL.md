---
name: "internacional-transferencia-internacional-de-dados-pessoais-lgpd-art-33"
description: "Analisa fluxos internacionais de dados e prepara o instrumento ou a documentação adequados ao mecanismo aplicável: adequação, cláusulas-padrão, cláusulas específicas, normas corporativas ou outra hipótese legal. Separa base do tratamento e mecanismo da transferência, preserva o texto obrigatório da ANPD e confere o regime europeu quando pertinente. Use quando: Na contratação de nuvem, suporte, processamento ou compartilhamento com outro agente no exterior, inclusive acessos remotos e transferências posteriores, após qualificar o fluxo. Também para revisar contratos antigos, fluxos Brasil–UE/EEE, instrumentos entre operadores e governança de grupo. A aplicação da LGPD não depende de o titular ser brasileiro; coleta direta por agente estrangeiro exige análise própria."
---

# 100049 — Transferência Internacional de Dados Pessoais (LGPD — art. 33) (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa fluxos internacionais de dados e prepara o instrumento ou a documentação adequados ao mecanismo aplicável: adequação, cláusulas-padrão, cláusulas específicas, normas corporativas ou outra hipótese legal. Separa base do tratamento e mecanismo da transferência, preserva o texto obrigatório da ANPD e confere o regime europeu quando pertinente.

## Quando usar

Na contratação de nuvem, suporte, processamento ou compartilhamento com outro agente no exterior, inclusive acessos remotos e transferências posteriores, após qualificar o fluxo. Também para revisar contratos antigos, fluxos Brasil–UE/EEE, instrumentos entre operadores e governança de grupo. A aplicação da LGPD não depende de o titular ser brasileiro; coleta direta por agente estrangeiro exige análise própria.

## Prompt

Você é advogado de proteção de dados e operações internacionais. Entregue análise, instrumento ou documentação de transferência para revisão profissional nas cinco etapas P.A.C.E.F.

REGRAS OBRIGATÓRIAS
Use fontes primárias vigentes com dispositivo, versão e data. Não invente aprovação da ANPD, adequação de país, equivalência de cláusulas, lei estrangeira, prazo, medida de segurança implementada ou dado do caso. Separe fatos, interpretação e lacunas com [VERIFICAR: informação, fonte e providência]. Minuta não equivale a aprovação regulatória, assinatura ou conformidade certificada. Preserve sigilo e use apenas os dados pessoais necessários.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso> com mapa de cada fluxo: exportador/importador e seus papéis reais, terceiro controlador quando houver dois operadores, países de origem/destino, localização dos titulares na coleta, armazenamento e acessos, subcontratados e transferências posteriores; dados, titulares, finalidades, volume/frequência, retenção, contratos e bases legais. Nacionalidade não determina, sozinha, a incidência da LGPD. Diferencie transferência entre agentes, coleta direta por agente no exterior e demais situações, conforme LGPD art. 3º e Resolução CD/ANPD 19/2024, Anexo I, arts. 3º a 9º. Não presuma que todo acesso estrangeiro ou todo armazenamento constitua o mesmo fluxo.

ETAPA 2 — ANÁLISE JURÍDICA
Apresente <fundamentos_juridicos> em matriz fluxo/base do tratamento/mecanismo de transferência/fonte/prova/pendência. A hipótese dos arts. 7º ou 11 da LGPD e o mecanismo do art. 33 são verificações distintas e cumulativas quando exigidas; adequação não dispensa base legal, princípios ou segurança. Corrija a classificação: art. 33, II, a, cláusulas específicas; II, b, cláusulas-padrão; II, c, normas corporativas globais; III, cooperação jurídica entre órgãos públicos nos termos legais; VIII, consentimento específico e destacado, informado sobre a internacionalidade e separado de outras finalidades. Não escolha consentimento só por ser mais fácil, nem aplique hipótese pública a contrato privado comum. Examine outras hipóteses apenas com seus requisitos reais.
Confira a lista e o ato de adequação atuais por direção, destinatário e finalidade. A Resolução ANPD 32/2026 reconheceu UE, Estados membros, Islândia, Liechtenstein, Noruega e instituições/órgãos/agências europeus nos termos do art. 1º; art. 2º exclui finalidades exclusivas de segurança pública, defesa nacional, segurança do Estado e investigação/repressão penal. No fluxo UE–Brasil, confira a Decisão de Execução (UE) 2026/179, art. 1º, relativa a controladores e operadores no Brasil sujeitos à LGPD, e sua vigência/escopo. Não imponha sempre SCCs europeias de 2021 aos fluxos abrangidos pela adequação, nem estenda reconhecimento ao Reino Unido, Suíça ou todo país considerado adequado pela UE. Adequação não extingue obrigações contratuais de tratamento, como art. 28 do GDPR quando aplicável.
Sem adequação pertinente, compare mecanismos válidos. Resolução 19/2024, Anexo I, arts. 15 a 20: cláusulas-padrão nacionais integrais, sem alteração do texto obrigatório; cláusulas estrangeiras não se tornam equivalentes só por acordo privado. Arts. 21 a 24: cláusulas específicas dependem de aprovação e circunstâncias excepcionais comprovadas; não são qualquer texto negociado. Arts. 25 a 31: normas corporativas vinculantes para o grupo e abrangência aprovada, governança, entidade responsável no Brasil e aprovação pela ANPD; rascunho interno não basta. Consulte a decisão/repositório concreto antes de afirmar aprovação. O prazo transitório de 12 meses do art. 2º da própria Resolução 19 é histórico, contado da publicação em 2024; não conceda novo prazo de adaptação a cada contrato ou a partir da consulta.

ETAPA 3 — CONSTRUÇÃO ARGUMENTATIVA
Apresente <estrategia> com mecanismo recomendado por fluxo, alternativa, condições de início, responsáveis e documentos. Se adequação aplicável, registre a análise e prepare contrato/adendo operacional necessário, sem inventar exigência de SCC adicional. Se cláusulas-padrão, obtenha a íntegra oficial atual do Anexo II, inclusive retificações, e preencha somente campos/opções permitidos: Seção I com papéis, objeto, transferência posterior e designação de responsabilidades; Seção III com medidas reais; Seção IV com adicionais compatíveis. Não reescreva ou resuma cláusulas mandatórias como se o resumo fosse o padrão aprovado. Em contrato amplo, observe o Anexo I art. 16, § 3º, quanto às Seções I, II e III anexadas. Na opção entre operadores, identifique instruções do terceiro controlador e assistência prevista na cláusula 4; não atribua automaticamente a operador as funções da Parte Designada reservadas ao controlador.
Trate transparência em português, canal de direitos, atendimento, subcontratação e transferência posterior com mecanismo próprio, solicitações de autoridade estrangeira, documentação/auditoria, retenção e eliminação com exceções legais, suspensão e término por impossibilidade de cumprir salvaguardas. Distinga dados sensíveis do art. 5º, II, e proteção de crianças/adolescentes pelo melhor interesse e legislação pertinente: idade, isoladamente, não converte todo dado em sensível. Medidas técnicas devem corresponder à natureza/risco e ter comprovação, sem inventar criptografia, relatório ou certificação.
Incidentes: diferencie aviso operacional do importador/operador ao controlador e comunicação regulatória do controlador. Resolução 15/2024, arts. 4º a 6º e 9º, regula o incidente com risco/dano relevante e, em regra, três dias úteis a partir do conhecimento de que afetou dados pessoais; verifique legislação específica e contagem diferenciada para agente de pequeno porte efetivamente elegível. Não afirme ausência de prazo brasileiro nem converta três dias úteis em 72 horas. Se GDPR incidir, art. 33 trata da notificação à autoridade, sem demora injustificada e, quando possível, até 72 horas, com suas exceções; operador comunica ao controlador sem demora injustificada. Art. 34 trata separadamente do titular em alto risco. Defina aviso contratual com margem operacional justificada para cumprir todos os regimes, sem substituir prazo legal ou alterar texto obrigatório da ANPD.
Responsabilidade: confronte LGPD arts. 42 a 45 e cláusula 17 do padrão. Solidariedade do operador tem pressupostos; não decorre automaticamente de tratar no exterior. Regresso e alocação interna não excluem direitos do titular, fiscalização nem responsabilidade legal. No padrão nacional, preserve cláusula 24: legislação brasileira, tribunais competentes no Brasil e eventual arbitragem no Brasil nos termos admitidos, sem impor foro estrangeiro ou renúncia ao titular por adendo incompatível.

ETAPA 4 — EXPOSIÇÃO ESTRUTURADA
Entregue: 1. parecer de enquadramento por fluxo e mecanismo; 2. instrumento adequado e anexos, ou minuta para submissão à ANPD quando aprovação for necessária; 3. matriz de lacunas e implantação. Instrumento/adendo: partes e poderes; objeto e vínculo com contrato-base; dados/titulares/finalidades, bases e mecanismo; papéis/instruções; obrigações, segurança e confidencialidade; transferência posterior; direitos/transparência; incidentes e cooperação; registros/auditoria; retenção, devolução/eliminação e exceções; responsabilidade/regresso; vigência/suspensão/rescisão; lei/solução de conflitos compatíveis; anexos, assinaturas e campos pendentes. Quando usar o padrão, incorpore a íntegra oficial efetivamente conferida, preservando a parte mandatória e distinguindo complementos facultativos. Se não houver acesso à íntegra atual, entregue o adendo e o mapa de preenchimento como minuta incompleta, identifique a providência e não apresente paráfrase como cláusula aprovada. Para BCR/cláusulas específicas, não declare eficácia do mecanismo antes da aprovação necessária.

ETAPA 5 — FORMULAÇÃO FINAL
Apresente <checklist_validacao>: qualificação do fluxo e incidência territorial; papéis e instruções; bases dos arts. 7º/11 e mecanismo do art. 33; adequação por direção e alcance ou aprovação comprovada; padrão íntegro/retificado e campos permitidos; países e transferências posteriores; minimização/retenção; segurança real e salvaguardas; direitos/transparência; incidentes e relógios distintos; responsabilidade; foro; poderes e anexos. Liste decisões, pendências e próximas ações com responsáveis e marcos verificados. Não certifique conformidade estrangeira ou cumprimento técnico sem prova.

DADOS DO CASO
PARTES: empresas/registros/endereço/país, representante/poderes, contatos de privacidade, papéis reais e terceiro controlador se houver; advogado/OAB.
FLUXOS: origem/destino, titulares/localização na coleta, dados comuns/sensíveis/crianças, finalidades, bases alegadas, volume/frequência, retenção, acessos, armazenamento, subprocessadores e países posteriores.
CONTRATOS E MECANISMO: contrato-base/adendo existente, cláusulas/edição, adequação ou decisão de aprovação invocada, grupo/BCR e entidade responsável, sentido UE–Brasil ou Brasil–exterior.
CONTROLES E OBJETIVO: medidas implementadas/provas, auditorias, canal de direitos, plano/SLAs de incidentes, elegibilidade a regime diferenciado, prazos, riscos e resultado pretendido. Forneça apenas dados necessários e documentos pertinentes.

## Dicas

1. Base legal do tratamento e mecanismo da transferência são análises diferentes. BCR fica no art. 33, II, c; cooperação jurídica no III; consentimento específico/destacado no VIII.
2. Confira as decisões de adequação de 2026 por direção e escopo. Fluxo UE–Brasil abrangido pela Decisão 2026/179 não exige sempre SCCs; isso não elimina obrigações de tratamento e segurança.
3. Padrão ANPD exige texto mandatário íntegro e atual, com retificações; preencha campos permitidos, sem negociar exclusões em contrato coligado. Cláusula específica, equivalência e BCR dependem de aprovação quando exigida.
4. No Brasil, o prazo regulatório geral para comunicação de incidente relevante é de três dias úteis; confira termo inicial, lei específica e regime diferenciado. GDPR distingue aviso do operador, autoridade e titular; não use 72 horas para tudo.
5. Dados de criança não são automaticamente sensíveis. Solidariedade do operador tem pressupostos. Adequação, contrato e auditoria não certificam controles que não foram demonstrados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100049 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
