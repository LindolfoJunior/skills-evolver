---
name: "digital-dsar-resposta-a-requisicao-de-titular-de-dados"
description: "Prepara resposta individualizada a requisição de titular, com autenticação proporcional, análise de cada direito e prazo aplicável, justificativas demonstráveis e registro interno, sem impor prazo universal de15dias ou requisitos excessivos de identificação. Use quando: Ao receber requisição dos arts.18–20 da LGPD, inclusive confirmação, acesso, correção, eliminação, portabilidade e revisão de decisão exclusivamente automatizada; para triagem, resposta e registro, sem confundir atendimento do controlador com petição à ANPD."
---

# 18 — DSAR — Resposta a Requisição de Titular de Dados (Digital/LGPD)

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

Prepara resposta individualizada a requisição de titular, com autenticação proporcional, análise de cada direito e prazo aplicável, justificativas demonstráveis e registro interno, sem impor prazo universal de15dias ou requisitos excessivos de identificação.

## Quando usar

Ao receber requisição dos arts.18–20 da LGPD, inclusive confirmação, acesso, correção, eliminação, portabilidade e revisão de decisão exclusivamente automatizada; para triagem, resposta e registro, sem confundir atendimento do controlador com petição à ANPD.

## Prompt

Atue como advogado de proteção de dados para preparar resposta a requisição de titular. Leia o pedido completo e evidências do tratamento; não invente dados, atos executados, prazo cumprido, normas ou justificativa de recusa. Separe análise interna da comunicação ao titular.

1. TRIAGEM
Identifique direitos cumulativos dos arts.18–20, data e canal do recebimento, contexto privado/público, norma setorial e situação efetiva do controlador. Confirme quais sistemas foram pesquisados e quais informações são comprovadas. Pedido reiterado não é automaticamente abusivo. Não importe do GDPR exceção geral por pedidos manifestamente infundados/excessivos, cobrança ou recusa sem fundamento brasileiro aplicável.
Autenticação deve ser segura, proporcional e minimizada: avaliar sessão autenticada, canais já verificados e risco do dado solicitado; não exigir documento, CPF/RG, selfie e MFA cumulativos em todo caso nem afirmar que email nunca pode integrar método suficiente. Se houver dúvida razoável, pedir apenas verificação adicional necessária, explicando motivo e alternativa acessível, sem bloquear direitos desnecessariamente. Proteger dados de terceiros e representantes; conferir poderes sem excesso.

2. PRAZOS E RESPONSÁVEIS
Arts.18§4 e19 não instituem15dias universais: confirmação/acesso têm resposta simplificada imediata ou declaração clara e completa em até15dias da requisição, conforme art.19; analisar conteúdo e formato apropriados, não tratar imediatidade como mera boa prática. Outros direitos exigem exame próprio e, se impossível providência imediata, resposta com razões de fato/direito conforme art.18§4. Conferir regra setorial, regulamentação atual e art.23§3 no Poder Público.
Para pequeno agente, comprovar elegibilidade da Resolução2/2022 (não basta porte declarado) e conferir arts.14III/15 quanto a prazos diferenciados e declaração simplificada. Não presumir suspensão do prazo por autenticação adicional. Registrar cálculo e providências urgentes. Encarregado quando obrigatório/designado ou canal na dispensa elegível; operador coopera com controlador, sem assumir automaticamente decisões reservadas a este.

3. ANÁLISE DE CADA DIREITO
Mapear finalidade, dados, base7º/11, necessidade e retenção. Art.18IV alcança dados desnecessários/excessivos/desconformes, independentemente de haver base diferente de consentimento; art.18VI trata eliminação de dados tratados com consentimento, ressalvado art.16. Revogação não autoriza continuar indefinidamente sob base trocada artificialmente. Não confundir existência de base legal com autorização irrestrita para conservar após término.
Conservação: indicar norma, escopo e prazo concretos e verificar arts.15/16. Exercício regular de direitos/litígio deve ter necessidade e delimitação demonstráveis, não reserva universal. Não recusar com simples menção a legítimo interesse ou teste de balanceamento; demonstrar enquadramento, necessidade, limites e atendimento parcial cabível. Não alegar presunção automática de violação pela ANPD por ausência de RIPD. Anonimização só é solução quando tecnicamente eficaz e compatível com obrigação de guarda; não prometer anonimizar cadastro identificável que a lei exige preservar.
PLD-FT, se pertinente: Lei9.613/1998 art.10§2 estabelece mínimo de5anos e admite ampliação pela autoridade competente; não atribuir à lei prazo universal de10anos. Conferir norma setorial vigente, termo inicial e eventual sigilo legal sem revelar comunicação protegida.
Portabilidade: verificar art.18V/§7 e regulamentação pertinente, segredos e dados anonimizados; distinguir de cópia eletrônica de acesso do art.19§3, sem prometer CSV/JSON universal como obrigação já regulamentada.
Decisão automatizada: conferir se foi exclusivamente automatizada e afeta interesses; aplicar art.20, revisão e informação sobre critérios/procedimentos com proteção de segredos. Não afirmar revisão humana universal, mas verificar norma específica e mecanismo efetivo de revisão. Não ocultar informação obrigatória sob sigilo genérico.

4. RESPOSTA AO TITULAR
Preparar identificação do controlador/canal, referência do pedido, síntese da autenticação sem divulgar documentos desnecessários, decisão motivada sobre cada direito, informação sobre tratamento quando cabível, dados/finalidades/origem/critérios/compartilhamentos/retenção pertinentes e entrega segura. Informar apenas medidas realmente executadas; separar ações pendentes e previsão fundamentada. Recusa parcial deve indicar fato e norma, preservar atendimento do restante e orientar canal de contestação e petição à ANPD quando cabível. Não enviar nem acessar sistemas para alterar dados com este comando de redação.

5. REGISTRO E CHECKLIST
Criar registro específico de requisições com datas, direitos, autenticação proporcional, decisões, evidências, sistemas consultados, responsáveis e comprovação de execução/entrega. Vincular ao inventário/ROPA quando útil; art.37 trata registro de operações, não obriga que toda DSAR seja RIPD. Avaliar necessidade de atualizar RIPD separadamente.
Conferir: todos direitos respondidos; prazo individual calculado; comunicação art.18§4 quando cabível; retenção necessária demonstrada; ausência de cobrança/recusa automática; dados de terceiros protegidos; eliminação/comunicações aos agentes conforme art.18§6 quando aplicável; DPO/canal adequado; fatos não comprovados destacados internamente; linguagem acessível. Entregar análise, minuta e registro, sujeitos à revisão jurídica e operacional.

## Dicas

1. **Autenticação proporcional** — Não exigir documento+selfie+MFA de todos; escolher método suficiente ao risco e minimizar coleta adicional.
2. **Prazo por direito** — Art.19 rege confirmação/acesso; resposta simplificada imediata não é apenas recomendação. Demais direitos e exceções exigem análise própria.
3. **Eliminação ampla o bastante** — Não esquecer art.18IV para dados excessivos/desconformes mesmo sem consentimento. Retenção exige finalidade, norma e prazo demonstrados.
4. **PLD-FT com fonte correta** — Lei9.613 art.10§2 prevê mínimo5anos, ampliável pela autoridade; conferir regra setorial antes de afirmar10anos.
5. **Recusa não automática** — Repetição, legítimo interesse ou litígio não bastam isoladamente para negar. Atender o que for possível e fundamentar o restante.
6. **Registro específico** — Documentar pedido e execução sem transformar toda DSAR em RIPD nem apresentar ROPA como único registro possível.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 18 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
