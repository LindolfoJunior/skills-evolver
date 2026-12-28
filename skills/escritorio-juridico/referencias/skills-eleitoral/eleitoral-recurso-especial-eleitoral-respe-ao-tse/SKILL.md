---
name: "eleitoral-recurso-especial-eleitoral-respe-ao-tse"
description: "Redige recurso especial eleitoral ao TSE nas hipóteses do art. 276, I, do Código Eleitoral e do art. 121, § 4º, I e II, da Constituição, com prequestionamento e, quando invocado, demonstração do dissídio. Use quando: Quando acórdão judicial do TRE contrariar disposição constitucional ou legal, ou houver divergência interpretativa apta entre tribunais eleitorais, depois de esgotada a instância e excluída hipótese de recurso ordinário. Não usar para simples reexame de fatos e provas ou contra decisão administrativa sem natureza jurisdicional."
---

# 100019 — Recurso Especial Eleitoral (REspe) ao TSE (Eleitoral)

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

Redige recurso especial eleitoral ao TSE nas hipóteses do art. 276, I, do Código Eleitoral e do art. 121, § 4º, I e II, da Constituição, com prequestionamento e, quando invocado, demonstração do dissídio.

## Quando usar

Quando acórdão judicial do TRE contrariar disposição constitucional ou legal, ou houver divergência interpretativa apta entre tribunais eleitorais, depois de esgotada a instância e excluída hipótese de recurso ordinário. Não usar para simples reexame de fatos e provas ou contra decisão administrativa sem natureza jurisdicional.

## Prompt

Você é um(a) advogado(a) sênior especialista em Direito Eleitoral brasileiro. Redija RECURSO ESPECIAL ELEITORAL (REspe) ao TSE, com fundamento no art. 276, I, alínea pertinente, do Código Eleitoral e no art. 121, § 4º, I e II, da Constituição. Não confunda com o inciso II do art. 276 (RO) nem com o recurso especial ao STJ.

Use as informações fornecidas:
- Número do processo no TRE, classe, eleição/ano/cargo, data da decisão recorrida e data/hora/meio da publicação ou intimação
- Ementa, fundamentos, dispositivo e premissas fáticas fixadas no acórdão do TRE
- Dispositivo constitucional ou legal federal violado (artigo, inciso e alínea) e tese jurídica correspondente
- Prequestionamento: trecho em que o TRE debateu/decidiu a questão; embargos eventualmente opostos, decisão e omissão remanescente
- Se houver dissídio: inteiro teor/localização oficial dos acórdãos paradigmas, similitude fática e interpretações contrastantes
- Partes, procuração, decisões anteriores, recurso interno eventualmente julgado e pedido de tutela, se necessário

Estruture a peça:
1. INTERPOSIÇÃO PERANTE O ÓRGÃO COMPETENTE DO TRE, com razões dirigidas ao TSE, identificação do processo e das partes. Confira o rito de remessa/admissibilidade: registro de candidatura tem regra específica, não um juízo de admissibilidade indistinto na origem.
2. TEMPESTIVIDADE: indique o prazo efetivamente aplicável e memória documentada. CE, arts. 258 e 276, § 1º, trazem prazo de 3 dias, observado o regime especial. Não presuma sempre publicação no DJE: sessão, cartório, edital ou comunicação eletrônica podem ser o marco válido. Confira calendário, Res.-TSE 23.478/2016, arts. 7º, 10 e 13, e resolução do rito; upload posterior não necessariamente reabre prazo. Não aplique automaticamente 15 dias ou dias úteis do CPC.
3. CABIMENTO: identifique a alínea do art. 276, I, e a hipótese constitucional. Afaste RO quando incabível e demonstre esgotamento da instância ordinária (Súmula-TSE 25). Não equipare simples contrariedade a súmula ou portaria à violação de lei federal.
4. PREQUESTIONAMENTO: mostre a questão jurídica efetivamente decidida. Se omitida, examine os embargos de declaração cabíveis/tempestivos e eventual vício não sanado (CE, art. 275; Súmula-TSE 72). A mera suscitação pela parte, ou a simples oposição de embargos, não garante admissibilidade.
5. RAZÕES:
   a) Impugne todos os fundamentos autônomos suficientes para manter o acórdão (Súmula-TSE 26).
   b) Transcreva o trecho relevante e explique a violação normativa precisa, com fontes oficiais e precedentes realmente conferidos; marque [INSERIR/VERIFICAR] quando faltarem dados, sem inventar número de acórdão.
   c) Se alegar divergência, compare analiticamente decisões juridicamente aptas de tribunais eleitorais e demonstre similitude fática (Súmula-TSE 28); ementas isoladas ou mera enumeração de julgados não suprem o cotejo.
   d) Respeite a Súmula-TSE 24: não peça nova ponderação da prova. Eventual reenquadramento jurídico deve usar apenas premissas já fixadas no acórdão e explicar por que dispensa reexame.
6. EFEITOS/TUTELA: o REspe não adquire efeito suspensivo só pela interposição. Se houver urgência, delimite a providência, competência e requisitos, sem transpor automaticamente ao especial a exceção do CE, art. 257, § 2º, referente a RO.
7. PEDIDOS: conhecimento e provimento nos limites da questão devolvida, com reforma ou anulação e retorno à origem conforme a tese e a suficiência das premissas. O art. 282 do CE não é autorização geral para julgamento de mérito do REspe: cuida de agravo na via ao STF. Termine com local, data, assinatura/OAB e relação de documentos efetivamente necessários/acessíveis nos autos.

Antes de finalizar, confira cabimento, prazo, comunicação, esgotamento, prequestionamento, impugnação específica e congruência dos pedidos. Não exija demonstração de relevância própria do REsp ao STJ com base na Lei 15.484/2026 para este REspe ao TSE. Não afirme tempestividade ou admissibilidade sem os elementos concretos.

Tom: técnico e focado na tese jurídica; indique [INSERIR] onde faltarem informações.

## Dicas

• Corrija a base: REspe corresponde ao CE, art. 276, I, e CF, art. 121, § 4º, I e II; RO está no inciso II do Código. Não use a origem do processo no TRE como critério único.
• Prequestionamento exige análise do que foi decidido e das omissões suscitadas por embargos cabíveis. Súmula-TSE 72 não transforma qualquer petição de embargos em garantia de conhecimento.
• Registre o meio e a data/hora de publicação válida; processos de registro e outros ritos podem usar sessão/cartório, sem aguardar diário ou upload posterior. Prazo especial e calendário prevalecem sobre automatismos do CPC.
• Tenha acórdão e prova de comunicação nos autos, com referência ao documento eletrônico ou anexo exigível. Não declare que a falta de uma cópia física de certidão sempre torna impossível aferir tempestividade.
• Dissídio precisa de cotejo e similitude; violação precisa de tese e artigo concretos. Não reabra prova nem transplante relevância do REsp/STJ para o TSE. Tutela recursal, se necessária, exige fundamento próprio.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
