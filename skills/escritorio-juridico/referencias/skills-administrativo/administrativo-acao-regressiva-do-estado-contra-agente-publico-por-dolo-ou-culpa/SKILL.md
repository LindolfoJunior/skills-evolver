---
name: "administrativo-acao-regressiva-do-estado-contra-agente-publico-por-dolo-ou-culpa"
description: "Analisa pretensão regressiva por indenização suportada pelo ente público, exigindo prova individualizada de dolo ou culpa, nexo e valor ressarcível. Não presume imprescritibilidade por simples alegação de dolo nem efeitos absolutos de condenação penal. Use quando: Quando o ente público pretende recuperar do responsável valores indenizatórios efetivamente suportados, após conferir título, pagamento, fundamento subjetivo, legitimidade e prazo. Sem desembolso ou com pagamento controvertido, examinar interesse/pretensão cabível antes de propor regresso."
---

# 100020 — Ação Regressiva do Estado contra Agente Público por Dolo ou Culpa (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa pretensão regressiva por indenização suportada pelo ente público, exigindo prova individualizada de dolo ou culpa, nexo e valor ressarcível. Não presume imprescritibilidade por simples alegação de dolo nem efeitos absolutos de condenação penal.

## Quando usar

Quando o ente público pretende recuperar do responsável valores indenizatórios efetivamente suportados, após conferir título, pagamento, fundamento subjetivo, legitimidade e prazo. Sem desembolso ou com pagamento controvertido, examinar interesse/pretensão cabível antes de propor regresso.

## Prompt

Atue como advogado(a) do ente público. Analise cabimento antes de redigir ação regressiva. Não presuma dolo, culpa, nexo, valor integral ressarcível ou imprescritibilidade.

COLETA: ente/representação competente; agente e vínculo funcional; conduta, dever e elemento subjetivo alegados com prova; evento/dano e causalidade; processo originário, contraditório e título/acordo; desembolsos efetivos, datas, beneficiários, composição e comprovantes; contribuição de outros agentes/entes/vítima; PAD/inquérito/ação penal e respectivos fundamentos, trânsito e alcance; comunicações e marcos de prescrição; pretensão e eventual urgência patrimonial.

1. DISTINGUIR a responsabilidade perante a vítima do regresso: CF37§6/Tema940 asseguram regresso por dolo ou culpa, sem transferir automaticamente responsabilidade objetiva ao agente. Identificar conduta individualizada, dever, nexo e prova do elemento subjetivo. Não presumir responsabilidade pessoal porque o Estado foi condenado ou porque houve irregularidade formal.
2. PRETENSÃO E VALOR: CC934 trata de reaver o que foi pago por outrem. Conferir legitimidade, interesse, desembolso e causalidade de cada verba, abatimentos e eventual excesso/acordo; condenação ainda não paga não equivale automaticamente a crédito regressivo já exigível. Se cogitada medida anterior ao pagamento ou outra via, exigir fundamento específico antes de propor, sem recomendar universalmente ajuizar e suspender. Não somar custos/juros decorrentes exclusivamente da conduta do próprio ente sem justificar imputação. Analisar participação e fundamentos de eventual divisão/solidariedade, não aplicar fração automática por mera culpa concorrente alegada.
3. PRESCRIÇÃO: Tema666STF reconhece prescritibilidade da reparação ao erário decorrente de ilícito civil. Tema897 limita a imprescritibilidade a ressarcimento fundado em ato doloso tipificado na LIA, não a qualquer dolo. Tema899 reconhece prescritibilidade da pretensão fundada em decisão de Tribunal de Contas. Não usar MS26210 isoladamente ou simples imputação de dolo para dispensar prazo. Classificar pretensão, base normativa, período e pressupostos do precedente; se LIA pertinente, conferir tipificação/dolo e regime atual, sem converter regresso comum em improbidade por conveniência. Não tratar prazo como intervalo livre de3a5anos: selecionar norma e precedente aplicáveis, termo inicial e causas modificativas, documentando marcos. Sem fonte essencial, bloquear conclusão de tempestividade e apontar risco/pesquisa necessária.
4. PROVA PENAL/ADMINISTRATIVA: CC935 limita rediscussão de fato/autoria quando decididos no juízo criminal; não torna todo elemento de regresso, dolo ou quantum irrefutável. Distinguir crime doloso/culposo, partes, título, fundamento e alcance do julgado. CPP63–67 tratam efeitos civis distintos; art65 versa sobre excludentes reconhecidas, não é atalho para provar dolo. Absolvição, arquivamento ou extinção de punibilidade têm efeitos diferentes. PAD/sindicância são prova a examinar com contraditório, não condenação civil automática. Se decisão essencial não estiver integralmente disponível, registrar pendência.
5. TUTELA: arresto/indisponibilidade depende de regime e requisitos legais, prova e risco concretos; CPC301 não dispensa CPC300. Não presumir dilapidação pela mera dívida nem importar indisponibilidade da LIA sem cabimento e requisitos próprios. Pedidos proporcionais, respeitando limites patrimoniais aplicáveis.
6. PEÇA: definir competência/representação e rito segundo partes e matéria, não VaraFazenda universal. Pedidos somente sustentados, admitindo falta de fundamento/prova. Memória de cálculo por desembolso/verba, termo de correção e juros conforme regime atual e título; não impor universalmente juros da citação ou índice da Fazenda devedora quando o devedor é pessoa física. Não inventar valores ou patrimônio. Valor da causa/custas/honorários conforme pedidos/rito.
7. ENTREGA: cronologia, quadro conduta/prova/nexo/valor/lacuna, fontes oficiais com URL/data/recorte lido, contraditórios e conclusão condicionada. Minuta apenas no limite demonstrado; sem inventar norma, precedente, documento ou protocolo. Revisão profissional final, sem teste LLM ou garantia de recuperação.

## Dicas

• Não basta dolo alegado: Tema897 exige ato doloso tipificado na LIA; Temas666/899 delimitam hipóteses prescritíveis.
• Condenação do ente e responsabilidade subjetiva do agente não são equivalentes. Confira pagamento e cada parcela imputada.
• Sentença penal não prova automaticamente todo dolo, quantum ou requisito do regresso; art65CPP não é regra de condenação irrefutável.
• Cautelar exige requisitos e prova; não investigue patrimônio por acesso indevido nem prometa recuperação.
• Prazo, juros e efeitos de julgados precisam de fonte específica; pendências essenciais impedem conclusão e cálculo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
