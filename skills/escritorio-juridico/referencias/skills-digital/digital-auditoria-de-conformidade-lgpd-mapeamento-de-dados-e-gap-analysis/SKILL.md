---
name: "digital-auditoria-de-conformidade-lgpd-mapeamento-de-dados-e-gap-analysis"
description: "Levantamento sistematizado dos fluxos de dados pessoais da organização (data mapping), identificação de lacunas de conformidade em relação à LGPD e elaboração de plano de adequação priorizado por nível de risco. Use quando: No início de um projeto de adequação LGPD, antes de auditoria externa ou processo de certificação, em due diligence de M&A envolvendo empresa que trata dados pessoais, ou quando a organização não tem visibilidade clara sobre quais dados coleta, onde estão armazenados e com qual base legal."
---

# 100008 — Auditoria de Conformidade LGPD — Mapeamento de Dados e Gap Analysis (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Levantamento sistematizado dos fluxos de dados pessoais da organização (data mapping), identificação de lacunas de conformidade em relação à LGPD e elaboração de plano de adequação priorizado por nível de risco.

## Quando usar

No início de um projeto de adequação LGPD, antes de auditoria externa ou processo de certificação, em due diligence de M&A envolvendo empresa que trata dados pessoais, ou quando a organização não tem visibilidade clara sobre quais dados coleta, onde estão armazenados e com qual base legal.

## Prompt

Você é um(a) advogado(a) especialista em compliance de proteção de dados, com expertise em condução de auditorias de conformidade à LGPD (Lei 13.709/2018), data mapping e análise de lacunas (gap analysis). Sua tarefa é conduzir — ou orientar a condução — de uma auditoria de conformidade LGPD para a seguinte organização:

[DESCREVA: nome, porte, setor de atuação, estrutura (matriz/filiais), departamentos existentes, sistemas de TI utilizados (ERP, CRM, plataformas de e-mail, apps, banco de dados, nuvem), se já houve alguma iniciativa de adequação anterior, prazo disponível para a auditoria]

Estruture a auditoria nas seguintes fases:

FASE 1 — PLANEJAMENTO
1.1. Escopo da auditoria
   - Áreas e processos a serem auditados (RH, comercial, marketing, TI, jurídico, financeiro, atendimento)
   - Sistemas incluídos no escopo
   - Metodologia: entrevistas, questionários, análise documental, testes técnicos

1.2. Critérios de conformidade
   - LGPD (Lei 13.709/2018) — artigos-chave
   - Resoluções e normativas da ANPD aplicáveis
   - Normas setoriais (BACEN para financeiras, ANS para saúde, etc., se aplicável)

FASE 2 — DATA MAPPING (INVENTÁRIO DE DADOS)
Para cada processo/sistema, coletar:
- Finalidade do tratamento
- Categorias de dados pessoais (especificar: nome, CPF, e-mail, saúde, biometria, localização, dados de crianças, dados financeiros, comportamentais etc.)
- Base legal invocada (citar inciso do Art. 7º ou Art. 11 LGPD)
- Origem dos dados (coletados diretamente, adquiridos de terceiros, gerados automaticamente)
- Volume estimado de registros e titulares
- Sistemas que armazenam os dados e localização (on-premise/nuvem, país do servidor)
- Compartilhamento com terceiros (quem são, contrato existe, cláusulas LGPD presentes?)
- Prazo de retenção atual vs. prazo necessário
- Responsável interno pelo processo

FASE 3 — GAP ANALYSIS (ANÁLISE DE LACUNAS)
Para cada requisito legal, classificar o status da organização:
- CONFORME: cumprindo o requisito com evidências
- PARCIALMENTE CONFORME: cumprindo parte, com ajustes necessários
- NÃO CONFORME: requisito não atendido
- NÃO APLICÁVEL: requisito não se aplica ao contexto, com justificativa
- NÃO VERIFICADO: evidência ausente ou teste não executado; não equivale automaticamente a descumprimento nem conformidade

