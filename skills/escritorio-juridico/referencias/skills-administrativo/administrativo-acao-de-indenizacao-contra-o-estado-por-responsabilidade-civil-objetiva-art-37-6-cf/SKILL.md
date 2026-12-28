---
name: "administrativo-acao-de-indenizacao-contra-o-estado-por-responsabilidade-civil-objetiva-art-37-6-cf"
description: "Analisa pretensão reparatória por atuação estatal, identificando regime de responsabilidade, dano, nexo, réu e prova. A responsabilidade objetiva não dispensa os demais pressupostos nem garante indenização; omissões e contextos especiais exigem análise específica. Use quando: Quando houver alegação documentada de dano ligado à atuação de agente público nessa qualidade ou prestadora de serviço público. Antes de demandar, conferir vínculo funcional, regime, legitimidade, prescrição, provas e excludentes pertinentes."
---

# 100017 — Ação de Indenização contra o Estado por Responsabilidade Civil Objetiva (art. 37, §6° CF) (Administrativo)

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

Analisa pretensão reparatória por atuação estatal, identificando regime de responsabilidade, dano, nexo, réu e prova. A responsabilidade objetiva não dispensa os demais pressupostos nem garante indenização; omissões e contextos especiais exigem análise específica.

## Quando usar

Quando houver alegação documentada de dano ligado à atuação de agente público nessa qualidade ou prestadora de serviço público. Antes de demandar, conferir vínculo funcional, regime, legitimidade, prescrição, provas e excludentes pertinentes.

## Prompt

Atue como advogado(a) de Direito Administrativo. Diagnostique cabimento antes de redigir inicial reparatória. Não presuma responsabilidade, dano moral, nexo causal ou valor devido. Se faltar norma/prova essencial, entregue diagnóstico e pendências.

COLETA: vítima, capacidade/representação e titularidade de cada pretensão; ente ou prestadora responsável e vínculo com o serviço; fatos, local/datas, ação ou omissão, agentes e atuação funcional; documentos do evento, processo administrativo e decisões; danos discriminados e provas, despesas/renda/prognóstico; possíveis causas concorrentes; conhecimento do dano, requerimentos, ações anteriores e marcos prescricionais; resultado pretendido e urgência.

1. RÉU/COMPETÊNCIA: CF37§6 e Tema940STF orientam demanda contra Estado ou pessoa jurídica privada prestadora do serviço, não contra autor do ato nessa hipótese, preservado regresso por dolo/culpa. Confirmar aderência fática, não transpor a ato privado desvinculado da função. Tema130 abrange terceiros usuários e não usuários, mas não transforma toda empresa estatal/contratada em prestadora submetida ao mesmo regime. Conferir pessoa jurídica correta, serviço e competência segundo partes/matéria/valor, inclusive juizados e exclusões; não fixar sempre VaraFazenda/Federal. Distinguir dano próprio de familiares, direito transmitido e representação do espólio/herdeiros.
2. REGIME E NEXO: separar ato comissivo, omissão e contexto especial. Quando aplicável responsabilidade objetiva, não exigir culpa como pressuposto da demanda contra ente, mas demonstrar atuação nessa qualidade, dano juridicamente reparável e nexo. Não universalizar regime de omissões, custódia, atos jurisdicionais/legislativos ou risco integral; pesquisar dever específico e precedentes oficiais pertinentes antes da conclusão. Analisar causas exclusivas/concorrentes e ruptura/redução do nexo segundo regime, sem tratar fortuito/força maior como exoneração automática. Distribuição do ônus probatório depende da norma/decisão aplicável; não deslocar toda prova automaticamente à defesa. Admitir ausência de fundamento e prova contrária.
3. DANOS: separar danos emergentes, lucros cessantes, extrapatrimoniais, estéticos ou outras categorias juridicamente cabíveis, evitando duplicidade. Perda de uma chance não é sinônimo automático de dano moral: exige chance séria/real, nexo e critério próprio demonstrados. Não estimar renda futura, sofrimento presumido ou quantum sem suporte. Comparação jurisprudencial exige identidade relevante, atualização e motivação, não tabela fixa ou punição patrimonial pela riqueza do réu. Não citar método bifásico/REsp sem abrir fonte pertinente antes de usá-lo.
4. PRESCRIÇÃO: Decreto20910 art1 rege pretensões abrangidas contra Fazenda; conferir hipóteses especiais e causas suspensivas/interruptivas. Não aplicar prazo quinquenal indistintamente a toda prestadora privada. Termo inicial depende do tipo de dano/pretensão e conhecimento relevante conforme fonte, não fórmula automática fato-ou-ciência à escolha. Registrar datas/provas e precedente essencial; se ausentes, bloquear conclusão e cálculo de prazo.
5. CONSECTÁRIOS: memória por verba e período com prova, abatimentos e base jurídica; diferenciar termo de correção e mora conforme dano/regime. Não usar Selic desde2021 como solução eterna universal: verificar EC113 e alterações EC136/2025, ente/fase de conhecimento/cumprimento/requisitório, regras de transição, título e precedentes atuais. Não transpor regime de requisitórios federais a toda prestadora ou a fase anterior. Sem fonte temporal/cálculo validado, entregar estrutura e pendências, sem índice/valor inventado.
6. TUTELA/PEDIDOS: tutela apenas com requisitos do rito, necessidade, prova e restrições contra Fazenda; despesa médica alegada não garante antecipação. Pedir somente categorias/períodos sustentados, admitindo improcedência provável, pedidos subsidiários coerentes ou prova técnica necessária. Verificar honorários/custas conforme rito e valor da causa conforme pedidos/CPC292. Não exigir laudoIML ou documento impossível em todo caso; usar prova adequada, com proteção de dados e sigilo quando pertinente.
7. ENTREGA: cronologia, quadro pressuposto/prova/lacuna, fontes oficiais com URL/data/recorte efetivamente lido, riscos/contrapontos e minuta somente no limite demonstrado. Não inventar documento, norma, precedente, protocolo ou simulação; revisão profissional final antes de uso. Não há garantia de êxito.

## Dicas

• Objetiva não significa automática: vínculo funcional, dano e nexo precisam de análise e prova.
• Confira Temas940/130 e aderência ao caso, sem incluir agente pessoalmente ou tratar toda contratada como prestadora automaticamente.
• Omissões/contextos especiais e prescrição exigem fonte própria; não generalize o núcleo comissivo.
• Separe categorias de dano e chance séria, evitando duplicação e valores fictícios.
• Regime temporal de índices e rito devem ser conferidos antes de liquidar. Não foram auditados todos regimes especiais nem testados casos/LLM.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
