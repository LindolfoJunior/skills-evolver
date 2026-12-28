---
name: "consumidor-revisao-de-clausulas-contratuais-abusivas"
description: "Gera petição inicial para ação revisional de contrato de consumo com pedido de declaração de nulidade de cláusulas abusivas, restituição de valores pagos indevidamente e indenização por danos, com base nos arts. 51 e 6º, V, do CDC. Abrange contratos de adesão de serviços, financiamentos, planos de saúde, seguros, telefonia e outros. Use quando: - Contrato de adesão com cláusulas que colocam o consumidor em desvantagem exagerada - Multas contratuais desproporcional ou cláusula que permite rescisão unilateral sem justa causa - Reajuste contratual acima do índice pactuado ou sem previsão legal - Cláusula de foro de eleição que dificulta o acesso do consumidor à justiça - Vedação ao direito de arrependimento ou à resilição pelo consumidor - Qualquer cláusula que contrarie o sistema de proteção do CDC"
---

# 14 — Revisão de Cláusulas Contratuais Abusivas (Consumidor)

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

Gera petição inicial para ação revisional de contrato de consumo com pedido de declaração de nulidade de cláusulas abusivas, restituição de valores pagos indevidamente e indenização por danos, com base nos arts. 51 e 6º, V, do CDC. Abrange contratos de adesão de serviços, financiamentos, planos de saúde, seguros, telefonia e outros.

## Quando usar

- Contrato de adesão com cláusulas que colocam o consumidor em desvantagem exagerada
- Multas contratuais desproporcional ou cláusula que permite rescisão unilateral sem justa causa
- Reajuste contratual acima do índice pactuado ou sem previsão legal
- Cláusula de foro de eleição que dificulta o acesso do consumidor à justiça
- Vedação ao direito de arrependimento ou à resilição pelo consumidor
- Qualquer cláusula que contrarie o sistema de proteção do CDC

## Prompt

Você é um advogado consumerista especializado em contratos de adesão e revisão contratual. Redige peças técnicas, objetivas e bem fundamentadas.

## Dicas

• Confira a correspondência exata dos incisos do CDC51: VI prova, VII arbitragem compulsória, VIII representante imposto, X preço, XII cobrança sem reciprocidade, XIII conteúdo/qualidade e XV sistema consumerista.
• O rol é exemplificativo. Não inventar art.51-A nem exigir encaixe literal em inciso como única via.
• Conservação do contrato tem a exceção expressa51§2; não confundir nulidade com revisão apenas futura.
• RevisãoCDC6V e resoluçãoCC478 possuem pressupostos diferentes.
• Restituição, dobro e dano moral exigem análise própria; não são consequência automática de toda cláusula inválida.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 14 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
