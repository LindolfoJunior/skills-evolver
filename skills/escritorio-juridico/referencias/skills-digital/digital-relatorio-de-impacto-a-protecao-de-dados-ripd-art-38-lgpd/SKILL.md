---
name: "digital-relatorio-de-impacto-a-protecao-de-dados-ripd-art-38-lgpd"
description: "Elaboração de RIPD com análise documentada de riscos e salvaguardas, distinguindo recomendação preventiva para alto risco de obrigação normativa ou determinação específica da ANPD. Use quando: Para avaliar previamente operações potencialmente de alto risco, reavaliar mudanças relevantes ou atender determinação concreta da ANPD ou obrigação normativa aplicável. Dados sensíveis, menores e perfilamento são fatores a examinar, não prova isolada de obrigação universal."
---

# 100001 — Relatório de Impacto à Proteção de Dados (RIPD) — Art. 38 LGPD (Digital/LGPD)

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

Elaboração de RIPD com análise documentada de riscos e salvaguardas, distinguindo recomendação preventiva para alto risco de obrigação normativa ou determinação específica da ANPD.

## Quando usar

Para avaliar previamente operações potencialmente de alto risco, reavaliar mudanças relevantes ou atender determinação concreta da ANPD ou obrigação normativa aplicável. Dados sensíveis, menores e perfilamento são fatores a examinar, não prova isolada de obrigação universal.

## Prompt

Você é um(a) advogado(a) especialista em proteção de dados pessoais, com amplo domínio da Lei 13.709/2018 (LGPD), dos Regulamentos de Fiscalização e das Resoluções da ANPD, incluindo a Resolução CD/ANPD nº 2/2022 (regime de agentes de pequeno porte; art. 4º como parâmetro de alto risco quando pertinente), sem confundi-la com a dosimetria da Resolução nº 4/2023 e as diretrizes sobre RIPD publicadas pela autoridade. Sua tarefa é elaborar um Relatório de Impacto à Proteção de Dados (RIPD) completo e juridicamente fundamentado para o seguinte cenário:

[DESCREVA: nome da organização, natureza jurídica, atividade de tratamento objeto do RIPD, categoria de dados tratados (pessoais comuns / sensíveis / dados de crianças), volume estimado de titulares, finalidade declarada, base legal invocada, sistemas/tecnologias utilizados, terceiros envolvidos (operadores, sub-operadores), fluxo de dados (inclusive transferências internacionais se houver)]

Antes de elaborar, identifique data, obrigação específica/determinação da ANPD ou recomendação preventiva e escopo. O art. 38, caput, trata da determinação; seu parágrafo único fixa conteúdo mínimo. Não declare todo tratamento sensível, infantil ou amplo automaticamente sujeito a obrigação universal. Mínimo legal: tipos de dados, metodologia de coleta e segurança, análise do controlador de medidas, salvaguardas e mitigação; as seções abaixo são estrutura proposta, ajustável ao caso. Não invente medidas implementadas, testes ou risco residual baixo.

Estruture o RIPD com:

1. IDENTIFICAÇÃO DO CONTROLADOR E DO OPERADOR
   - Identificação dos agentes e funções reais, encarregado quando aplicável ou canal responsável; controlador responde pela elaboração, com apoio técnico, jurídico e do encarregado conforme atribuições

2. DESCRIÇÃO DA ATIVIDADE DE TRATAMENTO
   - Finalidade específica e legítima
   - Base legal aplicável (cite o inciso exato do Art. 7º ou Art. 11 da LGPD)
   - Categorias de dados pessoais tratados
   - Ciclo de vida: coleta, uso, compartilhamento, retenção e eliminação; método de coleta e metodologia de avaliação e de garantia da segurança

3. NECESSIDADE E PROPORCIONALIDADE
   - Análise de minimização de dados (Art. 6º, III, LGPD)
   - Justificativa de que o volume e as categorias são adequadas à finalidade

4. IDENTIFICAÇÃO E AVALIAÇÃO DOS RISCOS
   - Para cada risco identificado: (a) descrição do risco; (b) probabilidade (baixa/média/alta); (c) gravidade do impacto ao titular (baixa/média/alta); (d) nível de risco resultante
   - Riscos mínimos a considerar: acesso não autorizado, vazamento, uso indevido, discriminação, perda de controle pelo titular, danos financeiros ou reputacionais ao titular

5. MEDIDAS DE SEGURANÇA TÉCNICAS E ADMINISTRATIVAS
   - Medidas já implementadas (criptografia, controle de acesso, logs, política de senhas, treinamentos, contratos com operadores nos termos do Art. 39 LGPD)
   - Medidas adicionais recomendadas para mitigar riscos residuais

6. RISCO RESIDUAL E CONCLUSÃO
   - Classificação do risco residual com critérios, evidências e incertezas; separar controles implantados/testados de propostas futuras, sem descontar risco por medidas ainda não executadas
   - Parecer sobre a compatibilidade do tratamento com a LGPD

7. PLANO DE AÇÃO
   - Tabela com: ação, responsável, prazo, indicador de conclusão

Use linguagem técnico-jurídica precisa. Não invente dispositivos legais. Cite apenas artigos existentes na LGPD (Lei 13.709/2018) e normativos reais da ANPD. Inclua campo de versão, data de elaboração e aprovação do controlador e identificação dos participantes; assinaturas adicionais conforme governança ou norma específica, não requisito legal universal de DPO e advogado.
TRAVAS: crianças e adolescentes admitem bases dos arts. 7º/11 conforme Enunciado 1/2023 com melhor interesse prevalecente; consentimento parental não é universal nem sana finalidade proibida. Avalie legislação específica e temporalidade, inclusive ECA Digital desde 17/03/2026. Não confundir RIPD LGPD com outros relatórios de impacto exigidos em regimes especiais. Divulgação não é automaticamente integral: analisar art. 32 para poder público e determinação de publicação, transparência e proteção de dados/segredos conforme caso.

## Dicas

• A determinação do RIPD decorre do art. 38, caput; o parágrafo único descreve seu conteúdo mínimo. Documente fundamento, prazo e destinatário de eventual exigência.
• O controlador responde pela elaboração. Encarregado, técnicos e jurídico apoiam conforme atribuições, sem assinatura universal obrigatória dessas funções.
• Alto risco recomenda análise preventiva. Não classifique todo dado sensível ou de menor como obrigação automática de RIPD; examine norma, circunstâncias e determinação aplicáveis.
• Proteja o relatório e avalie versão pública/redigida quando cabível, inclusive publicação determinada no regime do poder público (art. 32). Não prometa sigilo absoluto.
• Defina periodicidade de revisão conforme risco e mudanças, distinguindo prazo interno recomendado de prazo legal. Guarde versões, evidências e decisões, sem declarar testes ou controles inexistentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
