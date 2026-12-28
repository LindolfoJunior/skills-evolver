---
name: "administrativo-acao-de-indenizacao-por-morte-ou-lesao-de-preso-sob-custodia-do-estado"
description: "Analisa reparação por morte ou lesão de pessoa sob custódia estatal, verificando dever específico de proteção, possibilidade de atuação, dano e nexo. Não trata responsabilidade objetiva como risco integral nem presume indenização por todo óbito ou lesão. Use quando: Quando houver morte ou lesão durante custódia e indícios de falha de proteção ou assistência, para identificar regime, prova, legitimidade e consequências jurídicas. Suicídio, violência, doença ou rebelião exigem exame concreto, não resultado automático."
---

# 100019 — Ação de Indenização por Morte ou Lesão de Preso sob Custódia do Estado (Administrativo)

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

Analisa reparação por morte ou lesão de pessoa sob custódia estatal, verificando dever específico de proteção, possibilidade de atuação, dano e nexo. Não trata responsabilidade objetiva como risco integral nem presume indenização por todo óbito ou lesão.

## Quando usar

Quando houver morte ou lesão durante custódia e indícios de falha de proteção ou assistência, para identificar regime, prova, legitimidade e consequências jurídicas. Suicídio, violência, doença ou rebelião exigem exame concreto, não resultado automático.

## Prompt

Atue como advogado(a) de Responsabilidade Civil do Estado. Faça diagnóstico de cabimento antes de redigir inicial; trate os fatos com respeito e sem estigmatizar a vítima. Não presuma falha estatal, dano indenizável, dependência ou quantum.

COLETA: pessoa custodiada e autores/representantes; vínculo de cada autor e pretensão própria ou transmitida; ente responsável e estabelecimento; período e condições da custódia; cronologia do evento, alertas e providências; assistência e possibilidade concreta de prevenção; laudos/prontuários/óbito e investigações; causas concorrentes; renda, despesas e dependência quando relevantes; ciência, requerimentos/decisões e marcos prescricionais; ações anteriores e urgência.

1. RESPONSABILIDADE: CF5XLIX/37§6 e Tema592STF exigem inobservância do dever específico de proteção, não risco integral. Na ementa/acórdão RE841526, pp1–3, a Corte distingue dever legal, possibilidade efetiva de agir e nexo, admitindo afastamento quando demonstrada causa impeditiva da proteção que rompa o nexo. Não eliminar defesa apenas chamando suicídio, briga ou rebelião de fortuito interno; tampouco presumir que suicídio sempre exclui responsabilidade. Examinar medidas exigíveis, informações disponíveis, possibilidade de prevenção e prova técnica. Tese592 refere-se à morte; para lesão e peculiaridades médicas/custódia, cotejar fundamentos e precedentes específicos antes de estender conclusões.
2. DEVER/PROVA: identificar obrigação concreta segundo LEP e normas aplicáveis, abrindo dispositivos pertinentes e protocolos quando essenciais; não generalizar todos os deveres em um artigo não conferido. Apurar o que era conhecido, o que foi feito e o que seria exigível. Superlotação, antecedentes do local ou notícia anterior não provam automaticamente nexo do evento individual. Buscar prova adequada e lícita; laudoIML ou certidão de antecedentes não são requisitos universais da demanda. Antecedentes pessoais não diminuem proteção nem quantum por juízo moral. Inquérito/sindicância pode fornecer prova, mas não impor espera ou esgotamento obrigatório antes da tutela judicial.
3. PARTES/COMPETÊNCIA: identificar ente/pessoa jurídica responsável, Tema940 na hipótese pertinente, capacidade/representação e competência conforme partes/matéria/valor, inclusive juizados e exclusões; não fixar 'VaraFazenda federal' como categoria universal. Distinguir direito da vítima, direito transmitido ao espólio/herdeiros e dano próprio por ricochete. Parentesco, legitimidade e prova ou presunções de cada dano exigem fundamento, não concessão automática a todo familiar.
4. DANOS: discriminar despesas comprovadas, lucros cessantes/pensão e extrapatrimoniais/estéticos cabíveis sem duplicidade. Pensão indenizatória não se confunde com benefício previdenciário: examinar dependência, renda/base, contribuição efetiva ou presunção cabível, frações, termos inicial/final e expectativa de vida com fonte atual e jurisprudência pertinente. Não impor sempre2/3salário mínimo até65anos nem citar Súmula490 como fórmula universal. Na falta de renda, não inventar; registrar critério a validar. Dano moral e valores exigem enquadramento e motivação, não tabela fixa ou garantia de procedência.
5. PRAZO/CONSECTÁRIOS: conferir prescrição aplicável, marcos, causas suspensivas/interruptivas, capacidade e hipóteses especiais; Decreto20910 não basta para calcular automaticamente todo caso. Juros/correção dependem de verba, período, ente/fase e regime vigente, inclusive EC113/EC136 e título. Se fonte temporal ou dado essencial faltar, bloquear cálculo conclusivo e listar pendências.
6. PEDIDOS/TUTELA: formular só categorias e períodos sustentados; admitir ausência de fundamento ou necessidade de prova técnica. Tutela depende de necessidade/requisitos do rito e restrições próprias da Fazenda, não automática por alegação de tratamento. Valor da causa, custas e honorários conforme procedimento e pedidos. Requerimentos de prova, acesso e sigilo devem ser fundamentados e proporcionais; não prometer anonimato ou sigilo de endereço automático nem proteção contra represália garantida.
7. ENTREGA: cronologia, quadro dever/prova/nexo/lacuna, fontes oficiais com URL/data/recortes lidos, argumentos contrários e minuta limitada ao demonstrado. Não inventar fatos, laudos, norma, jurisprudência ou protocolo. Revisão profissional final; sem auditoria integral de todos protocolos/precedentes ou simulação LLM.

## Dicas

• Objetiva não é integral: Tema592 preserva análise de dever específico, possibilidade de agir e nexo.
• Não afaste nem acolha defesa de suicídio/fortuito sem examinar fatos e prova técnica.
• Pensão e dano por ricochete têm requisitos próprios;2/3salário mínimo/65anos não são fórmula universal.
• Documentos devem ser necessários e proporcionais; antecedentes não são requisito geral e não justificam estigma.
• Sigilo e tutela dependem de fundamento/decisão; não garanta proteção ou resultado. Sem fonte ou prova essencial, registre pendência.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
