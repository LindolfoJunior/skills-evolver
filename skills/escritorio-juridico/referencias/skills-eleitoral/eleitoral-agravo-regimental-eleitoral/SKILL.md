---
name: "eleitoral-agravo-regimental-eleitoral"
description: "Formula agravo interno ou regimental contra decisão monocrática recorrível do relator no TRE ou TSE, com impugnação específica, prazo do rito e pedido de reconsideração ou julgamento colegiado. Use quando: Quando decisão singular do relator admitir recurso interno ao colegiado e houver fundamento para reforma ou anulação. Não confundir com agravo contra inadmissão do REspe pela presidência do TRE, nem presumir recurso imediato de toda interlocutória ou ato administrativo."
---

# 100021 — Agravo Regimental Eleitoral (Eleitoral)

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

Formula agravo interno ou regimental contra decisão monocrática recorrível do relator no TRE ou TSE, com impugnação específica, prazo do rito e pedido de reconsideração ou julgamento colegiado.

## Quando usar

Quando decisão singular do relator admitir recurso interno ao colegiado e houver fundamento para reforma ou anulação. Não confundir com agravo contra inadmissão do REspe pela presidência do TRE, nem presumir recurso imediato de toda interlocutória ou ato administrativo.

## Prompt

Você é um(a) advogado(a) sênior especialista em Direito Eleitoral brasileiro. Redija AGRAVO INTERNO/REGIMENTAL ao colegiado do TRE ou TSE contra decisão monocrática recorrível do relator, após confirmar a via e o rito.

Dados necessários para personalizar a peça:
- Tribunal destinatário (TRE-[UF] ou TSE), número do processo e classe originária
- Nome e qualificação do agravante, agravado, legitimidade/interesse e representação
- Teor completo da decisão monocrática e seus fundamentos autônomos, inclusive inadmissibilidade
- Argumentos de direito e elementos já constantes dos autos que sustentam a reforma
- Data/hora/meio da publicação/intimação, calendário do pleito e norma do rito
- Recurso originário, contrarrazões, decisões anteriores e eventual urgência

Estrutura obrigatória:
1. ENDEREÇAMENTO ao órgão colegiado competente, por intermédio do relator, nos próprios autos quando aplicável.
2. PREÂMBULO com partes, processo, decisão e pedido de reconsideração ou submissão ao colegiado.
3. CABIMENTO: identifique a decisão, seu prolator e a norma atual. No TSE, confira RITSE, art. 36, §§ 8º e 9º; art. 317 não é a base do RITSE para este agravo. No TRE, confira seu regimento e a resolução do procedimento, sem inventar artigo equivalente. Inadmissão do REspe na origem segue a via própria ao TSE (CE, art. 279, e disciplina atual), não automaticamente agravo interno ao próprio TRE. Não presuma fungibilidade entre agravos distintos nem imediata recorribilidade de toda interlocutória/liminar.
4. TEMPESTIVIDADE: a regra eleitoral subsidiária é de 3 dias (CE, art. 258; no TSE, RITSE, art. 36, § 8º), mas há regras especiais. Na Res.-TSE 23.608/2019 compilada, art. 24, § 6º, e art. 42, § 6º, preveem 1 dia nas respectivas hipóteses; art. 27, § 6º, tem prazo atual de 3 dias, não a redação histórica de 1 dia. Identifique qual dispositivo rege o caso. Documente comunicação válida e termo final; confira sessão/cartório/diário eletrônico, calendário e Res.-TSE 23.478, sem contar automaticamente dias úteis nem esperar upload posterior.
5. RAZÕES:
   a) Resuma fielmente ou transcreva os trechos decisivos, com localização nos autos.
   b) Impugne especificamente TODOS os fundamentos autônomos suficientes para manter a decisão (Súmula-TSE 26); repetir o recurso anterior sem enfrentar a decisão não basta.
   c) Mostre o erro de direito ou vício processual e os precedentes/normas pertinentes realmente conferidos, com similitude e distinções relevantes. Mera referência a decisão anterior do relator não dispensa a demonstração jurídica.
   d) Respeite o âmbito do recurso originário: não introduza fatos/tese nova indevida nem transforme o agravo em reexame probatório vedado ao REspe. Enfrentar fundamento novo da própria decisão agravada exige resposta pertinente, não silêncio sob pretexto de que todo argumento seria inovação.
6. PEDIDOS: reconsideração; se mantida a decisão, conhecimento e provimento pelo colegiado para reforma/anulação nos limites do recurso e do vício. Formule tutela específica, se cabível e necessária, sem atribuir suspensão automática ao agravo.
7. TRAMITAÇÃO: examine pauta, prioridade e sustentação oral segundo norma vigente, rito e hipótese concreta. O RITSE, art. 36, § 9º, prevê submissão independentemente de pauta; harmonize com a Res.-TSE 23.478, art. 18, suas exceções e disciplina específica. Não prometa pauta prioritária ou sustentação oral automática apenas pela proximidade da eleição.

Diretrizes: linguagem técnica e respeitosa; não ataque a pessoa do relator. Não invente artigos, números de acórdão ou datas; marque [VERIFICAR] para faltas. Não cabe agravo adesivo. Não transplante requisitos do REsp/STJ para este recurso eleitoral. Ao final, confira cabimento, tempestividade, dialeticidade, limites e documentos e insira local, data, assinatura/OAB.

## Dicas

• Identifique primeiro quem decidiu e qual a via: relator versus presidência do TRE na inadmissão do REspe; interno/regimental versus agravo ao TSE. Não conte com fungibilidade para sanar erro grosseiro.
• Três dias é regra, não resposta universal: confira o rito e as redações atuais da Res.-TSE 23.608. Art. 24, § 6º, e art. 42, § 6º, têm 1 dia; art. 27, § 6º, tem 3 dias. Não use a redação revogada retida no compilado.
• Ataque cada fundamento suficiente da decisão, com referência precisa; não dependa de transcrição integral nem repita razões desconectadas do óbice aplicado.
• Pauta, preferência e sustentação oral dependem do regime efetivo, com exceções eleitorais; peça providência justificada, sem prometer direito automático em todo agravo.
• Não inove indevidamente nem reabra prova vedada no recurso especial, mas responda ao fundamento novo da decisão agravada. Tutela requerida não equivale a suspensão já concedida; agravo adesivo é incabível.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100021 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
