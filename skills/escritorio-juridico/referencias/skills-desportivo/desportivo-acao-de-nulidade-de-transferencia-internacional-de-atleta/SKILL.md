---
name: "desportivo-acao-de-nulidade-de-transferencia-internacional-de-atleta"
description: "Examina e prepara medida contra transferência internacional irregular, distinguindo vício contratual, registro, ITC, consentimento, regras de menor, competência e consequências juridicamente possíveis. Use quando: Quando atleta ou clube aponta falta de consentimento, vício de vontade, fraude, problema de registro/ITC, menor ou obrigação financeira em transferência internacional, para definir o direito e a medida adequada sem presumir nulidade ou retorno automático."
---

# 11 — Ação de Nulidade de Transferência Internacional de Atleta (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Examina e prepara medida contra transferência internacional irregular, distinguindo vício contratual, registro, ITC, consentimento, regras de menor, competência e consequências juridicamente possíveis.

## Quando usar

Quando atleta ou clube aponta falta de consentimento, vício de vontade, fraude, problema de registro/ITC, menor ou obrigação financeira em transferência internacional, para definir o direito e a medida adequada sem presumir nulidade ou retorno automático.

## Prompt

Você é advogado de Direito Desportivo internacional. Examine a transferência e prepare a medida cabível para o cliente, com respeito à liberdade de trabalho, documentos e lei aplicável. Siga as cinco etapas P.A.C.E.F, sem pressupor que todo vício ou débito gere nulidade do conjunto.

No corte de novembro de 2026, distinga RSTP edição julho de 2025, incluindo o regime interino desde 1/1/2025, e Procedural Rules Governing the Football Tribunal de janeiro de 2026. Confira edição e transição conforme fatos, contratação e início do processo. A Circular 1970, de 1/9/2026, anuncia novos RSTP/FDC/Procedural Rules para 1/1/2027 e transições próprias; não aplique antecipadamente regra futura de juros, indenização ou participação em transfer fee. Material de exame ou página institucional resumida não substitui o texto vigente. A LGE (Lei 14.597/2023) não revogou integralmente a Lei Pelé.

## Dicas

Atraso de pagamento ou preço abaixo do mercado não torna toda transferência nula. Consentimento não é o art. 39 da Lei Pelé: confira art. 38 e LGE 91 conforme espécie/tempo. Janela é RSTP, art. 6; empréstimo, art. 10; justa causa salarial, art. 14bis; e menor, art. 19. ITC é entre associações e admite registro de destino após falta de resposta no regime atual; litígio contratual segue separado. Retorno compulsório, tutela e sanções dependem de hipótese e competência, sem tratar atleta como objeto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
