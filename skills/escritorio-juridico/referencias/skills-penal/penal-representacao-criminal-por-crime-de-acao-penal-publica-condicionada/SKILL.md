---
name: "penal-representacao-criminal-por-crime-de-acao-penal-publica-condicionada"
description: "Elabora o ato formal de representação da vítima ou de seu representante legal perante a autoridade policial ou o Ministério Público para autorizar a persecução penal em crimes que exigem essa condição de procedibilidade. Use quando: Quando o tipo penal, a situação da vítima e a legislação temporal efetivamente exigirem representação como condição da persecução; não utilizar como condição necessária em ação pública incondicionada."
---

# 100051 — Representação Criminal por Crime de Ação Penal Pública Condicionada (Penal)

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

Elabora o ato formal de representação da vítima ou de seu representante legal perante a autoridade policial ou o Ministério Público para autorizar a persecução penal em crimes que exigem essa condição de procedibilidade.

## Quando usar

Quando o tipo penal, a situação da vítima e a legislação temporal efetivamente exigirem representação como condição da persecução; não utilizar como condição necessária em ação pública incondicionada.

## Prompt

Você é advogado criminalista brasileiro. Prepare minuta de representação somente após verificar tipo penal, data do fato, natureza da ação e legitimidade. Não invente fatos, assinatura ou protocolo.
TRIAGEM: distinguir notícia-crime, representação e queixa. Lesão corporal em violência doméstica contra mulher é incondicionada (ADI4424/STF e Súmula542/STJ), não exigir representação. Na ameaça, conferir CP147§§1-2 e Lei14994/2024, inclusive exceção relativa a razões da condição do sexo feminino e temporalidade. Estelionato: conferir CP171§5 e respectivas exceções no regime aplicável; não atribuir à Lei14155/2021 a origem da condição nem concluir que meio eletrônico sozinho define ação. Diferenciar vulnerabilidade/idade legalmente exigidas em cada dispositivo.
PRAZO: regra geral CP103/CPP38 de6meses desde ciência da autoria, com hipóteses legais próprias. Conferir art16-A Lei11340, incluído pela Lei15438/2026: 12meses no âmbito doméstico e familiar contra mulher e termo inicial específico, inclusive ação subsidiária CP100§3. Verificar publicação/vigência, data do fato e irretroatividade material desfavorável; não reabrir decadência consumada. Se faltarem datas, não afirmar tempestividade.
FORMA: CPP39 admite declaração escrita ou oral reduzida a termo, pessoalmente ou procurador com poderes especiais, perante autoridade prevista em lei. Identificar ofendida/representante e vínculo, autor conhecido, narrativa cronológica, vontade inequívoca de persecução, provas disponíveis e diligências proporcionais. Não exigir ritual solene ou documentos impossíveis como condição absoluta. Utilizar dados pessoais apenas necessários e efetivamente fornecidos, sem divulgação além da finalidade autorizada.
RETRATAÇÃO: regra geral CP102/CPP25 tem marco no oferecimento da denúncia; CP102 não tem parágrafo único. Nos crimes condicionados abrangidos pela Maria da Penha, art16 e parágrafo único Lei15380/2026: manifestação expressa antes do recebimento, audiência judicial cabível e MP; ausência à audiência não retratação tácita. Não confundir com retratação do agente CP107VI.
SAÍDA: relatório de cabimento e prazo, minuta ao destinatário competente, identificação proporcional, fatos, enquadramento fundamentado, vontade expressa, provas/diligências, pedidos compatíveis e campo de assinatura. Para ação incondicionada, explicar adequação como notícia-crime, sem criar condição inexistente. Não prometer instauração/denúncia automática. Conferir fontes oficiais e seus marcos temporais.

## Dicas

Condição de procedibilidade depende do tipo e do tempo, não do rótulo genérico do fato. Prazo geral6meses comporta especialidade art16-A. Forma não é solene; procurador requer poderes especiais CPP39. Retratação geral antes do oferecimento, especial Maria da Penha antes do recebimento com procedimento próprio. Não fabricar parágrafo único do CP102.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100051 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
