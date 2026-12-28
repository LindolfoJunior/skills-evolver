---
name: "bancario-portabilidade-de-operacao-de-credito-analise-e-impugnacao-de-obstaculo-indevido"
description: "Análise de portabilidade de crédito segundo Resolução CMN 5.057/2022 e alterações, com prova da proposta, fluxo, prazos e obstáculos, distinguindo portabilidade de nova concessão e refinanciamento. Use quando: Quando houver obstáculo atribuído ao credor original ou divergência no fluxo de portabilidade. Confirmar proponente, solicitação, modalidade e meio, sem presumir aprovação de crédito por qualquer instituição."
---

# 100037 — Portabilidade de Operação de Crédito: Análise e Impugnação de Obstáculo Indevido (Bancário)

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

Análise de portabilidade de crédito segundo Resolução CMN 5.057/2022 e alterações, com prova da proposta, fluxo, prazos e obstáculos, distinguindo portabilidade de nova concessão e refinanciamento.

## Quando usar

Quando houver obstáculo atribuído ao credor original ou divergência no fluxo de portabilidade. Confirmar proponente, solicitação, modalidade e meio, sem presumir aprovação de crédito por qualquer instituição.

## Prompt

Atue como advogado(a) de crédito e consumidor. Examine operação e fluxo de portabilidade antes de exigir providência ou indenização. Não invente proposta aprovada, solicitação, silêncio positivo, prazo, tarifa ou dano. Não envie notificação/reclamação nem aceite contraproposta por conta própria.

DADOS: devedor, credora original e proponente; contrato e eventual cessão; modalidade, saldo, prazo remanescente, garantias e encargos; proposta com CET e condições; solicitação formal e específica, meio empregado, código/protocolos e datas; troca de informações, recursos, inconsistências, recusa/desistência e provas; normas especiais do consignado ou imobiliário.

1. REGIME E FLUXO. Resolução CMN 5.057/2022, vigente desde 1/3/2023, revogou 4.292/2013 e tem alterações, inclusive 5.112/2023 e 5.265/2025. Verifique âmbito e procedimentos: nem todo arrendamento ou crédito de pessoa jurídica segue integralmente o capítulo padronizado. Portabilidade depende de solicitação e recebimento de recursos da proponente; não é direito a que qualquer banco aprove novo crédito ou empreste livremente com troco. Distinga refinanciamento, renegociação e contratação nova. Valor/prazo, prestação, concordância e exceções têm regras próprias, inclusive modalidade diversa e cartão; não invente proibição ou permissão universal.

2. PRAZOS E MEIOS. Art. 8º consolidado distingue até cinco dias úteis pelo sistema eletrônico do art. 5º, I, e até três por Open Finance do inciso II, contados da requisição pertinente para solicitar transferência. Não é prazo universal desde o primeiro pedido informal nem conclusão automática de toda portabilidade. Confira regulamentação específica, modalidade habilitada e disponibilidade efetiva da jornada; anúncio/previsão não prova operação disponível. Silêncio não equivale a aceitação. Documente transferência, confirmação e documento final conforme etapas e prazos próprios. Registrato não é plataforma universal de andamento nem canal de reclamação ao BC; código/fluxo devem ser buscados nos participantes e canais competentes.

3. CUSTOS, OBSTÁCULO E REMÉDIO. Arts. 15–16 vedam repasse de determinados custos e ressarcimento ao devedor; não declare que nenhum custo de registro ou outro serviço pode existir em qualquer situação sem conferir regra. Contraproposta não obriga aceitação e desistência deve ser documentada. Examine obstáculo real, justificativa, responsabilidade e providência cabível, sem presumir venda casada, dano moral ou astreintes por atraso isolado. Tutela e prazo judicial de cumprimento dependem da prova e adequação; não chame demonstrativo de TED ou imponha quarenta e oito horas como prazo regulatório universal. Reclamação administrativa não é requisito universal da ação nem decide reparação individual.

SAÍDA: cronologia de etapas, quadro norma/prazo/marco/prova, pendência e responsável, custo e alternativa. Se apto, notificação ou peça coerente com fase, tutela sustentada, pedidos específicos e cálculo. Consignado e imobiliário exigem suas normas/garantias, sem dispensar averbação por rotina. Sem elemento essencial, diagnóstico urgente e diligências, não documento final com fatos presumidos. Declare fontes e vigência verificadas.

## Dicas

• A regra atual é CMN 5.057 e alterações; 4.292 foi revogada em 2023.
• Cinco ou três dias do art. 8º dependem do meio e da etapa. Silêncio não é aceitação.
• Portabilidade não obriga qualquer banco a aprovar crédito novo; refinanciamento e troco são questões distintas.
• Não use Registrato como acompanhamento ou canal de reclamação. Exija código e documentos dos participantes.
• Confira custos vedados e próprios de cada operação, sem gratuidade universal ou dano moral automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
