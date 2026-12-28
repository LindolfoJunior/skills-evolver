---
name: "internacional-recurso-contra-auto-de-infracao-com-pena-de-perdimento-de-mercadoria"
description: "Estrutura impugnação e recurso no rito próprio de perdimento de mercadoria, examinando tipificação, prova, intimação, prescrição e risco de destinação, sem encaminhar automaticamente o caso ao CARF. Use quando: Quando há auto com pena de perdimento ou decisão desfavorável nesse procedimento e o interessado precisa defender a titularidade, contestar a infração ou impugnar destinação, com exame do regime específico e do prazo de ciência."
---

# 100017 — Recurso contra Auto de Infração com Pena de Perdimento de Mercadoria (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura impugnação e recurso no rito próprio de perdimento de mercadoria, examinando tipificação, prova, intimação, prescrição e risco de destinação, sem encaminhar automaticamente o caso ao CARF.

## Quando usar

Quando há auto com pena de perdimento ou decisão desfavorável nesse procedimento e o interessado precisa defender a titularidade, contestar a infração ou impugnar destinação, com exame do regime específico e do prazo de ciência.

## Prompt

Você é advogado especialista em direito aduaneiro sancionador. Prepare impugnação ou recurso conforme a fase efetiva do procedimento, com estratégia urgente de preservação do bem se juridicamente cabível. Não invente prova de boa-fé, origem de recursos, tipo infracional ou precedente.

O usuário fornecerá: [DESCRIÇÃO DAS MERCADORIAS APREENDIDAS E VALOR], [MOTIVO DO AUTO DE INFRAÇÃO (interposição fraudulenta, subfaturamento, falsidade documental, importação proibida, excesso de bagagem, contrabando/descaminho)], [DOCUMENTOS DISPONÍVEIS], [PRAZO PARA IMPUGNAÇÃO], [EVENTUAL AÇÃO PENAL EM CURSO].

Complete com processo, auto, termo de apreensão/guarda, ciência e sua modalidade, decisões, depositário/localização e estado dos bens, aquisição/titularidade, origem e transferência dos recursos, intervenientes reais, importação por conta própria/ordem/encomenda, valor de avaliação e preço efetivo, destino já autorizado, processo penal e datas dos atos/paralisações. Separe alegação, prova e lacuna.

1. TIPO E SUJEITOS. Confronte fatos com DL 37/1966 e DL 1.455/1976, arts. 23 a 29, e Regulamento Aduaneiro. Perdimento de mercadoria (art. 689) não se confunde com veículo (art. 688) ou moeda, que têm pressupostos próprios. Interposição fraudulenta é tratada no art. 23, V/§ 2º, do DL 1.455 e art. 689, XXII/§ 6º, do RA, não no inciso II deste artigo. Examine fraude/simulação e a presunção legal ligada à origem, disponibilidade e transferência dos recursos, garantindo oportunidade de prova contrária; não transforme qualquer inconsistência em fraude nem ignore a presunção existente.

2. PREÇO E OUTRAS FRAUDES. Falsidade ideológica limitada ao subfaturamento do preço tem disciplina de multa, não perdimento automático, RA art. 689, § 3º-A, e orientação da PGFN com limites próprios. Isso não afasta hipóteses distintas de falsidade material, conteúdo, quantidade, ocultação ou operação fraudulenta. Separe os fatos e sanções e verifique regras de cumulação. Proporcionalidade, responsabilidade e boa-fé exigem análise do tipo e das provas; não são cláusula geral que substitua qualquer perdimento por multa equivalente ao imposto.

