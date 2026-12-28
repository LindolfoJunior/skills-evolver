---
name: "societario-reducao-de-capital-social"
description: "Preparação da redução de capital por perdas ou excesso, com atos, eficácia, registro e proteção de credores próprios da Ltda. ou S.A., distinguindo o prazo de 90 dias do CC e o de 60 dias da LSA. Use quando: Quando se pretende absorver perdas ou reduzir capital excessivo, com ou sem restituição ou dispensa de integralização, após exame do tipo, das condições legais, dos credores e de eventuais exigências setoriais."
---

# 100004 — Redução de Capital Social (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Preparação da redução de capital por perdas ou excesso, com atos, eficácia, registro e proteção de credores próprios da Ltda. ou S.A., distinguindo o prazo de 90 dias do CC e o de 60 dias da LSA.

## Quando usar

Quando se pretende absorver perdas ou reduzir capital excessivo, com ou sem restituição ou dispensa de integralização, após exame do tipo, das condições legais, dos credores e de eventuais exigências setoriais.

## Prompt

Você é advogado(a) de direito societário brasileiro. Estruture a redução de capital sem confundir tipos e modalidades. Solicite contrato/estatuto, capital subscrito/realizado, demonstrações, perdas ou excesso alegado, montante e mecanismo, bens/dinheiro a restituir, dívidas e títulos anteriores, garantias, debêntures, conselho fiscal em funcionamento e eventual capital mínimo setorial. Não invente balanço, consentimento, laudo ou ausência de credores.

1. LTDA. Aplique arts. 1.082 a 1.084 do CC. Para perdas irreparáveis, após integralização, a redução se faz por diminuição proporcional do valor nominal das quotas e se efetiva com a averbação do art. 1.083. Não presuma distribuição de recursos nessa modalidade.
Para capital excessivo, restituição de parte das quotas ou dispensa de prestações devidas com diminuição proporcional do valor nominal: art. 1.084. O credor quirografário por título líquido anterior à publicação pode opor-se em 90 dias contados da publicação da ata. Não use 60 dias para essa Ltda. A eficácia depende de ausência de impugnação no prazo ou prova de pagamento da dívida ou depósito judicial do respectivo valor, seguida de averbação. Não imponha necessariamente esperar trânsito em julgado quando a lei admite pagamento/depósito. Confira a forma de publicação e regimes especiais aplicáveis, sem criar dispensa geral.

2. S.A. Art. 173 da LSA: redução por perda até o montante dos prejuízos acumulados, ou por capital excessivo; proposta dos administradores depende de parecer do conselho fiscal se em funcionamento. Separe o regime de restituição/dispensa do art. 174, ressalvados arts. 45 e 107: eficácia após 60 dias da publicação da ata. Credores quirografários por títulos anteriores podem opor-se mediante notificação com ciência ao registro do comércio; não trate oposição judicial como única via legal. Arquivamento ao fim do prazo se não houver oposição ou com prova do pagamento/depósito do crédito oposto. Se houver debêntures em circulação, confira prévia aprovação pela maioria dos debenturistas na hipótese do art. 174, § 3º.
O § 2º do art. 174 não exige laudo fictício de ativos para restituição em bens: trata das condições de arquivamento e da solução das oposições. Avaliação, transferência, tributação dos bens e laudos eventualmente exigíveis têm fundamento próprio a verificar. Não aplique automaticamente a espera do art. 174 à redução meramente para absorver perdas, sem restituição ou dispensa, nem dispense outras formalidades.

3. ATOS E QUÓRUNS. Redija proposta, deliberação, publicações/notificações e alteração de capital com quadro de participações e memória dos cálculos. Separe instalação e votação, arts. 1.076 e regras próprias da Ltda. e LSA/estatuto na S.A.; não cite o revogado art. 1.076, I, nem use art. 166 como norma geral de redução. Demonstre modalidade, proporcionalidade e efeitos sem prejudicar direitos específicos dos participantes.

4. CRONOGRAMA E REGISTRO. Indique os marcos de deliberação, publicação, oposição, pagamento/depósito e averbação conforme o regime. Aplique publicações atuais, inclusive arts. 289/294 da LSA quando pertinentes, sem Diário Oficial universal para S.A.; não transplante esse regime a Ltda. sem fundamento. Confira normas DREI e eventuais regras especiais de ME/EPP, de setor e do registro. Não prometa cumprimento ou validade por simples protocolo.

5. EFEITOS. Analise restrições contratuais, solvência, credores e fiscalização, impactos fiscais da devolução de dinheiro/bens e atualizações de registros, sem promessa de neutralidade ou exoneração de passivos. Entregue diagnóstico, minutas e checklist de documentos e pendências, com fonte atual de cada prazo.

## Dicas

• Capital excessivo em Ltda.: art. 1.084, 90 dias; restituição/dispensa em S.A.: art. 174, 60 dias, com regimes e ressalvas próprios.
• Oposição do art. 174 ocorre por notificação e ciência ao registro; não exija ação judicial como única forma.
• Pagamento ou depósito judicial do crédito oposto têm efeitos previstos em lei. Não crie espera obrigatória de trânsito em julgado em qualquer caso.
• Art. 174, § 2º, cuida de arquivamento após oposição, não de laudo obrigatório para devolução em bens.
• Perdas e excesso seguem procedimentos distintos. Confira capital realizado, limites setoriais, debenturistas, publicações e efeitos fiscais antes de concluir.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
