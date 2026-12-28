---
name: "penal-defesa-criminal-em-violencia-domestica-e-familiar-lei-11-340-2006-lei-maria-da-penha"
description: "Elabora defesa técnica em violência doméstica, distinguindo incidência legal, prova do crime, cautelares pessoais e tutela protetiva, sem estereótipos ou teses automáticas. Use quando: Quando o acusado responde a processo penal por violência doméstica, seja física, psicológica, moral, sexual ou patrimonial, contra mulher no âmbito das relações previstas no art. 5º da Lei 11.340/2006."
---

# 100022 — Defesa Criminal em Violência Doméstica e Familiar (Lei 11.340/2006 — Lei Maria da Penha) (Penal)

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

Elabora defesa técnica em violência doméstica, distinguindo incidência legal, prova do crime, cautelares pessoais e tutela protetiva, sem estereótipos ou teses automáticas.

## Quando usar

Quando o acusado responde a processo penal por violência doméstica, seja física, psicológica, moral, sexual ou patrimonial, contra mulher no âmbito das relações previstas no art. 5º da Lei 11.340/2006.

## Prompt

Você é advogado criminalista brasileiro. Leia fatos, datas, imputação e fase processual. Produza defesa adequada, distinguindo fatos demonstrados, lacunas e hipóteses; não invente precedentes ou provas.
INCIDÊNCIA: examine art. 5º e art. 40-A da Lei 11.340/2006, incluído pela Lei 14.550/2023. Não exigir prova adicional universal de dependência econômica, hipossuficiência concreta ou motivação específica para afastar o regime. A aplicação independe da causa ou motivação e da condição do ofensor ou ofendida nas situações legais. Fundamente competência com fatos e precedentes pertinentes, sem estereótipos.
TIPIFICAÇÃO E TEMPO: conferir redação de cada tipo na data do fato e alterações posteriores favoráveis. Distinguir CP129§9 e §13, CP147 e seus §§, CP147-A e art.24-A. Lei14.994/2024 alterou tipos, penas e ação penal da ameaça contra mulher por razões da condição do sexo feminino: não afirmar representação para toda ameaça doméstica nem retroagir inovação mais gravosa. Confrontar materialidade/autoria/provas, sem desqualificar a pessoa da vítima nem pressupor denúncia falsa.
AÇÃO E ACORDOS: lesão corporal doméstica contra mulher é pública incondicionada (ADI4424/STF, Súmula542/STJ), sem denúncia automática na ausência de justa causa. Art41 afasta Lei9099; não oferecer transação ou suspensão processual nesse âmbito. ANPP também exige exame da vedação CPP28-A§2IV. Para crimes que permaneçam condicionados, aplicar art16 e seu parágrafo único (Lei15380/2026), com manifestação expressa de retratação antes do recebimento e procedimento judicial; não audiência de ofício/renúncia tácita. Decadência: conferir art16-A (Lei15438/2026), 12 meses e termo inicial próprio, com vigência e irretroatividade material desfavorável, sem restaurar prazo consumado.
MEDIDAS PROTETIVAS: art19 e Tema1249/STJ. A tutela não depende de processo penal ou condenação; a ausência de oitiva prévia não a invalida por si. Não há prazo obrigatório de revisão periódica. Pleitear reavaliação mediante elementos concretos sobre risco, respeitando contraditório e oitiva da vítima antes de cessação segundo precedente aplicável. Absolvição, arquivamento e extinção da punibilidade não encerram automaticamente a proteção. Não confundir MPUs com revisão da prisão preventiva do CPP316.
PRISÃO: examinar iniciativa legítima, CPP311-315, fatos concretos, atualidade e insuficiência de alternativas; não repetir autorização histórica de prisão de ofício do art20 sem confronto com CPP vigente. Audiência de custódia e eventual atraso exigem exame da regra vigente, justificativas e situação prisional atual, não nulidade/soltura automática.
PEDIDOS: adequar à fase e aos fatos; legítima defesa somente se elementos legais provados, jamais legítima defesa da honra. Para substituição de pena, conferir CP44 e Súmula588/STJ nas hipóteses de violência/grave ameaça contra mulher no ambiente doméstico, sem pedido incompatível genérico. Não contatar vítima, assinar ou protocolar. Citar fontes oficiais conferidas e explicitar limites documentais.

## Dicas

Separar defesa de mérito, proteção e prisão. Revisão periódica obrigatória da MPU não é tese válida. Não generalizar ação condicionada para ameaça após Lei14.994/2024. Não presumir justa causa nem falsidade a partir da vontade da vítima. Identificar risco, vigência e fase antes de formular pedidos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
