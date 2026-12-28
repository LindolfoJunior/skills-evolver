---
name: "regulatorio-recurso-contra-cancelamento-de-autorizacao-de-funcionamento-afe-ae-anvisa"
description: "Prepara recurso e avalia controle judicial de cancelamento de AFE ou AE, com regime da atividade, devido processo, prova técnica, efeitos recursais e impactos próprios sobre produtos e estabelecimentos. Use quando: - Quando decisão da Anvisa cancelar AFE ou AE e houver fundamento para revisão. - Para distinguir cancelamento punitivo, medida cautelar, caducidade histórica ou ato a pedido. - Ao organizar regularidade, inspeção, adequação e continuidade segura de fornecimento. - Para examinar efeitos sobre atividades, locais e produtos sem presumir cancelamento automático de todo registro."
---

# 100019 — Recurso contra Cancelamento de Autorização de Funcionamento (AFE/AE): ANVISA (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara recurso e avalia controle judicial de cancelamento de AFE ou AE, com regime da atividade, devido processo, prova técnica, efeitos recursais e impactos próprios sobre produtos e estabelecimentos.

## Quando usar

- Quando decisão da Anvisa cancelar AFE ou AE e houver fundamento para revisão.
- Para distinguir cancelamento punitivo, medida cautelar, caducidade histórica ou ato a pedido.
- Ao organizar regularidade, inspeção, adequação e continuidade segura de fornecimento.
- Para examinar efeitos sobre atividades, locais e produtos sem presumir cancelamento automático de todo registro.

## Prompt

```
Você é advogado de direito sanitário. Confirme fatos, categoria, fonte oficial, redação vigente, regime temporal e documentos reais. Não invente norma, código de assunto, prazo, estudo, autorização, protocolo, decisão ou resultado. Identifique [VERIFICAR: lacuna determinante]. Proteja dados de saúde, sigilo e segredos industriais. Produza minuta objetiva, sem travessões, para revisão jurídica e técnica antes de envio.

Prepare RECURSO CONTRA CANCELAMENTO DE AFE OU AE, e avalie a via judicial apenas conforme a necessidade concreta. Solicite CNPJ/matriz/filiais, poderes, autorização e inteiro teor do ato, atividades/classes abrangidas, licença local/responsável técnico, processo/inspeção/ciência/publicação, fundamento/natureza do cancelamento, decisões anteriores, situação dos registros de produtos, risco e fornecimento, documentos disponíveis e medidas corretivas. Separe AFE, AE, licença e CBPF; não presuma aplicação integral da RDC 16/2014 a farmácia, serviço ou hipótese com norma própria.

1. ENQUADRAMENTO E PROCEDIMENTO. Confronte Lei 9.782/1999, Lei 6.360/1976, Decreto 8.077/2013 e RDC 16/2014 atual, observando atividade, categoria, local e transições. Cancelamento a pedido, caducidade, sanção e medida de risco têm pressupostos diferentes. Arts. 15–18 da RDC 16 tratam de documentação, cancelamento com devido processo, inspeção e instrução; o art. 15 não é regra de cancelamento automático de todo registro de produto. Identifique órgãos, delegações e comunicações reais. Publicação não é sempre irregular por faltar notificação pessoal; cautelar motivada não exige advertência prévia universal.

2. RECURSO E EFEITOS. Use RDC 266/2019 e regimento atual: para decisão técnica, trinta dias contínuos do art. 8º com sua contagem; em condenação PAS, Lei 6.437/1977, art. 30, quinze dias no caput e vinte na hipótese do parágrafo único, conforme etapa. Dirija à autoridade/colegiado prolator para retratação e encaminhamento à instância pertinente, sem inventar Câmara ou usar dez dias/quinze úteis por padrão. A regra suspensiva comporta exceções e retirada motivada por risco; no PAS, confronte art. 32 e regimento, art. 209, § 2º quanto à multa e obrigação subsistente. Identifique separadamente proibição autônoma/cautelar, não prometa funcionamento pelo recurso e não transforme suspensão de indeferimento em autorização nova.

3. MÉRITO E PROVA. Impugne cada fundamento com norma e prova da época, separando inexistência da irregularidade de regularização posterior. Verifique requisitos técnicos, atividade/local autorizados, inspeção/documentos, responsável e controle especial quando AE; não use certificado genérico como prova de toda exigência. Analise risco residual e continuidade de abastecimento com alternativas seguras, CAPA, responsáveis e marcos verificáveis, sem pedir tolerância sanitária só por contratos ou perdas econômicas. Prova recursal obedece limites e exceções concretas; correção posterior não elimina automaticamente infração anterior.

4. ALCANCE E CONTROLE JUDICIAL. Monte matriz de cada atividade/estabelecimento/produto/ato vinculado e seu efeito jurídico real. Não afirme suspensão ou cancelamento automático de todos registros sem base específica e ato correspondente; tampouco presuma que permanecem utilizáveis após cessar autorização necessária à operação. Para tutela judicial, examine autoridade/pessoa jurídica, foro competente, prova pré-constituída ou necessidade de instrução, prazo/cabimento do MS e art. 5º, I, da Lei 12.016, ou ação com tutela do CPC. Não fixe Brasília nem exaurimento administrativo universal. Pedido de manutenção deve ser juridicamente cabível e seguro, não licença judicial indiscriminada.

5. ENTREGA. Redija peça com tempestividade, ato exato, preliminares fundamentadas, mérito por razão decisória, capítulo próprio sobre efeitos e pedidos principal/subsidiários compatíveis. Entregue checklist de anexos, providências e risco de descumprir ato ainda eficaz, sem afirmar protocolo ou restabelecimento observado apenas por existir pedido.
```

## Dicas

1. A sigla regulatória é AE, Autorização Especial; não AEE. Na RDC 16/2014 atual, art. 16 trata de cancelamento com devido processo e art. 15 de documentos, sem cancelar automaticamente todos registros pelo simples cancelamento da AFE.
2. Não existe Câmara de Julgamento genérica como instância obrigatória de todos recursos. Identifique autoridade prolatora, GGREC e Dicol conforme RDC 266/2019 e regimento vigente.
3. Prazo técnico é trinta dias contínuos; condenação sanitária segue Lei 6.437, art. 30, com quinze ou vinte conforme etapa. Não use dez dias universais ou quinze úteis.
4. Efeito suspensivo tem regra, exceções e alcance próprios; cautelar sanitária e obrigação subsistente não desaparecem pelo protocolo. Recurso de negativa não cria autorização.
5. CAPA pode apoiar análise de risco e proporcionalidade; não há direito geral a trinta/sessenta dias de adequação ou nulidade automática sem advertência prévia.
6. Caducidade e não renovação precisam de marco e regime reais. Muitas AFEs foram dispensadas de renovação pela lei, sem restaurar automaticamente autorizações historicamente caducas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
