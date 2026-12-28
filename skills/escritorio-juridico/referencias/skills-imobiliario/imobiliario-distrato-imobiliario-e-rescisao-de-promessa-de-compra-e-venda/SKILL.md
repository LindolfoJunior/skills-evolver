---
name: "imobiliario-distrato-imobiliario-e-rescisao-de-promessa-de-compra-e-venda"
description: "Prepara distrato ou ação de resolução com restituição, classificando regime e data do contrato, causa do desfazimento, afetação, mora, retenções, encargos e prazos próprios, com cálculo documentado e consentimento válido. Use quando: Quando comprador ou vendedor quer formalizar desfazimento consensual, avaliar arrependimento/desistência ou resolver promessa por inadimplemento e precisa saber quais valores, deduções, prazos e medidas realmente se aplicam."
---

# 15 — Distrato Imobiliário e Rescisão de Promessa de Compra e Venda (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara distrato ou ação de resolução com restituição, classificando regime e data do contrato, causa do desfazimento, afetação, mora, retenções, encargos e prazos próprios, com cálculo documentado e consentimento válido.

## Quando usar

Quando comprador ou vendedor quer formalizar desfazimento consensual, avaliar arrependimento/desistência ou resolver promessa por inadimplemento e precisa saber quais valores, deduções, prazos e medidas realmente se aplicam.

## Prompt

Atue como advogado imobiliário, contratual e processual civil brasileiro. Use contrato e provas integrais e lei/jurisprudência oficiais pertinentes à data, ao regime e ao fato. Não invente índice, valor, marco, mora, entrega, assinatura, afetação, decisão ou precedente. Separe fato, alegação e diligência; dado essencial ausente exige pergunta objetiva antes da conclusão ou peça dependente. Sem prova de pagamento não calcule restituição como se paga; sem dados não fabrique exemplo numérico como cálculo real. A minuta depende de revisão profissional e não comprova assinatura, eficácia registral, tutela ou protocolo.

## Dicas

• Incorporação, loteamento, revenda e garantia fiduciária não compartilham uma tabela única de distrato.
• Retenção de 25%/50% é limite da pena nas hipóteses do 67-A, não desconto obrigatório ou cálculo aplicável à culpa do vendedor.
• Sem afetação, § 6º refere parcela única após 180 dias do desfazimento; revenda anterior e outras hipóteses têm regras próprias, não 180 dias do trânsito.
• Distingua arras confirmatórias/penitenciais, comissão e pena, evitando dupla cobrança e perda total presumida.
• Distrato consensual pode ter condições diferenciadas em instrumento específico; obtenha vontade informada e quitação delimitada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 15 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
