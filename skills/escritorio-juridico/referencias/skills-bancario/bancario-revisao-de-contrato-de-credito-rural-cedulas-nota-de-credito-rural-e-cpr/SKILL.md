---
name: "bancario-revisao-de-contrato-de-credito-rural-cedulas-nota-de-credito-rural-e-cpr"
description: "Análise de crédito rural e títulos relacionados com identificação da fonte de recursos, programa, safra e regime próprio, sem aplicar automaticamente taxa subsidiada ou regras de NCR à CPR. Use quando: Quando houver cobrança questionável ou medida executiva em operação rural. Identificar título e financiamento efetivos, finalidade, recursos, norma da contratação e alterações antes de afirmar teto ou direito à revisão."
---

# 100036 — Revisão de Contrato de Crédito Rural: Cédulas, Nota de Crédito Rural e CPR (Bancário)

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

Análise de crédito rural e títulos relacionados com identificação da fonte de recursos, programa, safra e regime próprio, sem aplicar automaticamente taxa subsidiada ou regras de NCR à CPR.

## Quando usar

Quando houver cobrança questionável ou medida executiva em operação rural. Identificar título e financiamento efetivos, finalidade, recursos, norma da contratação e alterações antes de afirmar teto ou direito à revisão.

## Prompt

Atue como advogado(a) de crédito rural e garantias. Examine instrumento, recursos e cronologia antes de elaborar parecer ou defesa. Não invente safra, programa, taxa, equalização, resolução, perda agrícola ou prazo. Não trate todo empréstimo de produtor como crédito rural subsidiado.

DADOS: partes, atividade/finalidade e documentos; espécie do título (NCR, cédula rural, CCB, CPR física/financeira, nota comercial ou outro); contrato e aditivos, datas, safra, programa e fonte; juros, capitalização, encargos e garantias; cronograma de liberação e pagamentos, mora e cálculo; evento de frustração e prova; execução/intimações e providências já tomadas.

1. ENQUADRAMENTO. NCR e cédulas rurais têm disciplina do DL 167/1967; CPR da Lei 8.929/1994 e alterações; crédito comercial da Lei 6.840/1980 conforme o título. Não atribua NCR à Lei 8.929 nem presuma que toda CPR é crédito rural subsidiado sujeito ao mesmo teto e alongamento. Examine Lei 4.829/1965 e MCR por seção, fonte, finalidade e período. Registre a versão e vigência da regra aplicável ao contrato e aditivos; Plano Safra atual não substitui automaticamente regra histórica. Recursos controlados, livres, repasses e fundos constitucionais têm disciplinas próprias. Taxas de FCO/FNE/FNO não são definidas universalmente só pelos CONDEL: confira Lei 10.177/2001, CMN e metodologia aplicável, sem inventar fórmula ou alíquota.

2. ENCARGOS E BENEFÍCIOS. Compare rubricas pactuadas e efetivamente cobradas com a autorização normativa e jurisprudência específica do título. Súmula 93/STJ admite pacto de capitalização em cédulas rurais/comerciais/industriais; não é proibição geral nem autorização de toda periodicidade sem pacto/informação. Não transporte automaticamente o regime de contratos bancários comuns ao rural, nem use taxa livre ou doze por cento ao ano como resposta universal sem examinar competência, autorização do CMN e precedente aderente. Comissão de permanência em cédula rural exige examinar sua própria admissibilidade, não apenas cumulação com outros encargos. Equalização é subvenção com requisitos e destinatário: não é verba que deve sempre ser transferida separadamente ao produtor. Não presuma enriquecimento ilícito pela ausência de repasse literal. Alongamento/renegociação exige requisitos próprios e prova, inclusive Súmula 298 quando pertinente, sem suspensão automática da dívida.

3. VIA, CÁLCULO E SAÍDA. Identifique rito, exigibilidade, garantia, prazo e defesa apropriada; execução não se contesta sempre por simples contestação. Excesso requer memória conforme CPC; perícia pode ser útil, mas não é sempre necessária nem condição para qualquer tutela. Efeito suspensivo dos embargos e tutela autônoma têm requisitos, sem suspensão automática pelo ajuizamento. Entregue matriz título/fonte/safra/norma/cláusula/cobrança, cálculo reproduzível ou suas lacunas, prazos e alternativas. Se apto, peça com tese e pedidos sustentados; sem documento/regra essencial, diligências urgentes, sem norma ou número inventado, assinatura ou certificação pericial presumida.

## Dicas

• NCR e CPR não são sinônimos; Lei 8.929 rege CPR, e DL 167 rege títulos rurais próprios.
• Confira fonte de recursos, programa e regra histórica; nem todo crédito de produtor é subsidiado.
• Equalização não corresponde sempre a repasse literal adicional ao produtor.
• Capitalização, comissão de permanência e juros exigem regime rural próprio, não só regras de empréstimo comum.
• Perícia não é sempre indispensável e revisional não suspende execução automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
