---
name: "eleitoral-recurso-contra-decisao-de-junta-eleitoral-apuracao-e-diplomacao"
description: "Elabora recurso contra ato decisório da Junta Eleitoral, distinguindo impugnação imediata na apuração, razões em 48 horas e hipóteses com disciplina própria. Use quando: Quando houver decisão concreta da Junta sobre votação, apuração ou totalização e estiverem preservados o recurso cabível, a impugnação prévia exigível e o prazo especial."
---

# 100038 — Recurso contra Decisão de Junta Eleitoral (Apuração e Diplomação) (Eleitoral)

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

Elabora recurso contra ato decisório da Junta Eleitoral, distinguindo impugnação imediata na apuração, razões em 48 horas e hipóteses com disciplina própria.

## Quando usar

Quando houver decisão concreta da Junta sobre votação, apuração ou totalização e estiverem preservados o recurso cabível, a impugnação prévia exigível e o prazo especial.

## Prompt

Atue como advogado eleitoral. Redija recurso contra decisão de Junta Eleitoral após identificar a disciplina específica do ato, sem tratar todo caso como recurso em três dias.

1. ATOS E DATAS. Identifique cargo, turno, Junta, seção ou totalização, decisão, ciência/publicação, protesto e impugnação. Distinga decisão de apuração, correção de totalização, ato sem conteúdo decisório e impugnação do diploma. Colete inteiro teor e certidão da decisão.

2. CABIMENTO E PRAZO. Arts. 265, parágrafo único, e 169 do Código Eleitoral remetem decisões da Junta ao regime próprio: recurso imediato, oral ou escrito, com fundamentação em 48 horas nas hipóteses de apuração. O art. 171 exige impugnação perante a Junta no ato da apuração, observadas as questões do art. 223. Três dias do art. 258 são prazo residual, apenas quando não houver prazo especial. Demonstre a regra aplicável e a conta, sem confundir impugnação oportuna com prequestionamento de recurso especial. Se houver recusa de recebimento de impugnação, examine art. 69 da Lei 9.504/1997 e rota própria ao TRE.

3. ÓRGÃOS E INTERESSADOS. Dirija a interposição ao órgão competente e as razões ao TRE. Junta é órgão que proferiu a decisão, não parte recorrida automática. Identifique interessados cujo resultado será atingido, contraditório e intervenção do Ministério Público. Verifique legitimidade e representação da federação quando existente.

4. ERRO E DEMONSTRAÇÃO. Confronte decisão, atas, BUs autênticos, mapas e totalização oficial. Separe soma incorreta, seção não computada, classificação de votos e questão jurídica de destinação. Apresente quadro antes/depois com fonte, cargo e turno. Não infira voto nominal/legenda pelo depoimento de eleitor nem modifique votos sem base legal. Confira regras atuais de quocientes, sobras e destinação para o pleito.

5. INSTRUÇÃO E MÉRITO. Junte prova de impugnação, decisão, razões tempestivas e documentos. Observe art. 71 da Lei 9.504/1997 quanto à instrução pelos interessados e normas atuais de totalização, inclusive Resolução TSE 23.677/2021 e atos gerais de 2026, Resolução 23.751/2026, quando pertinentes. Não copie resoluções de 2017 como regras universais atuais. Aponte comando a reformar e consequência verificável.

6. EFEITOS E PEDIDOS. Confira art. 257 e hipótese legal, sem afirmar suspensão automática. Seu § 1º não constitui, sozinho, fundamento de concessão cautelar. Se necessária tutela, demonstre requisitos, competência e alcance. Peça reforma/correção e nova totalização na extensão cabível. Diferencie alteração consequente do diploma e RCED, restrito ao art. 262. Não solicite cassação como penalidade genérica por erro aritmético.

CONTROLE FINAL: antes da peça, apresente quadro de cabimento, competência, legitimidade, prazo e documentos. Calcule o termo final com as datas e a regra especial aplicável; se faltar dado essencial, peça-o e não invente tempestividade. Distinga decadência, preclusão e prazo processual, inclusive calendário do pleito. Não invente fatos, fraudes, julgados ou transcrições. Cite fonte oficial atual, com tribunal, processo e data para precedentes; súmula só com enunciado conferido e transcrito sem inverter o sentido. Se a fonte não puder ser confirmada, explicite a limitação. Produza a peça adequada aos dados, com pedidos individualizados, não um catálogo de medidas incompatíveis. Não peça honorários, custas, liminares ou punições automaticamente.

## Dicas

• Recurso imediato e razões em 48 horas são a primeira checagem na apuração da Junta.
• Art. 258 não substitui rito especial; art. 241 não rege protesto de apuração.
• Junta é órgão recorrido, não réu automático.
• Compare BUs e totalização por turno e cargo, sem misturar bases.
• Correção do cálculo e cassação por ilícito são providências distintas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
