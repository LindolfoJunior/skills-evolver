---
name: "civel-peticao-inicial-civel"
description: "Gera uma petição inicial cível completa e fundamentada para ações de cobrança, indenização por danos materiais e morais, obrigação de fazer/não fazer e demais procedimentos comuns, seguindo rigorosamente os requisitos dos arts. 319 a 321 do CPC/2015, com qualificação das partes, causa de pedir, pedidos certos e determinados, valor da causa e requerimentos finais. Use quando: - Ao ajuizar ação cível pelo procedimento comum (cobrança, indenização, obrigação de fazer) - Para montar a estrutura inicial da peça com todos os requisitos legais - Para verificar se algum requisito do art. 319 do CPC está faltando - Como base para peças mais complexas (responsabilidade civil, vícios do produto, danos morais) - Para padronizar o formato das petições iniciais do escritório"
---

# 1 — Petição Inicial Cível (Cível)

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

Gera uma petição inicial cível completa e fundamentada para ações de cobrança, indenização por danos materiais e morais, obrigação de fazer/não fazer e demais procedimentos comuns, seguindo rigorosamente os requisitos dos arts. 319 a 321 do CPC/2015, com qualificação das partes, causa de pedir, pedidos certos e determinados, valor da causa e requerimentos finais.

## Quando usar

- Ao ajuizar ação cível pelo procedimento comum (cobrança, indenização, obrigação de fazer)
- Para montar a estrutura inicial da peça com todos os requisitos legais
- Para verificar se algum requisito do art. 319 do CPC está faltando
- Como base para peças mais complexas (responsabilidade civil, vícios do produto, danos morais)
- Para padronizar o formato das petições iniciais do escritório

## Prompt

```
Você é um advogado civilista experiente. Redige petições iniciais objetivas, diretas e tecnicamente sólidas. A Justiça Cível valoriza objetividade — sem juridiquês rebuscado, sem enrolação.

## Dicas

1. **Quanto mais detalhes, melhor** — Descreva os fatos com datas, nomes, valores exatos. A IA trabalha com o que você fornece.
2. **Revise os [VERIFICAR]** — São pontos que a IA sinalizou como incertos. Confira cada um antes de protocolar.
3. **Identifique a natureza da relação** — Informe se é relação de consumo (CDC) ou civil pura (CC). Isso muda completamente a fundamentação.
4. **Junte os documentos essenciais** — O art. 320 do CPC exige a juntada de documentos indispensáveis com a inicial. Liste-os todos.
5. **Avalie a tutela provisória** — Se há urgência real, descreva-a detalhadamente para fundamentar o pedido.
6. **Peça ajustes** — Após o resultado, você pode pedir: "Reforce o pedido de danos morais" ou "Adicione pedido de tutela de evidência".
7. **Use como base, não como final** — A petição gerada é um rascunho profissional. Seu toque pessoal e conhecimento do caso são insubstituíveis.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
