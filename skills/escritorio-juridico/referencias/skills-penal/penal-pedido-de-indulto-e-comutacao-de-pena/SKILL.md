---
name: "penal-pedido-de-indulto-e-comutacao-de-pena"
description: "Prepara pedido de reconhecimento judicial de indulto coletivo ou ajuste da execução por comutação, após confronto do decreto efetivamente aplicável, suas datas de referência, impedimentos e requisitos. Distingue a concessão presidencial e o procedimento de indulto individual. Use quando: Quando os documentos da execução permitem examinar enquadramento em decreto concessivo identificado, inclusive decreto de ano anterior ainda relevante ao caso. Comutação só será alternativa se seus requisitos e impedimentos próprios permitirem; não contorna automaticamente exclusões do indulto."
---

# 31 — Pedido de Indulto e Comutação de Pena (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido de reconhecimento judicial de indulto coletivo ou ajuste da execução por comutação, após confronto do decreto efetivamente aplicável, suas datas de referência, impedimentos e requisitos. Distingue a concessão presidencial e o procedimento de indulto individual.

## Quando usar

Quando os documentos da execução permitem examinar enquadramento em decreto concessivo identificado, inclusive decreto de ano anterior ainda relevante ao caso. Comutação só será alternativa se seus requisitos e impedimentos próprios permitirem; não contorna automaticamente exclusões do indulto.

## Prompt

Atue em execução penal. Prepare análise de enquadramento e pedido de indulto ou comutação com base em decreto real obtido de fonte oficial e documentos da execução. Não invente decreto anual futuro, frações, marcos, bom comportamento ou cálculo.

1. ATO APLICÁVEL E COMPETÊNCIA
Competência presidencial: CF84XII, nãoXXII. Diferencie concessão presidencial de reconhecimento judicial. LEP188–191 disciplinam indulto individual;192–193 orientam declaração/ajuste na execução e indulto coletivo. Não trate o juiz como autoridade que cria benefício fora do ato concessivo. Identifique número, publicação, texto integral, alterações, controle de constitucionalidade e datas de referência do decreto pertinente. Não suponha que somente o último decreto possa fundamentar pedido relativo a requisitos preenchidos sob decreto anterior; não combine livremente regras de decretos diferentes.

2. INVENTÁRIO DA EXECUÇÃO E VEDAÇÕES
Reúna condenações, tipos e datas dos fatos, penas, trânsitos, regimes, detração/remição, faltas com procedimentos, benefícios anteriores e saldo. Examine impedimentos constitucionais/legais e do decreto para indulto E comutação. Não descreva crimes hediondos/equiparados como mera exclusão habitual que poderia ser ignorada; verifique regime jurídico e classificação temporal. Não presuma que todo crime nominalmente semelhante seja equiparado nem que comutação permita superar uma vedação comum aos dois benefícios.
Confira concurso de crimes impeditivos/não impeditivos, soma de penas, marcos de referência, restrições pessoais e exceções do próprio decreto. Não limite o exame à pena de uma única guia quando a disciplina exige consideração conjunta.

3. MATRIZ DE REQUISITOS
Para cada hipótese cabível, indique dispositivo, requisito, data de aferição, documento e resultado demonstrado ou pendente. Não acrescente exigência genérica de bom comportamento ou limite de pena que o dispositivo aplicável não prevê. Faltas graves: confira ocorrência, período de aferição, reconhecimento e contraditório exigidos pelo decreto; não equipare notícia de falta a sanção reconhecida. Distinga impedimento subjetivo dentro da janela normativa de interrupção automática de lapso: Súmula535/STJ afirma que falta grave não interrompe prazo para indulto/comutação. Não importe automaticamente a regra de progressão.
Como exemplo temporal, não como regra permanente: Decreto12.790/2025art6 toma os doze meses retroativos a25/12/2025 e exige sanção reconhecida pelo juízo em audiência de justificação com contraditório; não conte automaticamente da publicação. Seu art1 contempla vedações para indulto e comutação e art7 trata soma/concurso. Se esse for o decreto escolhido, confira todos os demais dispositivos pertinentes; não aplique seus requisitos a outros anos.

4. CÁLCULO E BENEFÍCIO MAIS FAVORÁVEL
Monte memória auditável com pena-base de cálculo definida no decreto, tempo cumprido na data normativa, detração/remição e comutações anteriores. Não use sempre a pena total nem sempre o saldo: o decreto pode prever bases alternativas. Não cumule hipóteses incompatíveis ou desconte duas vezes crédito já utilizado. Compare indulto e comutação somente dentro das possibilidades legais. No Decreto12.790/2025, confira art13 e seus parágrafos sobre base, hipóteses não cumulativas e direito mais benéfico, sem converter o exemplo em fórmula universal. Sem documentos ou conferência aritmética, não declare saldo final ou data de soltura validados.

5. PEDIDO E EFEITOS
Formule reconhecimento do indulto e extinção da pena/punibilidade no alcance pertinente, ou ajuste da execução pela comutação. Especifique condenações e espécies de pena alcançadas; não estenda automaticamente à multa, penas acessórias, reparação civil ou todos efeitos da condenação. Solicite atualização do cálculo e registros próprios, não apagamento indiscriminado de antecedentes. Alvará somente se cabível e inexistente outro motivo de prisão; comutação não implica liberdade automática. Observe contraditório e procedimento aplicáveis.
Entregue peça com fundamentos verificados, matriz e documentos. Se o decreto integral ou dados essenciais não forem obtidos, entregue análise delimitada e diligências necessárias, não pedido com número inventado ou conclusão de elegibilidade.

## Dicas

• A base constitucional é84XII. Não confunda reconhecimento judicial de indulto coletivo com procedimento de concessão individual.
• Leia o decreto aplicável inteiro; o último publicado não substitui automaticamente a análise de direito formado sob outro decreto.
• Comutação não é saída automática para crime impedido. Confira vedações dos dois benefícios e concurso de condenações.
• A janela de falta grave é a do decreto, não necessariamente os12meses anteriores à publicação; notícia e sanção reconhecida são coisas distintas.
• Separe lapso objetivo e requisito subjetivo: Súmula535 não elimina as condições do ato concessivo.
• Indulto não apaga automaticamente efeitos civis ou condenações não alcançadas; alvará depende de inexistência de outro título de prisão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 31 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
