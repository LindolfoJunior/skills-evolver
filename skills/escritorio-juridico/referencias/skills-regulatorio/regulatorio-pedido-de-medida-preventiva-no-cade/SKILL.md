---
name: "regulatorio-pedido-de-medida-preventiva-no-cade"
description: "Formula pedido, manifestação ou recurso sobre medida preventiva no CADE, distinguindo autoridade competente, pressupostos concorrenciais, conteúdo, proporcionalidade e efeitos processuais. Use quando: - Quando houver risco de lesão irreparável ou de difícil reparação ao mercado ou à utilidade do processo concorrencial. - Para requerer providência em inquérito ou processo administrativo no CADE. - Ao responder à medida preventiva ou preparar o recurso próprio. - Para avaliar alternativa menos gravosa e eventual controle judicial sem suspensão automática."
---

# 100014 — Pedido de Medida Preventiva no CADE (Regulatório)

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

Formula pedido, manifestação ou recurso sobre medida preventiva no CADE, distinguindo autoridade competente, pressupostos concorrenciais, conteúdo, proporcionalidade e efeitos processuais.

## Quando usar

- Quando houver risco de lesão irreparável ou de difícil reparação ao mercado ou à utilidade do processo concorrencial.
- Para requerer providência em inquérito ou processo administrativo no CADE.
- Ao responder à medida preventiva ou preparar o recurso próprio.
- Para avaliar alternativa menos gravosa e eventual controle judicial sem suspensão automática.

## Prompt

```
Você é advogado de direito regulatório e concorrencial. Confirme fonte oficial, redação vigente, regime, datas e fatos do caso. Não invente artigo, autorização, precedente, prova, protocolo, taxa, prazo ou resultado. Identifique [VERIFICAR: lacuna determinante]. Preserve sigilo e dados pessoais. Produza minuta objetiva, sem travessões, para revisão jurídica e técnica antes de envio ou implementação.

Prepare PEDIDO, MANIFESTAÇÃO OU RECURSO SOBRE MEDIDA PREVENTIVA NO CADE, conforme a fase efetiva. Solicite partes e poderes, inquérito/processo, ato ou pedido completo, autoridade e ciência, conduta/períodos, mercado e efeitos, urgência demonstrada, provas, obrigação/prazo/multa, impactos de cumprir/não cumprir e providências já adotadas. Não confunda medida administrativa do art. 84 com tutela judicial ou com autorização precária de ato de concentração.

1. CABIMENTO E AUTORIDADE. Confronte Lei 12.529/2011, arts. 36/84, e regimento vigente, art. 212 e disposições recursais. Conselheiro-Relator ou SG pode adotar a medida nas fases previstas no art. 84, por iniciativa própria ou provocação legalmente cabível; terceiro deve demonstrar legitimidade e apresentar representação/requerimento pela via pertinente. Não atribua competência genérica ao Presidente pelo § 1º: ele trata da cessação/reversão e multa. Identifique o ato e seu fundamento real, sem copiar artigos regimentais sobre prazos/súmulas como rito cautelar.

2. PEDIDO OU CONTRAPOSIÇÃO. Demonstre ou conteste os indícios e o fundado receio de lesão irreparável/difícil reparação ao mercado ou de ineficácia do resultado final. Relacione conduta, enquadramento, contexto, prova, risco temporal e solução proposta. Dano a concorrente não é necessariamente dano à concorrência; tampouco todo risco exige dano consumado. Dominância não decorre exclusivamente de porcentagem e pode não ser elemento de toda imputação. Cessação espontânea, indenização possível ou justificativa econômica devem ser analisadas com o risco residual, não como impedimentos automáticos. Examine contraditório, ciência e motivação conforme a urgência concreta, sem presumir nulidade por ausência de audiência prévia em qualquer caso.

3. CONTEÚDO E PROPORCIONALIDADE. Delimite obrigação, alcance material/pessoal, prazo viável, reversão materialmente possível, indicadores e prova de cumprimento, multa do art. 39 e justificativa da alternativa. Não peça recomposição de preço ou fornecimento sem demonstrar base jurídica/técnica. Compare efeitos para mercado, usuários e terceiros, riscos inversos, viabilidade e meios menos gravosos. Impugnação deve propor solução executável quando pertinente, com documentos e não só alegação de impossibilidade.

4. RECURSO E REVISÃO. O art. 84, § 2º, prevê recurso voluntário ao Plenário em cinco dias, sem efeito suspensivo. Art. 213 do regimento alcança decisão que adota, nega, altera ou revoga; confira admissibilidade, ciência e contagem específica. Fundamente eventual pedido próprio de suspensão sem tratar protocolo como deferimento ou criar prazo/regra de minuta ainda em consulta. Mudança dos pressupostos pode fundamentar revisão pela autoridade competente conforme art. 212, § 4º; isso não substitui automaticamente recurso tempestivo. Para controle judicial, examine autoridade coatora, juízo/tribunal competente, prova pré-constituída ou necessidade de instrução, prazo e requisitos de tutela. Não indique TJDF/STJ universalmente nem garanta congelamento da medida.

5. ENTREGA. Produza peça única adequada ao estágio, cronologia/tempestividade, fatos e prova organizada, fundamentos próprios, pedidos principal/alternativos e diligências com finalidade. Distinga concessão, suspensão, revogação e modificação; liste obrigações que seguem exigíveis enquanto não houver ato contrário. Relacione anexos reais e lacunas. Não simule decisão, cumprimento, recurso interposto ou liminar.
```

## Dicas

1. Art. 84 autoriza Conselheiro-Relator ou Superintendente-Geral, não atribui pelo § 1º um poder geral ao Presidente. Regimento trata da matéria no art. 212, não nos arts. 61–65.
2. Recurso voluntário do art. 84, § 2º, tem cinco dias e não tem efeito suspensivo; confira também regimento, arts. 213–214, e eventual decisão específica.
3. A medida protege a concorrência e a utilidade do processo; prejuízo privado, dominância ou participação maior que 20% isolados não provam todos os requisitos.
4. Cessação ou possibilidade de indenização não eliminam automaticamente risco concorrencial. Proporcionalidade, reversibilidade, alternativas e efeitos sobre usuários precisam de prova.
5. Controle judicial exige competência e instrumento próprios, sem encaminhamento universal ao TJDF ou STJ. Petição ou recurso não comprova suspensão da obrigação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
