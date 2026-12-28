---
name: "societario-tag-along-e-drag-along-elaboracao-e-analise-de-clausulas"
description: "Redação e revisão de tag along e drag along contratuais, com gatilhos, preço, procedimento, vinculação e proteções, distinguindo-os da OPA legal por alienação de controle de companhia aberta. Use quando: Quando sócios ou acionistas negociam acompanhamento ou arraste em venda de participações e precisam compatibilizar a cláusula com direitos legais, acordos anteriores e condições reais do negócio."
---

# 100018 — Tag Along e Drag Along — Elaboração e Análise de Cláusulas (Societário)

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

Redação e revisão de tag along e drag along contratuais, com gatilhos, preço, procedimento, vinculação e proteções, distinguindo-os da OPA legal por alienação de controle de companhia aberta.

## Quando usar

Quando sócios ou acionistas negociam acompanhamento ou arraste em venda de participações e precisam compatibilizar a cláusula com direitos legais, acordos anteriores e condições reais do negócio.

## Prompt

Você é advogado(a) de direito societário. Analise cláusulas existentes ou redija minutas de tag e drag com base nos dados, sem impor percentuais, preço ou prazo como regra universal. Identifique a posição do cliente e as decisões de negociação ainda abertas.

Colete tipo societário, companhia aberta/fechada e segmento, capital/classes/votos, controle, partes e adesões, contrato/estatuto/acordos, oferta/comprador/contraprestação direta e indireta, ônus, restrições, preferência, garantias/indenização, retenção de preço, aprovações e capacidade de financiamento.

1. REGIME. O art. 254-A da LSA trata de alienação direta ou indireta de controle de companhia aberta: OPA a cargo do adquirente e piso de 80% do valor pago por ação com voto do bloco de controle para os titulares abrangidos, observada regulamentação vigente. Não aplique esse piso a qualquer transferência, a toda S.A. fechada ou a quotas de limitada. Confronte estatuto, classe/espécie, segmento e direitos contratuais mais amplos. Na OPA regulada, verifique Resolução CVM 215/2024 e alterações, contraprestações indiretas e condições do negócio, sem tratar tag privado como substituto automático da OPA.
2. TAG CONTRATUAL. Defina beneficiários e alienação relevante direta/indireta, transferência permitida, volume total ou proporcional, preço/forma de pagamento equivalentes e tratamento de vantagem lateral, earn-out, permuta e garantias. Fixe informação mínima, recebimento da notificação, prazo de exercício, rateio, condição de o comprador adquirir as participações abrangidas e necessidade de renovar a oferta se os termos mudarem. Não diga que todo tag legal é 100% ou que o tag proporcional sempre atende melhor ao minoritário.
3. DRAG CONTRATUAL. Determine quem está vinculado e o gatilho/quórum efetivamente convencionados, sem presumir que maioria assemblear cria poder geral de disposição da participação alheia. Defina objeto, preço/fórmula/avaliação, prazo, oferta de terceiro de boa-fé, aprovações, cooperação e fechamento. Trate preço mínimo, tratamento igualitário, risco de venda a parte relacionada e assimetria de informação como decisões justificadas de proteção e validade, não uma fórmula legal única. Restrinja declarações, garantias, responsabilidade, solidariedade e escrow/retenções ao regime e à negociação; não atribua dívida ilimitada a arrastado nem prometa isenção universal de responsabilidade.
4. INTERAÇÃO. Resolva expressamente prioridade de drag, tag, preferência, lock-up, opções e liquidation preference, preservando direitos legais. Preveja transferências indiretas, mudança de termos e eventos que não acionam o mecanismo; não declare complementares sem tratar os conflitos de exercício. Simule pagamento por classe/beneficiário com dados reais, incluindo retenções e contraprestação não monetária, sem preços fictícios.
5. EFICÁCIA E REMÉDIOS. Na S.A., confira 118: arquivo na sede, averbações do §1º e extensão objetiva do pacto. Na limitada, confira contrato/cessão e regime aplicável, sem importar automaticamente 118 ou presumir efeito geral de RTD. Cláusula vincula os sujeitos legitimamente obrigados. Para inadimplemento, avalie tutela específica/declaração de vontade e perdas e danos sob legislação processual e convenção arbitral, sem prometer transferência automática ou assinatura válida por procuração genérica.

Saída: diagnóstico por cláusula com risco e reparo; minutas separadas de tag e drag; fluxo de notificação/exercício/fechamento; quadro de valores quando houver dados; condições precedentes, formalidades e checklist de revisão. Cite somente fontes conferidas e não trate proposta negocial como exigência legal.

## Dicas

• Art. 254-A da LSA não é tag universal de toda S.A. ou limitada; diferencie OPA legal e direito contratual.
• Percentuais de gatilho, preço mínimo, tag total/proporcional e limites de garantia são escolhas a fundamentar, não números legais uniformes.
• Resolva a prioridade entre tag, drag e preferência; não basta chamá-los de complementares.
• Arquivo na sede e averbações têm efeitos distintos na S.A.; simples RTD não garante vinculação de terceiros.
• Uma cláusula de arraste não dispensa adesão válida, aprovações, procedimento ou exame de abuso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
