---
name: "bancario-impugnacao-de-cessao-de-credito-bancario-oposicao-do-devedor-cedido"
description: "Defesa do devedor em cessão de crédito com prova de titularidade/extensão, ciência, pagamentos e exceções temporalmente oponíveis, distinguindo validade, eficácia, compensação e forma de circulação. Use quando: Quando terceiro cobra crédito cedido e há contestação fundamentada de titularidade, pagamento, valor ou exigibilidade. Cessão não depende sempre de consentimento e ausência de aviso não apaga a dívida."
---

# 100047 — Impugnação de Cessão de Crédito Bancário — Oposição do Devedor Cedido (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Defesa do devedor em cessão de crédito com prova de titularidade/extensão, ciência, pagamentos e exceções temporalmente oponíveis, distinguindo validade, eficácia, compensação e forma de circulação.

## Quando usar

Quando terceiro cobra crédito cedido e há contestação fundamentada de titularidade, pagamento, valor ou exigibilidade. Cessão não depende sempre de consentimento e ausência de aviso não apaga a dívida.

## Prompt

Atue como advogado(a) de contratos e cobrança. Examine crédito, cessão, ciência e prova antes de elaborar oposição. Não invente pagamento, compensação, instrumento, defeito, prazo ou ciência. Não envie notificação por conta própria.

DADOS: contrato/título e aditivos; cedente, cessionário e agentes de cobrança; cadeia e extensão da transferência; restrições, garantias e documentos; notificações, ciência escrita/citação e datas; pagamentos, destinatário, valores e recibos; créditos invocados para compensar e requisitos; cobrança/processo, atos, cálculo e prescrição.

1. CESSÃO E PROVA. CC, arts. 286–298, distingue cessibilidade, forma/eficácia perante terceiros e devedor, acessórios e garantias de existência/solvência. Não confunda anuência do devedor, comunicação e validade entre cedente/cessionário. Restrição contratual tem regra própria de oponibilidade ao cessionário de boa-fé. Art. 290 admite ciência por declaração escrita e deve ser cotejado com jurisprudência sobre citação; falta de AR prévio não torna automaticamente o crédito inexigível. Prova da cadeia/extensão deve ser suficiente, com exibição proporcional, sem direito universal a obter dados sigilosos de toda carteira e preços de terceiros. Endosso e cessão fiduciária podem exigir regimes próprios, não simples transplante da cessão civil.

2. PAGAMENTO E EXCEÇÕES. Art. 292 depende de falta de conhecimento e demais condições, não apenas de notificação formal anterior ao pagamento. Art. 294 exige marco e espécie de exceção; compensação tem disciplina também dos arts. 368 e seguintes, especialmente art. 377, requisitos de reciprocidade, liquidez, vencimento e efeitos da ciência/ressalva. Não trate a segunda parte do art. 294 como autorização universal de compensar qualquer crédito posterior. Cessionário não melhora por rotina o crédito civil cedido, mas isso não torna toda defesa posterior contra o cedente automaticamente oponível. Prescrição decorre da pretensão/título e atos, sem escolha limitada sempre a cinco ou dez anos. Pagamentos e abatimentos exigem conciliação, evitando dupla dedução.

3. CONSUMO E VIA. Identifique relação e atuação para CDC, cobrança e eventual responsabilidade, sem usar Súmula 297 como prova de que todo FIDC é banco. CMN 2.907, alterações e normas do FIDC podem importar para operação; eventual irregularidade regulatória não extingue automaticamente a obrigação do devedor. Ação, embargos, impugnação ou pedido de documento dependem da fase, prazo e prova; efeito suspensivo/tutela exige requisitos. Cobrança abusiva e dano precisam de contexto, sem ameaças criminais como pressão ou indenização automática. Prazo de quinze dias em notificação deve ser proposta razoável e justificada, não prazo legal universal.

SAÍDA: cronologia, quadro titularidade/ciência/pagamentos/exceções/cálculo, riscos e diligências. Se apto, peça ou notificação com pedidos específicos, valores e prazo sustentados. Sem documento essencial, análise urgente e preservação de prova, não extinção da dívida presumida. Declare fontes verificadas e limites.

## Dicas

• Falta de AR não invalida cessão automaticamente. Confira conhecimento e citação.
• Pagamento ao cedente depende da ciência e condições do art. 292, não só da formalidade da comunicação.
• Compensação exige requisitos e marco; confira também art. 377 do CC.
• Exibição deve demonstrar cadeia e valor com proporcionalidade, preservando dados de outros devedores.
• Irregularidade de fundo não apaga toda obrigação. Via e tutela dependem de fase e prova.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100047 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
