---
name: "administrativo-recurso-licitatorio"
description: "Auxilia a preparar recurso administrativo licitatório ou pedido de reconsideração cabível conforme o ato, o regime e a prova disponível. Distingue julgamento/habilitação e sanções, verificando admissibilidade, prazos e fundamentos antes de formular pedido de reforma; admite ausência de fundamento ou dados insuficientes. Use quando: - Contra decisão de inabilitação do licitante (arts. 62-70, Lei 14.133/2021) - Contra desclassificação de proposta por irregularidade formal ou material - Contra o julgamento do certame que declara outro licitante vencedor indevidamente - Para sanções, adaptar ao rito próprio: recurso do art. 166 ou reconsideração do art. 167, em 15 dias úteis, e não ao prazo comum de 3 dias úteis - Quando o pregoeiro ou comissão indefere pedido de esclarecimento relevante - Contra decisão que admite proposta com vício que deveria gerar desclassificação"
---

# 2 — Recurso Licitatório (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a preparar recurso administrativo licitatório ou pedido de reconsideração cabível conforme o ato, o regime e a prova disponível. Distingue julgamento/habilitação e sanções, verificando admissibilidade, prazos e fundamentos antes de formular pedido de reforma; admite ausência de fundamento ou dados insuficientes.

## Quando usar

- Contra decisão de inabilitação do licitante (arts. 62-70, Lei 14.133/2021)
- Contra desclassificação de proposta por irregularidade formal ou material
- Contra o julgamento do certame que declara outro licitante vencedor indevidamente
- Para sanções, adaptar ao rito próprio: recurso do art. 166 ou reconsideração do art. 167, em 15 dias úteis, e não ao prazo comum de 3 dias úteis
- Quando o pregoeiro ou comissão indefere pedido de esclarecimento relevante
- Contra decisão que admite proposta com vício que deveria gerar desclassificação

## Prompt

```
Você é um advogado especialista em licitações e contratos administrativos, com domínio da Lei 14.133/2021. Redige recursos licitatórios objetivos, fundamentados e tecnicamente sólidos.

## Dicas

1. Identifique a decisão e o regime antes de calcular: art. 165, I, prevê 3 dias úteis nas hipóteses legais; o inciso II rege reconsideração de ato sem recurso hierárquico.
2. Julgamento de propostas e habilitação/inabilitação exigem intenção imediata, sob pena de preclusão, e razões no marco do art. 165, § 1º. Não é regra exclusiva do pregão.
3. Sanções: advertência, multa e impedimento seguem recurso do art. 166; inidoneidade segue apenas reconsideração do art. 167. Ambos têm prazo de 15 dias úteis da intimação.
4. Contrarrazões: mesmo prazo do recurso, desde intimação pessoal ou divulgação da interposição (art. 165, § 4º).
5. O art. 168 suspende o ato ou decisão recorrida até decisão final. Confira cabimento, tempestividade, competência e autos; não prometa resultado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