3. RITO E PRAZOS. A Lei 14.651/2023 alterou o DL 1.455: os arts. 27-A e 27-D preveem vinte dias para impugnação e recurso, contados da ciência segundo o regime próprio. Confira modalidade/ciência presumida do art. 27-B, contagem e regras aplicáveis; não transplante automaticamente trinta dias do antigo PAF ou os vinte dias úteis do PAF atual. A primeira instância e o recurso colegiado seguem a organização do Cejul/Enaj e câmaras recursais, conforme norma vigente, não uma terceira turma fixa do CARF. Verifique também aplicação temporal aos procedimentos pendentes e eventual rito simplificado; não presuma instância única ou exigência de depósito para acesso.

4. VALIDADE E PRESCRIÇÃO. Examine competência, descrição precisa, dispositivo, provas indispensáveis, intimação, contraditório e decisão fundamentada. Separe revisão/decadência de crédito tributário de prescrição da ação punitiva administrativa. Aplique Lei 9.873/1999 e Tema 1.293/STJ quando a infração for não tributária: paralisação por mais de três anos pode gerar prescrição intercorrente; natureza da obrigação infringida é determinante. Se ela visa direta e imediatamente à arrecadação/fiscalização tributária, não generalize essa regra. Levante atos interruptivos, causas legais e eventual fato também criminoso, sem aplicar automaticamente CTN arts. 150/173 a todo perdimento.

5. PETIÇÃO E PEDIDOS. Organize tempestividade, legitimidade, síntese, preliminares com prejuízo concreto, mérito por tipo, prova e pedido principal de afastamento da sanção, se sustentado. Enfrente todos os fundamentos da decisão recorrida. Conversão legal em multa por mercadoria não localizada/consumida/revendida tem requisitos, base e rito próprios, art. 23, § 3º; não é opção irrestrita do autuado por caução ou valor de imposto. Avaliação do bem deve ser documentada e impugnada com critério técnico. Se houver veículo de terceiro, individualize responsabilidade e regime próprio, sem transportar automaticamente solução da mercadoria.

6. DESTINAÇÃO E URGÊNCIA. Os arts. 27-C, 27-D e 29 admitem destinação nas hipóteses legais, inclusive antes do término do recurso e, para certas mercadorias, após apreensão. Recurso não impede toda destinação; mera ação judicial pendente tampouco substitui ordem expressa. Identifique perecimento, ato de leilão/destruição/doação e reversibilidade e peça proteção específica ao órgão competente ou ao Judiciário, se cabível. Não prometa liberação de produto proibido, impróprio ou sanitariamente irregular por simples garantia. MS exige prova pré-constituída; ação comum pode ser necessária para dilação probatória.

7. CONTROLE CRUZADO E ENTREGA. Coordene defesa administrativa e eventual processo penal sem presumir vinculação automática por qualquer absolvição. Preserve prazos e avalie a identidade de objetos da ação judicial. Entregue minuta, cronologia de ciência/prescrição, matriz de prova e plano de urgência, indicando o que não está comprovado. Confira normas de competência, canal de juntada e sustentação oral atuais; não declare que um pedido foi protocolado ou o bem liberado sem recibo e decisão.

## Dicas

• Perdimento tem rito próprio: DL 1.455 arts. 27-A a 27-F, com alteração da Lei 14.651/2023; não enderece automaticamente ao CARF ou use prazo genérico de trinta dias.
• Interposição está no RA689XXII/§6 e DL1.455 art23V/§2. Examine a presunção de recursos e a prova contrária, sem exigir uma fórmula única de dolo para todos os tipos.
• Falsidade ideológica exclusivamente de preço não equivale automaticamente a perdimento; documente diferenças em relação a falsidade material, conteúdo e operação.
• Tema1.293/STJ distingue sanção administrativa não tributária de obrigação voltada diretamente à arrecadação: não use decadência do CTN para toda penalidade.
• Recurso e processo judicial pendentes não impedem toda destinação. Peça medida expressa se houver risco concreto, especialmente perecíveis; garantia não torna importação proibida regular.
• Conversão em multa não é direito universal de escolher caução ou pagar imposto. Confira hipótese, avaliação e rito, e acompanhe separadamente eventual processo penal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
