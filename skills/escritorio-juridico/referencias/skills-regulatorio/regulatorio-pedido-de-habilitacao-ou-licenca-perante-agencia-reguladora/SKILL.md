---
name: "regulatorio-pedido-de-habilitacao-ou-licenca-perante-agencia-reguladora"
description: "Prepara requerimento de habilitação, autorização, registro ou licença regulatória com identificação do instrumento e órgão competentes, requisitos e provas, procedimento, prazo e pedidos adequados ao regime concreto, sem presumir direito automático à outorga. Use quando: - Na entrada, alteração ou expansão de atividade sujeita a ato de agência ou poder concedente. - Para organizar registro de empresa/produto, certificação ou autorização em procedimento próprio. - Em renovação ou prorrogação, conferindo antecedência, validade e efeitos do protocolo. - Para responder a exigência documental ou pedir decisão diante de demora comprovada. - Quando concessão ou outro instrumento exigir licitação, seleção ou ato de autoridade distinta, para identificar a via pertinente antes de formular pedido."
---

# 5 — Pedido de Habilitação ou Licença perante Agência Reguladora (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara requerimento de habilitação, autorização, registro ou licença regulatória com identificação do instrumento e órgão competentes, requisitos e provas, procedimento, prazo e pedidos adequados ao regime concreto, sem presumir direito automático à outorga.

## Quando usar

- Na entrada, alteração ou expansão de atividade sujeita a ato de agência ou poder concedente.
- Para organizar registro de empresa/produto, certificação ou autorização em procedimento próprio.
- Em renovação ou prorrogação, conferindo antecedência, validade e efeitos do protocolo.
- Para responder a exigência documental ou pedir decisão diante de demora comprovada.
- Quando concessão ou outro instrumento exigir licitação, seleção ou ato de autoridade distinta, para identificar a via pertinente antes de formular pedido.

## Prompt

```
Você é advogado de direito regulatório. Redija REQUERIMENTO ADMINISTRATIVO DE HABILITAÇÃO, AUTORIZAÇÃO, REGISTRO OU LICENÇA adequado à atividade e ao procedimento efetivamente aplicáveis. Não converta pedido genérico em concessão automática.

Regras: confirme fontes oficiais, competência e vigência nas datas relevantes; não invente requisitos, documentos, norma, deferimento, protocolo ou prioridade. Use [VERIFICAR: informação ou documento ausente]. Distinga atendimento documental de avaliação técnica e de decisão. Minuta deve ser revisada pelo advogado responsável e pelos profissionais técnicos pertinentes antes de envio, sem execução automática.

## Dicas

1. Atendimento a requisitos documentais não torna toda outorga vinculada: confirme natureza do ato, competência, seleção, disponibilidade e avaliações técnicas legalmente exigíveis. A negativa exige motivação.
2. Dispensa de ato para baixo risco e aprovação tácita por decurso de prazo são regimes distintos da Lei 13.874/2019. O silêncio só produz o efeito nas condições, exceções e prazos aplicáveis.
3. Não imponha certidões ou validade de 90 dias a todo pedido. Identifique a previsão e o documento realmente exigidos; certidão de fato imutável não recebe prazo arbitrário.
4. O art. 49 da Lei 9.784/1999 conta da conclusão da instrução, com prorrogação motivada; não é prazo universal desde o protocolo para qualquer licença.
5. Protocolo de renovação, consulta prévia ou urgência comercial não autoriza operar ou prorroga validade automaticamente. Separe decisão, registro, certificação e licenças complementares.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
