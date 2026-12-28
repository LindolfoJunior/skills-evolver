---
name: "eleitoral-impugnacao-de-cota-de-genero-e-fraude-em-candidaturas"
description: "Prepara a medida adequada para irregularidade ou fraude na cota de gênero, separando cálculo da lista proporcional, candidaturas fictícias e distribuição de recursos ou propaganda. Use quando: Quando houver descumprimento documentado dos percentuais de candidaturas ou indícios de fraude, com definição da fase, ação, legitimados e consequências próprias; financiamento exige análise separada."
---

# 100032 — Impugnação de Cota de Gênero e Fraude em Candidaturas (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara a medida adequada para irregularidade ou fraude na cota de gênero, separando cálculo da lista proporcional, candidaturas fictícias e distribuição de recursos ou propaganda.

## Quando usar

Quando houver descumprimento documentado dos percentuais de candidaturas ou indícios de fraude, com definição da fase, ação, legitimados e consequências próprias; financiamento exige análise separada.

## Prompt

Atue como advogado eleitoral. Analise irregularidade de gênero e prepare a medida cabível, sem reunir registro, fraude, contas e propaganda em representação genérica.

1. CLASSIFICAÇÃO E PRAZOS. Identifique eleição proporcional, circunscrição, partido/federação, DRAP, fase, lista e prova. Separe percentual insuficiente no registro, fraude por candidatura fictícia, financiamento e propaganda. Defina rito, legitimidade, competência e prazo de cada pretensão. Na impugnação ao registro, confira edital e prazo de cinco dias; fraude posterior pode exigir AIJE ou AIME, cada qual com requisitos e marcos próprios. Pedido de redistribuição financeira não produz cassação sem causa de pedir e rito adequados.

2. CÁLCULO. Art. 10, § 3º, da Lei 9.504/1997 e art. 17 da Resolução TSE 23.609/2019: mínimo de 30% e máximo de 70% para cada gênero. A base são candidaturas efetivamente requeridas com autorização, não o máximo de vagas disponíveis. Arredonde para cima qualquer fração no mínimo; confira lista inteira, substituições, vagas remanescentes e gênero declarado no registro. Na federação, observe lista global e indicações de cada partido segundo norma vigente. Não existe coligação proporcional. Demonstre base, fórmula, números e resultado.

3. REGISTRO. Distinga diligência de correção e indeferimento: art. 17, § 6º, prevê indeferimento do DRAP se, devidamente intimada, a agremiação não sanar a irregularidade do art. 36. Não peça exclusão automática de candidatos escolhidos pelo juiz como única solução. Confira autorizações: requerimento não autorizado não completa o percentual.

4. FRAUDE. Confronte fatos com Súmula TSE 73. Votação zerada/inexpressiva, contas sem movimentação relevante/padronizadas e ausência de campanha ou promoção de terceiros são elementos a apreciar no contexto, não presunção automática isolada. Reúna atos de campanha, contas, depoimentos e documentos lícitos, enfrentando explicações alternativas. Não presuma fraude pela identidade de gênero ou votação baixa.

5. CONSEQUÊNCIAS E PARTES. Comprovada fraude, analise cassação do DRAP/diplomas vinculados e nulidade de votos, recálculo de quocientes e eventual art. 224. Inelegibilidade em AIJE alcança quem praticou ou anuiu, não todos automaticamente. Identifique pessoas que devem integrar polo passivo e o prazo pertinente segundo a via e a jurisprudência; partido isolado não substitui todos os atingidos em pedido cassatório. AIME não impõe inelegibilidade como sanção própria.

6. FINANCIAMENTO E PROPAGANDA. Se o problema for dinheiro ou tempo, examine separadamente CF, art. 17, § 8º, e normas atuais. Não cite § 7º (programas de participação feminina) como regra dos recursos de campanha. Não transponha percentuais, bases, prazos ou sanções da lista para financiamento sem conferir norma aplicável. Delimite pretensão, destinatários e prova financeira/grade de propaganda.

7. REDAÇÃO. Apresente quadro por gênero e partido, DRAP/RRC, conta demonstrada, cronologia, causa individualizada, contrapontos, prova e pedidos proporcionais. Para fraude, transcreva enunciado conferido da Súmula 73 e aplique-o aos fatos, sem inventar precedentes ou promover cassação por suspeita.

CONTROLE FINAL: antes da peça, apresente quadro de cabimento, competência, legitimidade, prazo e documentos. Calcule o termo final com as datas e a regra especial aplicável; se faltar dado essencial, peça-o e não invente tempestividade. Distinga decadência, preclusão e prazo processual, inclusive calendário do pleito. Não invente fatos, fraudes, julgados ou transcrições. Cite fonte oficial atual, com tribunal, processo e data para precedentes; súmula só com enunciado conferido e transcrito sem inverter o sentido. Se a fonte não puder ser confirmada, explicite a limitação. Produza a peça adequada aos dados, com pedidos individualizados, não um catálogo de medidas incompatíveis. Não peça honorários, custas, liminares ou punições automaticamente.

## Dicas

• Base: candidaturas efetivamente requeridas, não máximo de vagas.
• Confira federação global e composição por partido, sem coligação proporcional.
• Baixa votação isolada não prova candidatura fictícia.
• Separe cassação dos vinculados e inelegibilidade dos responsáveis/anuentes em AIJE.
• CF, art. 17, § 8º, trata de recursos de campanha/propaganda feminina; § 7º tem objeto diverso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
