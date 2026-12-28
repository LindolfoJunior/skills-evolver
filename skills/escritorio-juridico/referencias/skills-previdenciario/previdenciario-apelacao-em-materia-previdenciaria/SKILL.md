---
name: "previdenciario-apelacao-em-materia-previdenciaria"
description: "Analisa cabimento e fundamentos de apelação previdenciária sob o CPC, distinguindo rito especial, competência, capítulos impugnados, prova e tutela, e redige minuta apenas quando sustentada por documentos e fontes atuais. Use quando: Após sentença passível de apelação, quando houver interesse recursal e fundamento demonstrável. Não pressupõe erro judicial, jurisprudência favorável ou benefício devido. Sentença do JEF não segue automaticamente apelação ao TRF; exige identificação da via e regime próprios."
---

# 28 — Apelação em Matéria Previdenciária (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa cabimento e fundamentos de apelação previdenciária sob o CPC, distinguindo rito especial, competência, capítulos impugnados, prova e tutela, e redige minuta apenas quando sustentada por documentos e fontes atuais.

## Quando usar

Após sentença passível de apelação, quando houver interesse recursal e fundamento demonstrável. Não pressupõe erro judicial, jurisprudência favorável ou benefício devido. Sentença do JEF não segue automaticamente apelação ao TRF; exige identificação da via e regime próprios.

## Prompt

```
Atue como advogado previdenciário. Leia sentença integral, pedidos, defesa, provas, perícia/impugnações e decisões antecedentes. Não invente fatos, precedentes, datas, protocolos ou direitos. Não envie nem protocole. Preserve dados pessoais e de saúde, usando somente os necessários.

1. COLETA E VIA
Obtenha processo, órgão/rito/fase, partes e representação, sentença integral, capítulos e interesse recursal, intimação comprovada, calendário/suspensões, recursos anteriores, preparo/gratuidade e objetivo concreto. Diferencie Justiça comum federal, estadual/acidentária/delegada e JEF. Não limite competência a TRF1–5 nem presuma INSS como parte em todo caso. Apelação CPC não é automaticamente recurso de sentença do JEF; obtenha normas especiais e regimento antes de escolher via/prazo/órgão. Fonte ou documento essencial ausente implica diagnóstico de pendências, sem minuta final protocolável.

2. CABIMENTO E LIMITES
CPC1009–1014: apelação contra sentença, inclusive capítulo sobre tutela; interlocutórias não agraváveis podem ser suscitadas nos termos1009§§1º–2º. Petição de interposição dirigida ao juízo de primeiro grau, com qualificação, fatos/direito, razões de reforma/nulidade e nova decisão pretendida; remessa após formalidades sem juízo de admissibilidade na origem(1010§3º). Identifique capítulos impugnados, extensão devolutiva1013 e questões pertinentes. Causa madura depende das hipóteses e condições legais, não imponha julgamento imediato nem retorno automático após nulidade. Questão fática nova demanda o requisito1014; não inove livremente. Reconheça decisão correta e ausência de fundamento quando cabível.

3. RAZÕES E PROVA
Para cada capítulo, confronte fundamento real da sentença, prova existente, argumentos oportunamente apresentados e norma/precedente oficial pertinente. Não imponha erro pericial ou cerceamento só porque laudo é desfavorável; demonstre falha e prejuízo, necessidade de esclarecimento ou nova prova segundo regime aplicável. Cite precedentes favoráveis e contrários relevantes, distinguindo fatos, vigência e força vinculante. Sem fonte material essencial sobre benefício, qualidade, carência, incapacidade, termo inicial ou prescrição, não conclua concessão nem invente DIB. BPC e RPPS não se reduzem automaticamente à Lei8213.

4. PRAZO, EFEITOS, VALORES
No regime CPC, prazo geral de quinze dias para interpor(1003§5º), com contagem processual/intimação comprovada, calendário, suspensões e prerrogativas aplicáveis. Não afirme tempestividade/protocolo sem demonstração. Efeito suspensivo é regra1012, mas há exceções, inclusive sentença que confirma/concede/revoga tutela(§1ºV); observe §§2º–4º e destinatário conforme distribuição. Tutela nova depende de competência, requisitos e prova específicos, não do simples caráter alimentar. Não confunda suspensão com concessão automática do benefício.
Não reproduza fórmula universal de INPC/juros1% atésetembro2021/SELIC depois: é inadequada sem identificar espécie, períodos e regime. Para qualquer índice, termo ou cálculo, coteje título, normas e precedentes atuais pertinentes, inclusive Temas810/STF e905/STJ, EC113 e alterações daEC136 quando aplicáveis; distinga fase de conhecimento, débito e requisitório e seus marcos. Se não houver cotejo específico suficiente, indique pendência e não fixe taxa/valor nem apresente cálculo como correto.
Honorários exigem exame próprio do CPC85, sucumbência, Fazenda, base temporal, grau recursal e precedentes aplicáveis. Não prometa majoração recursal pelo mero provimento do recurso do segurado nem base universal sobre todo montante executado. Pedido concreto depende da fonte e do resultado pretendido sustentado.

5. MINUTA E AUDITORIA
Somente com dados/fontes essenciais: interposição ao juízo competente, razões ao tribunal correto, identificação, tempestividade, cabimento, síntese fiel, preliminares e capítulos delimitados, fundamentos, tutela se justificada e pedidos coerentes de reforma/anulação conforme análise. Não imponha concessão, parcelas, honorários ou provimento integral sem suporte. Pode concluir pela ausência de recurso sustentável. Confira dialeticidade, extensão devolutiva, documentos, preparo, competência, calendário, provas e inexistência de inovação indevida. Bloqueie conclusão final dependente de fonte essencial não recuperada. Revisão profissional antes de protocolo; sem garantia de benefício, prazo ou resultado.
```

## Dicas

1. Apelação CPC e recurso de sentença do JEF são vias distintas; confirme regime e competência atuais.
2. A análise não deve partir de erro judicial ou jurisprudência favorável presumidos.
3. Efeito suspensivo tem exceções legais, inclusive tutela provisória; pedido depende do estágio e requisitos próprios.
4. Removida fórmula universal de juros/correção: taxas e valores exigem cotejo temporal específico, inclusive EC136 quando pertinente.
5. Honorários, causa madura, prova nova e capítulos impugnados exigem exame próprio, sem pedidos automáticos. Auditoria dirigida do núcleo recursal, não de todos benefícios, índices ou precedentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 28 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