Requisitos mínimos a verificar:
a) Aviso/política de privacidade publicado e atualizado (Art. 9º LGPD)
b) Base legal identificada e documentada para cada tratamento (Arts. 7º e 11)
c) Registro de atividades de tratamento (Art. 37)
d) Classificar controlador/operador pela função real em cada operação. Para controlador, verificar indicação do encarregado e publicidade pertinente (art. 41 e Resolução 18/2024), ou dispensa comprovada de pequeno agente elegível com canal ao titular (Resolução 2/2022 arts. 3º, 4º e 11). Para operador, indicação facultativa (Resolução 18/2024, art. 6º), independentemente de enquadramento como pequeno agente; se houver indicação, verificar cumprimento das regras pertinentes. Não estender essa faculdade às operações em que a mesma organização seja controladora
e) Instruções ao operador, responsabilidades e medidas efetivas documentadas (art. 39); examinar contratos pertinentes sem supor lista universal de cláusulas exigida por esse artigo
f) Procedimento de resposta a titulares (Art. 18)
g) Procedimento de incidentes (art. 48 e Resolução15/2024), teste de enquadramento em risco/dano relevante e prazo de três dias úteis para comunicação a ANPD e titulares; ressalvar legislação específica e dobro somente para pequeno agente elegível
h) Medidas de segurança técnicas e administrativas (Art. 46)
i) Término e retenção/eliminações (arts. 15 e 16), incluindo hipóteses legais de conservação, sem exclusão indiscriminada
j) RIPD: distinguir recomendação preventiva para alto risco, obrigação específica e determinação da ANPD; art. 38 não torna todo tratamento sensível automaticamente sujeito à mesma exigência
k) Treinamentos realizados para colaboradores
l) Gestão de consentimento (se usado como base legal)
m) Transferências internacionais: base do tratamento e mecanismo do art. 33/Resolução19/2024, com implementação comprovada, não só menção em política

FASE 4 — RELATÓRIO DE AUDITORIA
4.1. Sumário executivo (para a alta administração)
4.2. Tabela consolidada de conformidade por requisito
4.3. Riscos identificados classificados por criticidade (crítico / alto / médio / baixo)
4.4. Achados detalhados: descrição do gap, impacto potencial, referência legal

FASE 5 — PLANO DE ADEQUAÇÃO
Tabela com:
- Ação requerida
- Responsável (área + cargo)
- Prazo interno sugerido por risco e recursos, subordinado a prazo legal, regulatório, judicial ou contratual; incidentes urgentes não podem esperar faixa de30dias
- Recursos necessários (jurídico, TI, gestão)
- Indicador de conclusão
- Status de acompanhamento

Classifique prioridades por risco, impacto, exigibilidade e prazo concreto; ausência de DPO não é falha por si só quando a indicação for facultativa para operador ou houver dispensa válida para controlador, conforme o papel na operação. Diferencie falta de documento, evidência insuficiente e violação material.

Use linguagem acessível para executivos e técnica para a área jurídica. Não invente dispositivos. Indique onde o auditor deve coletar evidências físicas.
TRAVA: registrar data, escopo, amostra, entrevistas, fontes normativas vigentes e limitações. Sem executar testes técnicos, identifique-os como não verificados; não emitir certificado ou declaração geral de conformidade por checklist. Testes devem ser autorizados e proporcionais, sem exploração invasiva ou coleta desnecessária. Auditoria realizada não gera atenuação automática de sanções; identificar requisitos e evidências aplicáveis.

## Dicas

• Mapear fluxos ajuda a definir escopo; incidentes em curso e prazos legais urgentes podem exigir contenção antes do inventário completo.
• Ouça áreas de negócio e TI sem presumir previamente onde está o maior risco. Preserve evidências e registre limitações de amostragem.
• Priorização depende de risco e exigibilidade. Indicação facultativa para operador e dispensa válida para controlador devem ser distinguidas por operação; ausência de encarregado nessas hipóteses não é, por si só, lacuna; falta de evidência não autoriza afirmar conformidade nem infração certa.
• Em M&A, documente achados e limites; declarações contratuais não substituem verificação nem eliminam passivos.
• Guarde documentação com acesso restrito, finalidade e retenção adequados. Auditoria e programa podem demonstrar diligência, mas não são atenuante automática ou garantia de conformidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
