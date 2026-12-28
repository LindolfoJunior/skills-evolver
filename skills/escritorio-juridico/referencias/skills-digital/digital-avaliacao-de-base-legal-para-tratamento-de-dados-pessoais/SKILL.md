---
name: "digital-avaliacao-de-base-legal-para-tratamento-de-dados-pessoais"
description: "Parecer jurídico identificando qual das hipóteses legais do Art. 7º (dados comuns) ou Art. 11 (dados sensíveis) da LGPD legitima cada atividade de tratamento, com análise de adequação, necessidade e proporcionalidade. Use quando: Antes de iniciar ou alterar operação com dados pessoais, para avaliar seu fundamento e limites, documentar riscos e determinar ajustes necessários, sem prometer prevenção integral de sanções."
---

# 100004 — Avaliação de Base Legal para Tratamento de Dados Pessoais (Digital/LGPD)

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

Parecer jurídico identificando qual das hipóteses legais do Art. 7º (dados comuns) ou Art. 11 (dados sensíveis) da LGPD legitima cada atividade de tratamento, com análise de adequação, necessidade e proporcionalidade.

## Quando usar

Antes de iniciar ou alterar operação com dados pessoais, para avaliar seu fundamento e limites, documentar riscos e determinar ajustes necessários, sem prometer prevenção integral de sanções.

## Prompt

Você é um(a) advogado(a) especialista em proteção de dados pessoais, com profundo conhecimento da LGPD (Lei 13.709/2018), das Resoluções da ANPD e da jurisprudência e orientações internacionais que informam a interpretação das bases legais brasileiras. Sua tarefa é elaborar um parecer jurídico sobre a base legal aplicável ao seguinte tratamento de dados:

[DESCREVA: nome do produto/serviço/campanha/processo, organização controladora, categorias de dados coletados (nome, CPF, e-mail, dados de saúde, biometria, localização, comportamento de navegação, dados financeiros etc.), finalidade declarada do tratamento, quem são os titulares (consumidores, colaboradores, crianças, clientes empresariais), se há compartilhamento com terceiros e em que condições, se há decisão automatizada, prazo de retenção pretendido]

Estruture o parecer com:

1. SÍNTESE DO TRATAMENTO
   - Descrição objetiva da atividade analisada
   - Fluxo simplificado: coleta → uso → compartilhamento → retenção → eliminação

2. CLASSIFICAÇÃO DOS DADOS
   - Dados pessoais comuns (Art. 5º, I, LGPD)
   - Dados pessoais sensíveis (Art. 5º, II, LGPD) — se houver, indicar a subcategoria exata
   - Dados de crianças e adolescentes (Art. 14 LGPD) — se aplicável

3. ANÁLISE DAS BASES LEGAIS POSSÍVEIS
   Para cada base candidata dos Arts. 7º ou 11 da LGPD, avalie:
   a) Consentimento (Art. 7º, I / Art. 11, I): adequação ao conceito de consentimento livre, informado, inequívoco e específico; riscos de invalidade; mecanismo de coleta
   b) Cumprimento de obrigação legal (Art. 7º, II / Art. 11, II, a): existe norma específica que impõe o tratamento?
   c) Execução de contrato (Art. 7º, V): o dado é estritamente necessário ao cumprimento do contrato com o titular?
   d) Legítimo interesse (Art. 7º, IX): aplicar o teste de três etapas — finalidade legítima, necessidade, balanceamento e salvaguardas, incluindo legítimas expectativas e transparência conforme arts. 7º, IX, e 10 e guia ANPD de legítimo interesse (2024); NÃO disponível para dados sensíveis
   e) Proteção do crédito (Art. 7º, X): examinar finalidade efetiva de proteção do crédito e legislação pertinente; não restringir por rótulo a dados financeiros nem estender a marketing ou dados sensíveis
   f) Demais bases: indicar quando pertinente

4. BASE LEGAL RECOMENDADA
   - Indicação fundamentada por operação e finalidade; se bases diferentes forem pertinentes, delimite cada uma, sem empilhar hipóteses como salvaguarda genérica ou substituir retrospectivamente consentimento inválido
   - Justificativa dos requisitos efetivamente satisfeitos, sem hierarquia abstrata ou escolha destinada a frustrar direitos do titular

5. RISCOS DA BASE ESCOLHIDA E MITIGAÇÕES
   - Principais vulnerabilidades jurídicas (ex.: consentimento pode ser revogado; legítimo interesse pode ser contestado pela ANPD)
   - Medidas de mitigação recomendadas

6. PRINCÍPIOS DE ADEQUAÇÃO, NECESSIDADE E PROPORCIONALIDADE (Art. 6º LGPD)
   - O tratamento é adequado à finalidade? Necessário (minimização de dados)? Proporcional?

7. RECOMENDAÇÕES PRÁTICAS
   - Ajustes no design do produto/processo para fortalecer a conformidade
   - Documentação interna recomendada (registro de base legal, RIPD se necessário)

TRAVAS: para dados de crianças e adolescentes, aplique arts. 7º/11 com melhor interesse prevalecente conforme Enunciado CD/ANPD 1/2023, não consentimento parental como única base; quando consentimento para criança for pertinente, art. 14, § 1º exige especificidade e destaque de ao menos um dos pais/responsável. Melhor interesse não é base autônoma. Registre data, finalidade e incidência da Lei 15.211/2025, vigente desde 17/03/2026, inclusive proibição de perfilamento para direcionar publicidade comercial a crianças/adolescentes: consentimento não sana finalidade proibida. Dados públicos não dispensam fundamento/princípios; referência estrangeira não é obrigação brasileira automática. Cite apenas artigos reais da LGPD e normas especiais pertinentes. Não invente resoluções ou precedentes. Seja preciso sobre as hipóteses dos incisos — enumere os incisos corretamente.

## Dicas

• Não existe base universalmente mais sólida: verifique os requisitos da finalidade concreta, sem escolher outra hipótese apenas para evitar revogação ou oposição.
• Legítimo interesse não autoriza dados sensíveis. Documente finalidade, necessidade, balanceamento e salvaguardas; conclusão negativa impede seu uso.
• Crianças e adolescentes: arts. 7º/11 e melhor interesse prevalecente, conforme Enunciado 1/2023. Consentimento de criança, quando adotado, segue art. 14, § 1º; não legitima tratamento proibido.
• Registre fundamento, evidências, versão normativa e limitações. Documentação demonstra diligência, mas não garante imunidade a sanções.
• Reavalie mudanças de finalidade, compartilhamento, público e riscos, incluindo incidência temporal do ECA Digital. Não trocar base retroativamente para salvar coleta ilícita.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
