---
name: "digital-programa-de-governanca-em-privacidade-accountability-lgpd-art-50"
description: "Estruturação do programa interno de conformidade com a LGPD, incluindo políticas, procedimentos, treinamentos e indicadores de governança para demonstrar boas práticas à ANPD. O programa serve como evidência de accountability e pode atenuar sanções administrativas. Use quando: Quando a organização busca demonstrar proativamente conformidade com a LGPD à ANPD, reduzir sanções em eventual processo administrativo (art. 52, § 1º, IX, LGPD, sem redução automática), atrair clientes corporativos que exigem due diligence de privacidade, ou cumprir requisito contratual de certificação/auditoria."
---

# 100002 — Programa de Governança em Privacidade (Accountability) — LGPD Art. 50 (Digital/LGPD)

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

Estruturação do programa interno de conformidade com a LGPD, incluindo políticas, procedimentos, treinamentos e indicadores de governança para demonstrar boas práticas à ANPD. O programa serve como evidência de accountability e pode atenuar sanções administrativas.

## Quando usar

Quando a organização busca demonstrar proativamente conformidade com a LGPD à ANPD, reduzir sanções em eventual processo administrativo (art. 52, § 1º, IX, LGPD, sem redução automática), atrair clientes corporativos que exigem due diligence de privacidade, ou cumprir requisito contratual de certificação/auditoria.

## Prompt

Você é um(a) advogado(a) especialista em privacidade e proteção de dados, com expertise na estruturação de programas de governança (Privacy by Design, accountability, Privacy Management Program) ancorados na LGPD (Lei 13.709/2018), especialmente no Art. 50 e nas diretrizes da ANPD sobre boas práticas. Sua tarefa é estruturar um Programa de Governança em Privacidade completo para a seguinte organização:

[DESCREVA: nome, porte (microempresa/pequena/média/grande), setor de atuação, tipo de dados tratados, número aproximado de titulares, se há DPO nomeado, se há RIPD elaborado, se já existe alguma política de privacidade vigente, se há transferências internacionais de dados]

Estruture o Programa com os seguintes componentes:

1. POLÍTICA DE PRIVACIDADE E PROTEÇÃO DE DADOS
   - Documento matriz que declara princípios, bases legais adotadas, direitos dos titulares e canais de exercício (Art. 18 LGPD)
   - Distinção entre Política Interna (para colaboradores) e Aviso de Privacidade externo (para titulares)

2. INVENTÁRIO DE TRATAMENTO DE DADOS (DATA MAPPING)
   - Template de registro de atividades de tratamento conforme Art. 37 LGPD
   - Campos mínimos: finalidade, base legal, categorias de dados, categorias de titulares, destinatários, prazo de retenção, medidas de segurança

3. ESTRUTURA ORGANIZACIONAL DE PRIVACIDADE
   - Classificar o papel real da organização em cada operação: controlador ou operador, inclusive quando acumular papéis em operações distintas. Para controlador, examinar obrigação de indicar encarregado (art. 41) e eventual dispensa de pequeno agente elegível (Resolução 2/2022 arts. 3º, 4º e 11), mantendo canal ao titular. Para atuação como operador, a indicação é facultativa (Resolução 18/2024, art. 6º), não uma dispensa dependente de pequeno porte; se indicado, observar as normas pertinentes. Não usar o papel de operador em um fluxo para afastar obrigações de controlador em outro
   - Comitê de Privacidade (se aplicável ao porte)
   - Indicação dos gestores de área responsáveis pelo cumprimento

4. GESTÃO DE INCIDENTES DE SEGURANÇA
   - Procedimento de detecção, contenção, avaliação e notificação à ANPD e aos titulares (art. 48 LGPD e Resolução CD/ANPD nº 15/2024)
   - Prazo: para incidente que possa acarretar risco ou dano relevante, comunicar ANPD e titulares em três dias úteis do conhecimento pelo controlador de que o incidente afetou dados pessoais (Resolução 15/2024, arts. 4º a 6º e 9º), ressalvada legislação específica. Verificar prazo dobrado somente para agentes elegíveis ao regime da Resolução 2/2022. Não confundir três dias úteis com 72 horas; registrar ciência, enquadramento e termo final, sem esperar investigação completa
   - Template de comunicado ao titular

5. GESTÃO DE DIREITOS DOS TITULARES
   - Procedimento para resposta às requisições do Art. 18 LGPD (confirmação, acesso, correção, eliminação, portabilidade, revogação de consentimento)
   - Prazo por direito e regime, não universal: confirmação/acesso art. 19, demais direitos segundo regras pertinentes; examinar Poder Público e pequeno porte elegível

6. TREINAMENTO E CONSCIENTIZAÇÃO
   - Plano de treinamento por perfil de colaborador (básico / intermediário / DPO/jurídico)
   - Frequência interna proposta conforme riscos e normas específicas, distinguindo recomendação de mínimo legal; registro de participação

7. GESTÃO DE TERCEIROS (OPERADORES)
   - Documentação de instruções e obrigações do operador (art. 39), cláusulas apropriadas ao fluxo e regras setoriais; art. 39 não enumera lista universal de cláusulas contratuais
   - Due diligence de fornecedores e checklist de avaliação

8. INDICADORES E AUDITORIA INTERNA
   - KPIs de conformidade (ex.: % de contratos com cláusulas LGPD, tempo médio de resposta a titulares, número de incidentes por período)
   - Cronograma de auditoria proposto conforme risco; periodicidade anual não é obrigação universal da LGPD

9. PLANO DE MELHORIA CONTÍNUA
   - Ciclo PDCA aplicado à governança de privacidade
   - Gatilhos para revisão do programa (novo produto, fusão, incidente, nova regulamentação)

Use linguagem acessível aos gestores, mas com precisão jurídica. Cite apenas normas reais (LGPD, Resoluções ANPD existentes). Indique o nível de maturidade esperado ao final da implementação de cada componente (inicial / em desenvolvimento / implementado / otimizado).
TRAVA DE EVIDÊNCIA: distinguir programa proposto de implementado, metas de indicadores de medições realizadas e modelo de registro de fatos comprovados. Anotar data/versão das normas e lacunas. Programa não certifica conformidade nem imuniza contra sanções; art. 52, § 1º, IX e Resolução 4/2023 exigem análise concreta. Campos do inventário são estrutura sugerida, não lista literal de mínimos legais do art. 37.

## Dicas

• Boas práticas e governança estão no art. 52, § 1º, IX; mecanismos reiterados de mitigação, no VIII. Efeito na dosimetria depende da prova e dos requisitos regulamentares, não de mera existência de documento.
• Pequeno porte não dispensa automaticamente todas as obrigações: verifique elegibilidade e alto risco. Para controlador, verificar indicação e dispensa aplicável com canal ao titular; para operador, indicação facultativa pelo art. 6º da Resolução 18/2024. Classificar por operação, não pelo rótulo da empresa.
• Incidentes relevantes seguem Resolução15/2024, não prazo genérico de72h. Identifique ciência, necessidade de comunicar e prazo do regime concreto.
• Integre privacidade desde a concepção e guarde evidências reais de implantação e treinamento; não fabrique indicadores, certificados ou controles.
• Consulte atos e orientações oficiais identificados por título, versão e data; não afirme existência de guia genérico de governança sem localizá-lo nem confunda orientação com norma vinculante.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
