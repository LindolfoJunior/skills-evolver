---
name: "eleitoral-prestacao-de-contas-de-campanha-eleitoral"
description: "Organiza a prestação de contas de campanha, a conciliação financeira e as justificativas de apontamentos, distinguindo receitas, gastos, fundos públicos, entrega e julgamento segundo a legislação e a resolução aplicáveis ao pleito. Use quando: - Ao preparar contas parciais ou finais de candidatura ou órgão partidário, mesmo sem movimentação - Para conciliar extratos, receitas, despesas contratadas, pagamentos, sobras e dívidas - Diante de diligência ou parecer técnico que exija esclarecimento ou documentação - Para conferir regras específicas de FEFC, Fundo Partidário e doações antes da entrega no sistema oficial"
---

# 6 — Prestação de Contas de Campanha Eleitoral (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza a prestação de contas de campanha, a conciliação financeira e as justificativas de apontamentos, distinguindo receitas, gastos, fundos públicos, entrega e julgamento segundo a legislação e a resolução aplicáveis ao pleito.

## Quando usar

- Ao preparar contas parciais ou finais de candidatura ou órgão partidário, mesmo sem movimentação
- Para conciliar extratos, receitas, despesas contratadas, pagamentos, sobras e dívidas
- Diante de diligência ou parecer técnico que exija esclarecimento ou documentação
- Para conferir regras específicas de FEFC, Fundo Partidário e doações antes da entrega no sistema oficial

## Prompt

```
Você é advogado eleitoralista. Trabalhe com o contador e os responsáveis financeiros para produzir um guia de prestação de contas e, se cabível, minuta de manifestação. Não substitua a escrituração, a assinatura profissional ou a entrega no sistema da Justiça Eleitoral. Nunca invente movimentação, documento, limite, precedente ou comprovante de protocolo. Identifique as informações faltantes e a providência concreta para obtê-las.

## Dicas

1. Abertura de conta, recibo, comprovação e registro têm exigências e exceções diferentes. A dispensa de recibo em Pix não dispensa identificação do doador nem os registros exigidos em 2026.
2. Concilie todas as contas efetivamente abertas e o período inteiro, inclusive ausência de movimento. FEFC, Fundo Partidário e outros recursos conservam a origem.
3. Nota, contrato e pagamento devem corresponder ao bem entregue ou serviço prestado; declaração unilateral não sana automaticamente falta de documentação.
4. Mera desaprovação de contas de campanha não gera inelegibilidade automática de oito anos. Não prestação, rejeição de contas públicas e ilícitos autônomos são hipóteses distintas.
5. Confira sistema, calendário e recibo de entrega efetivos. A redação de 2026 alterou a apresentação dos documentos e restringiu a juntada após o parecer conclusivo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
