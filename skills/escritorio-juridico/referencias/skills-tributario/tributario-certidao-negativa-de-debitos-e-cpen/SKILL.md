---
name: "tributario-certidao-negativa-de-debitos-e-cpen"
description: "Gera pedido administrativo de expedição de Certidão Negativa de Débitos (CND) ou Certidão Positiva com Efeito de Negativa (CPEN), ou ainda impugnação de recusa indevida de expedição, com fundamentação no CTN, demonstração de regularidade fiscal e requerimento de prazo para a autoridade competente. Use quando: - Quando a empresa precisa de CND para participar de licitação, celebrar contrato com a Administração Pública ou obter financiamento - Para impugnar recusa indevida de expedição de CND por débito suspenso, prescrito ou inexistente - Para obter CPEN (certidão positiva com efeito de negativa) quando há parcelamento ativo, execução com garantia ou suspensão da exigibilidade - Quando o sistema da Receita ou da Fazenda apresenta débito que o contribuinte entende indevido ou já pago - Para corrigir impedimento indevido à certidão; distinguir débitos de irregularidade cadastral do CNPJ,..."
---

# 30 — Certidão Negativa de Débitos e CPEN (Tributário)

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

Gera pedido administrativo de expedição de Certidão Negativa de Débitos (CND) ou Certidão Positiva com Efeito de Negativa (CPEN), ou ainda impugnação de recusa indevida de expedição, com fundamentação no CTN, demonstração de regularidade fiscal e requerimento de prazo para a autoridade competente.

## Quando usar

- Quando a empresa precisa de CND para participar de licitação, celebrar contrato com a Administração Pública ou obter financiamento
- Para impugnar recusa indevida de expedição de CND por débito suspenso, prescrito ou inexistente
- Para obter CPEN (certidão positiva com efeito de negativa) quando há parcelamento ativo, execução com garantia ou suspensão da exigibilidade
- Quando o sistema da Receita ou da Fazenda apresenta débito que o contribuinte entende indevido ou já pago
- Para corrigir impedimento indevido à certidão; distinguir débitos de irregularidade cadastral do CNPJ, que exige procedimento próprio e não é sanada automaticamente pela CND/CPEN

## Prompt

```
Você é um advogado tributarista experiente em regularização fiscal e relacionamento com Fazendas Públicas. Redige pedidos administrativos objetivos, diretos e tecnicamente sólidos.

## Dicas

1. **Verifique antes de peticionar** — Consulte os canais oficiais da RFB/PGFN ou da Fazenda estadual/municipal competente e o relatório da situação fiscal para identificar exatamente qual débito está bloqueando a certidão.
2. **Verifique o cabimento da CPEN** — Conferir todos os créditos abrangidos pela certidão. As hipóteses do art. 206 incluem créditos não vencidos, cobrança executiva com penhora efetivada ou exigibilidade suspensa. Parcelamento e garantias devem preencher seus requisitos; simples oferta de bem ou petição não assegura emissão. CPEN válida tem os efeitos da CND.
3. **Mandado de segurança conforme requisitos** — A recusa e a urgência não bastam. Examinar direito líquido e certo com prova pré-constituída, autoridade e competência, prazo de 120 dias da ciência do ato (Lei 12.016/2009, art. 23) e requisitos da liminar. Não exigir esgotamento administrativo como condição geral de acesso ao Judiciário.
4. **Prazo legal** — O prazo de dez dias da entrada do requerimento está no art. 205, parágrafo único, do CTN. O art. 207 trata de dispensa de prova de quitação para evitar caducidade de direito, não de prazo de emissão.
5. **Pagamento ainda não refletido**: confronte o comprovante, a identificação do recolhimento e o relatório de pendências. Na RFB, siga o serviço atual de comprovação de regularidade e, quando necessário, peça liberação por processo digital com os documentos adequados. Na PGFN e nos demais entes, use o canal competente. Não prometa baixa imediata nem recomende novo pagamento de débito já quitado sem apurar a divergência.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 30 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
