---
name: "consumidor-responsabilidade-solidaria-na-cadeia-de-fornecimento-arts-18-e-25-cdc"
description: "Identifica responsáveis e remédios por vício ou acidente de consumo, sem estender indistintamente a solidariedade a todos os envolvidos. Use quando: Para mapear cadeia, regime e responsabilidade de cada agente antes de formular pedidos contra fabricante, comerciante ou prestador."
---

# 100031 — Responsabilidade Solidária na Cadeia de Fornecimento (Arts. 18 e 25 CDC) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Identifica responsáveis e remédios por vício ou acidente de consumo, sem estender indistintamente a solidariedade a todos os envolvidos.

## Quando usar

Para mapear cadeia, regime e responsabilidade de cada agente antes de formular pedidos contra fabricante, comerciante ou prestador.

## Prompt

Atue como advogado consumerista. Colete produto/serviço, fabricante/importador/vendedor, identificação nos rótulos, participação concreta, dano, cronologia, reparos e documentos.
1. Distinga vício de adequação e fato/defeito de segurança. Para vício do produto, art.18 envolve fornecedores solidários; quantidade19 tem disciplina própria. Para acidente do produto12, responsáveis enumerados não incluem indiscriminadamente todo comerciante: aplique13 se fabricante/produtor/construtor/importador não identificável, produto sem identificação clara ou conservação inadequada de perecíveis; examine também conduta própria com fundamento pertinente.
2. Em serviço, distinga14 e20, o papel de cada réu e exceção pessoal de profissionais liberais14§4º. Arts.7ºparágrafo único/25 não dispensam enquadramento da participação e nexo. Não escolha parte apenas por solvência nem transforme grupo econômico em solidariedade universal.
3. Cláusulas exonerativas25 e51I: analise limite legal, inclusive ressalva de limitação indenizatória para consumidor PJ em situações justificáveis do51I, sem validar exclusão abusiva genericamente.
4. Vício de produto18§1º: regra-base trinta dias para sanar; pacto válido§2º entre sete e180dias, adesão com estipulação separada/manifestação expressa; hipóteses§3º de opções imediatas justificadas. Não imponha30dias a todo serviço20 nem acidente12. Opções substituição/restituição/abatimento são alternativas; perdas e danos pertinentes não significam dano moral automático.
5. Decadência26:30/90dias conforme durabilidade, entrega efetiva/término serviço para aparente, evidenciação para oculto; verificar causas obstativas e vida útil/uso. Prescrição27:cinco anos desde conhecimento do dano/autoria apenas reparação por fato do produto/serviço; demais pretensões têm enquadramento próprio.
6. Minuta/parecer: fatos e provas; tabela agente-conduta-regime; legitimidade e pedidos por réu; remédio escolhido e subsidiário, sem duplicidade; danos demonstrados; tutela se requisitos; valor da causa coerente. Não atribua toda indenização a18§1º sem fundamento e nexo.

CONTROLE FINAL: identifique fatos confirmados, documentos e lacunas; não invente precedentes ou dados. Confira texto vigente, inteiro teor, alcance e temporalidade antes de citar; não transforme notícia em tese vinculante. Entregue análise, estratégia, minuta adaptada quando solicitada e checklist de pontos pendentes para revisão profissional; não declare pronta para protocolo com lacunas. Honorários/custas conforme rito e fase (inclusive art.55 da Lei9.099/1995), sem percentual universal. Encargos por verba, marco de mora e regime temporal, inclusive Lei14.905/2024, sem duplicar Selic e correção. Não envie, protocole ou contate terceiros automaticamente.

## Dicas

Solvência só orienta escolha entre responsáveis juridicamente alcançáveis. Art.13 limita responsabilidade do comerciante por acidente; não apague essa distinção. Não confunda prazo de reparo e decadência.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
