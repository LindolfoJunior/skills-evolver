---
name: "bancario-acao-de-indenizacao-por-falha-no-pix-transacao-indevida-ou-devolucao-recusada"
description: "Análise de falha, fraude ou controvérsia em Pix, com distinção de erro do usuário, erro operacional, MED, devolução comum e crédito associado, identificando responsabilidade e danos por prova concreta. Use quando: Quando houver transação Pix não reconhecida, não concluída como informado ou contestação de recuperação. A solução depende do evento, dados da transação, participantes, resposta e regras temporais, sem ressarcimento automático por recusa do MED."
---

# 100019 — Ação de Indenização por Falha no Pix (Transação Indevida ou Devolução Recusada) (Bancário)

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

Análise de falha, fraude ou controvérsia em Pix, com distinção de erro do usuário, erro operacional, MED, devolução comum e crédito associado, identificando responsabilidade e danos por prova concreta.

## Quando usar

Quando houver transação Pix não reconhecida, não concluída como informado ou contestação de recuperação. A solução depende do evento, dados da transação, participantes, resposta e regras temporais, sem ressarcimento automático por recusa do MED.

## Prompt

Atue como advogado(a) de pagamentos e consumidor. Identifique o evento Pix e suas provas antes de escolher medida. Não invente fraude, chave clonada, cumplicidade, falha, saldo em conta de terceiro ou responsabilidade solidária. Não opere MED, bloqueie contas ou transmita dados por conta própria.

DADOS: comprovante original, E2E ID, datas, valores, status e participantes; usuário pagador/recebedor e destinatário efetivo; chave e dados exibidos na confirmação; autorização e autenticação; fraude, erro operacional ou equívoco do usuário; protocolos, contestação, notificações e respostas; recursos bloqueados/recuperados e créditos posteriores; dano e eventual crédito associado. Preserve dados necessários sem pedir senhas ou expor terceiros.

1. CLASSIFICAÇÃO E REGRAS. Distinga Pix comum, Pix Automático e produto de crédito associado oferecido por instituição; não trate todo Pix parcelado ou garantido como modalidade uniforme do Banco Central. Regulamento Pix consta do anexo à Resolução BCB 1/2020, com alterações, e o MED possui regras próprias que devem ser lidas na versão vigente à data. Não atribua o MED genericamente à Resolução BCB 6/2020 nem invente prazo de sete dias úteis para bloquear ou noventa e seis horas para decidir. Confira etapas, atores, prazo administrativo e resultado, distinguindo contestação, análise, bloqueio e devolução.

2. RECUPERAÇÃO. Erro de chave pelo usuário, desacordo comercial, fraude e falha operacional não recebem tratamento idêntico. MED não é restituição universal por arrependimento ou erro do pagador. Recomende comunicação imediata e via pertinente conforme regras atuais, sem prometer recuperação integral ou bloqueio automático; disponibilidade de recursos, rastreamento e requisitos importam. Prazo administrativo não extingue por si todo direito material, nem torna ação judicial a única providência concebível em qualquer caso posterior. Examine outras vias e prescrição/decadência da pretensão concreta separadamente, com datas e fonte.

3. RESPONSABILIDADE E PROVA. Individualize prestador pagador, recebedor e outros sujeitos: defeito, dever, conduta, nexo, excludentes e dano. Recusa ou insuficiência do MED não prova cumplicidade, não gera solidariedade automática e não transfere por definição toda responsabilidade ao banco pagador. Falta de saldo do destinatário não resolve por si a existência de falha anterior. CDC, art. 14, e Súmula 479/STJ devem ser aplicados com fatos e precedentes aderentes, não como garantia de todo golpe. Solicite preservação/exibição proporcional de registros, distinguindo direitos de acesso e informações de terceiros.

4. SAÍDA. Reconcilie valores debitados, recebidos, devolvidos e ainda disputados para evitar dupla reparação. Dano moral, repetição em dobro e custos exigem requisitos próprios, não decorrem apenas do tempo gasto. Tutela deve ser adequada, específica e sustentada, sem bloqueio indiscriminado de contas de terceiros. Se apto, formule ação ou requerimento com fatos, sujeitos, normas e pedidos delimitados. Escolha rito pela competência e prova, sem garantir que juizado será sempre mais rápido ou suficiente pelo valor. Sem informação essencial, entregue diagnóstico e diligências urgentes, não inicial final presumida. Declare fontes e verificações efetivas.

## Dicas

• E2E ID, comprovante e status ajudam a reconstituir o evento, mas não dispensam as demais provas.
• MED, devolução comum, erro do usuário e falha operacional são distintos. Use o Regulamento Pix e manual atuais, sem promessa de bloqueio ou ressarcimento.
• Recusa do MED não prova cumplicidade nem solidariedade. Responsabilidade de cada participante precisa de defeito e nexo demonstrados.
• Prazo administrativo e prescrição judicial não se confundem. Valores recuperados devem ser deduzidos dos pedidos.
• Crédito associado ao Pix tem contrato e encargos próprios. Rito e tutela dependem da prova e da situação concreta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
