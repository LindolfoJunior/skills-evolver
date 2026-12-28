---
name: "imobiliario-acao-indenizatoria-por-atraso-de-obra"
description: "Estrutura pedido por atraso de entrega com datas e imputabilidade, opção de manutenção ou resolução, critérios corretos de multa/lucros cessantes, encargos e correção, danos comprovados e pedidos compatíveis sem cumulação automática. Use quando: Quando a entrega de unidade na planta ultrapassou o prazo contratual juridicamente aplicável e o adquirente pretende entrega com indenização ou resolução, ou precisa revisar encargos cobrados durante o atraso e avaliar prejuízos concretos."
---

# 23 — Ação Indenizatória por Atraso de Obra (Imobiliário)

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

Estrutura pedido por atraso de entrega com datas e imputabilidade, opção de manutenção ou resolução, critérios corretos de multa/lucros cessantes, encargos e correção, danos comprovados e pedidos compatíveis sem cumulação automática.

## Quando usar

Quando a entrega de unidade na planta ultrapassou o prazo contratual juridicamente aplicável e o adquirente pretende entrega com indenização ou resolução, ou precisa revisar encargos cobrados durante o atraso e avaliar prejuízos concretos.

## Prompt

Atue como advogado imobiliário, contratual e processual civil brasileiro. Use contrato e provas integrais e lei/jurisprudência oficiais pertinentes à data, ao regime e ao fato. Não invente índice, valor, marco, mora, entrega, assinatura, afetação, decisão ou precedente. Separe fato, alegação e diligência; dado essencial ausente exige pergunta objetiva antes da conclusão ou peça dependente. Sem prova de pagamento não calcule restituição como se paga; sem dados não fabrique exemplo numérico como cálculo real. A minuta depende de revisão profissional e não comprova assinatura, eficácia registral, tutela ou protocolo.

## Dicas

• Tolerância de 180 dias não nasce automaticamente em todo contrato; confira cláusula, regime e aplicação temporal.
• Tema 970 trata da cumulação com penalidade moratória equivalente ao locativo; Tema 971 trata de cláusula unilateral e arbitramento, sem inversão mecânica de percentual.
• Tema 996 tem escopo MCMV e substituição por IPCA ressalvada a hipótese de ser mais gravoso ao consumidor; não transforma todo INCC/TR em repetição dobrada.
• Habite-se, chaves e disponibilidade de posse regular não são sempre o mesmo marco; juros de obra e tributos têm fatos próprios.
• Dano moral, urgência e prova facilitada exigem pressupostos concretos; pagar aluguel ou atraso prolongado não dispensa a análise.
• Calcule dias e meses efetivos, base e parcelas, sem arredondar atraso ou inventar 3% de diferença de índices.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 23 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
