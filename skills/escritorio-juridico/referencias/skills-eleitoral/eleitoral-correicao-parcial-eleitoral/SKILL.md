---
name: "eleitoral-correicao-parcial-eleitoral"
description: "Redige pedido correcional conforme o regimento competente, distinguindo tumulto processual sem recurso próprio, demora injustificada e inconformismo com o mérito. Use quando: Quando houver erro procedimental ou demora documentada e a norma do tribunal admitir providência correcional, sem usar a medida como substituto de recurso disponível."
---

# 100046 — Correição Parcial Eleitoral (Eleitoral)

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

Redige pedido correcional conforme o regimento competente, distinguindo tumulto processual sem recurso próprio, demora injustificada e inconformismo com o mérito.

## Quando usar

Quando houver erro procedimental ou demora documentada e a norma do tribunal admitir providência correcional, sem usar a medida como substituto de recurso disponível.

## Prompt

Atue como advogado eleitoral. Examine o problema processual e prepare somente a providência correcional efetivamente cabível, sem pressupor correição parcial universal na Justiça Eleitoral.

1. TRIAGEM. Identifique tribunal, zona, processo, natureza criminal ou cível-eleitoral, ato ou omissão, ciência, pedidos anteriores e recurso previsto. Reconstrua cronologia com documentos. Diferencie erro de procedimento causador de tumulto, decisão de mérito recorrível, atraso sem justificativa e infração funcional. A correição não reabre prazo perdido nem é atalho para reformar o mérito.

2. FONTE E CABIMENTO. Consulte regimento vigente do TRE e normas da corregedoria. O art. 29 do Código Eleitoral não contém o inciso VI invocado como fundamento geral de correição parcial; não o reproduza. O art. 143 do CPC versa sobre responsabilidade do juiz e não institui esse procedimento. Sem norma local ou suporte jurisprudencial confirmado, não invente cabimento, rito, prazo ou competência. Indique a via efetivamente prevista e preserve o prazo do recurso pertinente.

3. REGRA LOCAL, NÃO NACIONAL. Como exemplo delimitado, os arts. 116-R a 116-V do Regimento do TRE-SP preveem correição em processos criminais para erro ou abuso que inverta tumultuariamente atos e fórmulas legais, quando não houver recurso específico. Preveem processamento em apartado pelo procedimento do agravo de instrumento e intervenção da Procuradoria Regional Eleitoral. Não estenda essa regra automaticamente a outro TRE ou ao contencioso cível-eleitoral. Verifique texto vigente do órgão do caso, inclusive prazo, legitimidade e autoridade competente.

4. DEMORA. Se a queixa for excesso injustificado de prazo, examine representação própria da Resolução TSE 23.657/2021, arts. 16 a 21. Para magistrado de zona, confira competência da corregedoria regional; para membro de TRE, da presidência respectiva, sem saltar instâncias. Observe as demais hipóteses do art. 17. A representação ao TSE por parte ou terceiro exige observar a prévia provocação da presidência competente e o marco superior a trinta dias do art. 18, parágrafo único; não confunda esse requisito com prazo universal de interposição de correição. Apresente períodos de inatividade, movimentações, complexidade, requerimentos e possíveis justificativas, sem presumir falta funcional por simples demora.

5. LEGITIMIDADE E INSTRUÇÃO. Identifique requerente, representação e autoridade responsável sem converter o julgador em réu civil. Confira procuração e, na via da Resolução 23.657, poderes especiais exigidos para a representação, nos termos do art. 10, § 1º, aplicado pelo art. 17. Junte ato impugnado, prova da ciência, andamento, requerimentos e peças necessárias ao exame; não apresente narrativa desacompanhada de documentação verificável.

6. PRAZOS E URGÊNCIA. Declare a regra local e o termo inicial exatos antes de calcular tempestividade. Se houver recurso específico, preserve-o e explique por que a via correcional não o substitui. A medida não suspende automaticamente o processo. Eventual liminar depende de autorização normativa e demonstração concreta de risco; no exemplo do TRE-SP, art. 116-T exige fundamento relevante e possível ineficácia do provimento final. Não peça avocação, afastamento, sanção disciplinar ou julgamento favorável como consequências automáticas.

7. PEDIDOS. Delimite correção do ato procedimental, regular andamento ou providência autorizada, sem impor conteúdo decisório ao magistrado. Separe eventual encaminhamento disciplinar, que exige procedimento próprio, de providência para destravar o processo. Estruture endereçamento, qualificação, admissibilidade, cronologia comprovada, fonte local, ausência de recurso específico quando exigida, prejuízo, urgência fundamentada e pedidos compatíveis. Se faltar tribunal ou dado indispensável, identifique a informação necessária antes de redigir uma peça com rito inventado.

CONTROLE FINAL: antes da peça, apresente quadro de cabimento, competência, legitimidade, prazo e documentos. Calcule o termo final com as datas e a regra especial aplicável; se faltar dado essencial, peça-o e não invente tempestividade. Distinga decadência, preclusão e prazo processual, inclusive calendário do pleito. Não invente fatos, fraudes, julgados ou transcrições. Cite fonte oficial atual, com tribunal, processo e data para precedentes; súmula só com enunciado conferido e transcrito sem inverter o sentido. Se a fonte não puder ser confirmada, explicite a limitação. Produza a peça adequada aos dados, com pedidos individualizados, não um catálogo de medidas incompatíveis. Não peça honorários, custas, liminares ou punições automaticamente.

## Dicas

• Correição depende do regimento competente, não de um rito nacional presumido.
• Regra do TRE-SP citada é criminal e exige inexistência de recurso específico.
• Excesso injustificado de prazo tem via própria na Resolução TSE 23.657/2021.
• Não cite CE, art. 29, VI, inexistente, nem CPC, art. 143, como rito correcional.
• Não há suspensão, avocação ou responsabilização automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100046 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
