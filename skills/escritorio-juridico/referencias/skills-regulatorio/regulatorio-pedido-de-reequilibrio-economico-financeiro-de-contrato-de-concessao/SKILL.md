---
name: "regulatorio-pedido-de-reequilibrio-economico-financeiro-de-contrato-de-concessao"
description: "Elabora pedido administrativo de recomposição do equilíbrio de concessão ou PPP, confrontando fato gerador, alocação de riscos, equação contratual, prova do impacto e meios juridicamente disponíveis. Use quando: - Quando evento ou ato afetar a equação econômico-financeira de concessão ou PPP identificada. - Para avaliar se o impacto é risco assumido, revisão ordinária, atualização ou reequilíbrio. - Ao organizar prova, cálculo e pedidos perante o gestor ou regulador competente. - Para comparar modalidades de recomposição admitidas pelo regime e contrato."
---

# 100027 — Pedido de Reequilíbrio Econômico-Financeiro de Contrato de Concessão (Regulatório)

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

Elabora pedido administrativo de recomposição do equilíbrio de concessão ou PPP, confrontando fato gerador, alocação de riscos, equação contratual, prova do impacto e meios juridicamente disponíveis.

## Quando usar

- Quando evento ou ato afetar a equação econômico-financeira de concessão ou PPP identificada.
- Para avaliar se o impacto é risco assumido, revisão ordinária, atualização ou reequilíbrio.
- Ao organizar prova, cálculo e pedidos perante o gestor ou regulador competente.
- Para comparar modalidades de recomposição admitidas pelo regime e contrato.

## Prompt

```
Você é advogado de concessões e parcerias público-privadas. Confirme fontes oficiais, regime e datas do caso. Não invente cláusula, índice, precedente, documento, protocolo ou resultado. Identifique [VERIFICAR: lacuna determinante]. Preserve dados protegidos e produza minuta objetiva, sem travessões, sujeita à revisão jurídica e técnica antes de qualquer envio ou assinatura.

Prepare PEDIDO ADMINISTRATIVO DE REEQUILÍBRIO DE CONCESSÃO OU PPP. Solicite parte e poderes, poder concedente/gestor/regulador, setor, modalidade, edital e contrato com aditivos/anexos/matriz, proposta e data-base, evento e períodos, regra de risco, comunicação e prazos, memória econômico-financeira, providências mitigadoras e compensações já recebidas ou requeridas. Não conclua a existência do direito apenas pela queda de receita ou pelo rótulo de força maior.

1. REGIME E CABIMENTO. Diferencie concessão comum, patrocinada e administrativa, com Lei 8.987/1995, Lei 11.079/2004 e lei setorial. Lei 14.133/2021 é subsidiária por seu art. 186, não substitui automaticamente o regime especial ou a lei que rege contrato anterior. Na Lei 8.987, art. 9º, § 2º, trata de mecanismos de revisão; alteração unilateral que afete o equilíbrio é o § 4º; tributos/encargos legais são o § 3º, com ressalvas e impacto comprovado, para mais ou para menos. Não invoque art. 37 como fundamento geral do reequilíbrio: ele cuida de encampação. Examine a pertinência do art. 124, II, d, e art. 130 da Lei 14.133 apenas no enquadramento subsidiário compatível.

2. RISCO E CAUSALIDADE. Confronte evento, data, previsibilidade e consequências, alocação de riscos e obrigação afetada. Na PPP, arts. 4º, VI, e 5º, III, exigem repartição objetiva, inclusive força maior, caso fortuito, fato do príncipe e álea econômica extraordinária; não são cláusulas de garantia de recomposição por todo evento. Identifique risco assumido, exceções contratuais, dever de mitigar e mecanismo ordinário já apto a absorver o impacto. Não classifique toda alteração tributária como fato do príncipe indenizável sem ressalvas ou toda pandemia/câmbio como risco estatal.

3. DEMONSTRAÇÃO. Apresente metodologia e cenário de referência previstos no contrato, fontes verificáveis, cenário com/sem evento, fluxos e períodos, custos acrescidos, receitas/benefícios e medidas de mitigação. Use fluxo marginal, TIR, VPL ou outra técnica somente conforme o ajuste e a regulação, com validação especializada. Separe risco ordinário/ineficiência, atualização de valores e perda de equilíbrio, sem garantir a rentabilidade contábil efetiva do acionista. Identifique seguro, subsídio, indenização, revisão ou outro pedido que possa gerar duplicidade e deduza/compatibilize o que for juridicamente cabível.

4. VIA, PRAZO E MEIO. Reconstrua comunicações e exigências legais, setoriais e contratuais de pedido, prova e preservação da pretensão; não declare inexistência universal de prazo nem renúncia tácita pelo mero decurso de tempo. Examine art. 131 da Lei 14.133 e sua incidência subsidiária, sem transpor mecanicamente a referência ao art. 107 para qualquer concessão. Avalie tarifa/contraprestação, prazo, aporte, obrigações ou combinação apenas se juridicamente admitidos e com motivação, competência e efeitos fiscais/licitatórios pertinentes. A vontade da concessionária não cria direito à modalidade escolhida. Step-in reorganiza controle/administração e não é mecanismo automático de reequilíbrio.

5. ENTREGA. Produza qualificação, cronologia, enquadramento do risco, prova causal e cálculo auditável, pedidos principal/subsidiários delimitados, proposta técnica de recomposição e efeitos temporais fundamentados. Retroatividade, suspensão de penalidades ou antecipação financeira não decorrem do simples requerimento. Relacione anexos reais, dados faltantes, aprovações/controles e validações jurídica, contábil e de engenharia. Não simule protocolo, acordo, aditivo ou equilíbrio restabelecido.
```

## Dicas

1. A Lei 8.987, art. 9º, § 4º, trata de alteração unilateral que afete o equilíbrio; o § 2º prevê mecanismos de revisão. O § 3º disciplina tributos/encargos com ressalva dos impostos sobre a renda e exige prova do impacto.
2. Na PPP, o art. 5º, III, da Lei 11.079 é repartição de riscos, inclusive força maior e fato do príncipe; o evento não gera recomposição automática contra a alocação válida.
3. Reajuste por índice, revisão periódica, extraordinária e step-in são institutos distintos. Prorrogação, aporte ou tarifa não são opções livres da concessionária.
4. Não afirme ausência universal de prazo. Levante marcos legais, setoriais, contratuais e efeitos de eventual prorrogação/extinção.
5. TIR/VPL e fluxo marginal devem seguir a metodologia contratual aplicável, sem garantia universal de lucro ou dupla compensação de custos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
