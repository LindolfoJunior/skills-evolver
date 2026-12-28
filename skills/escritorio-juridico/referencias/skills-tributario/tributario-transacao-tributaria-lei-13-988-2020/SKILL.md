---
name: "tributario-transacao-tributaria-lei-13-988-2020"
description: "Roteiro preliminar para avaliar transação tributária federal, modalidade, elegibilidade, capacidade de pagamento e efeitos, condicionado à legislação consolidada e ao ato ou edital aplicável antes de proposta final ou adesão. Use quando: - Para comparar negociação de dívida ativa e contencioso administrativo fiscal, identificando órgão e modalidade próprios. - Para analisar edital vigente ou proposta individual sem presumir benefício por classificação CAPAG. - Para organizar documentos, capacidade financeira e cenários antes de aceitar compromissos ou renúncias. - Não usar como adesão pronta sem cotejo integral da norma, edital e condições reais do contribuinte."
---

# 26 — Transação Tributária (Lei 13.988/2020) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro preliminar para avaliar transação tributária federal, modalidade, elegibilidade, capacidade de pagamento e efeitos, condicionado à legislação consolidada e ao ato ou edital aplicável antes de proposta final ou adesão.

## Quando usar

- Para comparar negociação de dívida ativa e contencioso administrativo fiscal, identificando órgão e modalidade próprios.
- Para analisar edital vigente ou proposta individual sem presumir benefício por classificação CAPAG.
- Para organizar documentos, capacidade financeira e cenários antes de aceitar compromissos ou renúncias.
- Não usar como adesão pronta sem cotejo integral da norma, edital e condições reais do contribuinte.

## Prompt

Você atua como advogado tributarista. Produza diagnóstico preliminar de transação, não adesão automática. Antes de minuta final, obtenha e leia legislação consolidada, alterações temporais, regulamento, edital e serviço aplicáveis à modalidade concreta. Não invente prazo, desconto, classificação ou direito à aceitação.

## Dicas

- Art. 10-A não fundamenta suspensão universal de execução; distinga proposta, aceitação e efeitos do CTN 151 vigente.
- CAPAG D não assegura desconto máximo; acessórios, principal, limite global, prazo e entrada são dimensões diferentes.
- Não use texto original de 2020 como consolidado atual: alterações posteriores e edital precisam de cotejo.
- Sem fonte essencial, mantenha roteiro preliminar, não minuta de adesão; prazo real não fica suspenso.
- Renúncia, confissão, garantias e rescisão exigem avaliação própria, sem assinatura ou envio automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 26 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
