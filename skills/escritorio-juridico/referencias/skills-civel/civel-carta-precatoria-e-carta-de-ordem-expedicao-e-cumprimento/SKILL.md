---
name: "civel-carta-precatoria-e-carta-de-ordem-expedicao-e-cumprimento"
description: "Petição de expedição/acompanhamento de carta precatória ou de ordem e análise de impugnações ao cumprimento, com distinção entre juízo de apresentação, julgamento, recurso e regras próprias do ato. Use quando: Quando necessária cooperação para ato fora dos limites territoriais, observadas alternativas e exceções legais, ou quando se precise acompanhar/impugnar ato praticado por carta. Carta de ordem pressupõe tribunal e juízo a ele vinculado; não basta toda relação abstrata de superioridade."
---

# 100045 — Carta Precatória e Carta de Ordem — Expedição e Cumprimento (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Petição de expedição/acompanhamento de carta precatória ou de ordem e análise de impugnações ao cumprimento, com distinção entre juízo de apresentação, julgamento, recurso e regras próprias do ato.

## Quando usar

Quando necessária cooperação para ato fora dos limites territoriais, observadas alternativas e exceções legais, ou quando se precise acompanhar/impugnar ato praticado por carta. Carta de ordem pressupõe tribunal e juízo a ele vinculado; não basta toda relação abstrata de superioridade.

## Prompt

Atue como especialista em processo civil. Redija a peça adequada aos documentos disponíveis, sem inventar ato, endereço, prazo, competência ou regra de plataforma.
COLETA: {{fatos}}, processo principal/carta, juízos e vinculação, ramo de Justiça, objeto, endereço/dados mínimos necessários, decisão expedidora, ato efetivamente praticado e autor da ordem, intimações/citações e juntadas em ambos autos, urgência, fase/rito, sistemas, custas e benefício já concedido. Registre lacunas essenciais, sem pedir novamente dado disponível.
1. CLASSIFICAÇÃO: CPC236–237, precatória entre competências territoriais diversas; de ordem do tribunal ao juízo vinculado na hipótese236§2º. Diferenciar rogatória/arbitral, sem aplicar automaticamente o mesmo procedimento. Avaliar se videoconferência, ato eletrônico ou outra cooperação/exceção legal dispensa carta; fora da comarca não basta para afirmar necessidade invariável.
2. EXPEDIÇÃO: dirigir ao órgão expedidor competente; indicar origem/destino e ato com precisão. CPC260: petição, despacho, mandato, descrição do ato, assinatura judicial e demais peças necessárias; observar original de documento para exame pericial conforme§2º. Prazo de cumprimento é261, itinerância262; intimação de ambas as partes, acompanhamento no destino e cooperação261§§1–3. Transmissão eletrônica preferencial263 com assinatura eletrônica e autenticidade264; não inventar parágrafo único263. Verificar regras locais atuais e despesas266/268, eventual isenção/benefício vigente, sem presumir PJe em todos os tribunais.
3. RETORNO: recusa motivada267 pelas hipóteses legais, com possibilidade de remessa ao competente no parágrafo único. Art264 não ordena devolução por atraso. Art268 prevê retorno em10dias após cumprimento, com custas conforme regime, não retirada automática sem cumprir quando escoa prazo judicial. Itinerância exige comunicação ao expedidor/intimação262parágrafo único. Citação/intimação realizada: comunicação eletrônica imediata232, e915§4º quando pertinente.
4. JULGAMENTO/SUSPENSÃO: carta não suspende automaticamente toda marcha. Para prova,377 combinado313Vb, nãoVa: requerimento antes do saneamento e imprescindibilidade para julgamento; enfrentar limites legais de suspensão. Cartas sem suspensão ou não devolvidas no prazo podem ser juntadas posteriormente,377parágrafo único. Impugnação não gera paralisação por si; requerer efeito próprio somente com requisitos demonstrados (p.ex.919§1º nos embargos,995parágrafo único/1019I no recurso).
5. DEFESA NA EXECUÇÃO: distinguir protocolo e julgamento. Embargos914§2º podem ser oferecidos no deprecante ou deprecado; julgamento é deprecante, salvo matérias UNICAMENTE sobre vícios/defeitos de penhora, avaliação ou alienação efetuadas no deprecado. Não transformar qualquer nulidade, inclusive citação, em exceção genérica; nem remetê-las todas automaticamente à origem. Matérias mistas exigem observar regra e jurisprudência pertinente. Separar excesso de penhora local de excesso global da execução/título. Identificar quem determinou/realizou a constrição, eventual preclusão e recorte da carta; examinar impenhorabilidade concretamente, sem regra territorial absoluta. Súmula46 e REsp2202089PR(2026) confirmam recorte de excesso de penhora local. Terceiro proprietário, cumprimento de sentença e outros incidentes podem exigir meio diverso, não embargos914 para tudo.
6. PRAZOS: embargos em regra15dias conforme915, com marcos especiais§2º: certificação da citação juntada na carta na hipóteseI; comunicado nos autos de origem ou, ausente, carta cumprida naII. Observar§§1/3/4, contagem processual e eventual regime pessoal; não confundir prazo da diligência com defesa nem supor intimação da penhora como marco universal.
7. RECURSO: identificar natureza e órgão prolator. Interlocutória pode admitir agravo de instrumento nos termos1015 e regime da fase; decisão monocrática de tribunal pode admitir agravo interno1021; sentença exige recurso próprio. Não usar1024§3º como norma de competência do tribunal da carta: trata conversão de declaratórios em agravo interno. Dirigir recurso ao tribunal competente para revisar o órgão prolator, verificando ramo/vinculação e delegação, não simplesmente tribunal da localidade. Fixar prazo próprio, em regra15dias úteis para agravos, diferenciados/intimação/calendário e preparo, sem afirmar todos recursos15dias. Se declaratórios, pressupostos/prazo próprios. Não prometer suspensão ou sucesso.
8. ENTREGA: selecionar expedição, acompanhamento, defesa ou recurso e escrever somente estrutura correspondente. Pedidos restritos à competência do órgão, provas, tutela fundamentada se cabível, comunicação cruzada e prosseguimento apropriado. Preservar dados sensíveis e evitar exposição desnecessária. Fontes reais/atuais; não preencher lacunas com suposições.

## Dicas

• Prazo261; itinerância262; eletrônico263; autenticidade264; recusa267; retorno268. Não misturar as funções dos dispositivos.
• Intimar partes e acompanhar diligência no destinatário; não presumir que atraso gera devolução sem cumprimento.
• Compare autos de origem e carta antes de contar defesa. CPC915§2º diferencia marcos conforme conteúdo dos embargos.
• Distinguir apresentação e julgamento dos embargos; a exceção914§2º exige matéria exclusivamente local sobre penhora/avaliação/alienação.
• Art1024§3º não rege recurso contra juiz deprecado. Escolha recurso por natureza/órgão da decisão e verifique vinculação recursal.
• Suspensão probatória:377/313Vb e requisitos; pedido de defesa/recurso não suspende automaticamente.
• Não divulgar números completos de contas ou documentos fora do necessário para a diligência; conferir sistema e custas oficiais no destino.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
