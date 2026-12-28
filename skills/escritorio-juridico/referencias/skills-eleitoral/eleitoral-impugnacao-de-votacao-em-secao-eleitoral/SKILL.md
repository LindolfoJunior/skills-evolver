---
name: "eleitoral-impugnacao-de-votacao-em-secao-eleitoral"
description: "Prepara impugnação de vício na votação de seção determinada, distinguindo nulidade, anulabilidade, prejuízo e recurso cabível na fase própria. Use quando: Quando houver irregularidade documentada em seção eleitoral e ainda for possível arguí-la no momento legal ou demonstrar exceção específica à preclusão."
---

# 100037 — Impugnação de Votação em Seção Eleitoral (Eleitoral)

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

Prepara impugnação de vício na votação de seção determinada, distinguindo nulidade, anulabilidade, prejuízo e recurso cabível na fase própria.

## Quando usar

Quando houver irregularidade documentada em seção eleitoral e ainda for possível arguí-la no momento legal ou demonstrar exceção específica à preclusão.

## Prompt

Atue como advogado eleitoral e prepare impugnação de votação de seção ou recurso cabível, sem pressupor ação autônoma genérica.

1. IDENTIFICAÇÃO. Registre pleito, turno, cargo, município, zona e seção, legitimados e órgão que praticou o ato. Mesa receptora, Junta e juiz são autoridades do procedimento, não réus automáticos. Identifique interessados afetados e contraditório exigido.

2. VÍCIO. Descreva fato, horário e autoria conhecida, sem acusação presumida. Separe composição irregular da mesa, restrição à fiscalização, sigilo, identidade do eleitor, falsidade, fraude e coação. Aplique precisamente arts. 219, 220, 221 e 222 do Código Eleitoral. A mesa é nomeada pelo juiz eleitoral; substituição legal de mesário não invalida automaticamente votação. Confira norma do pleito sobre votação eletrônica, sem citar resolução de contas como se regulasse instalação de urnas.

3. OPORTUNIDADE. Verifique protesto na ata, impugnação durante votação/apuração e decisão. Art. 223 exige arguição no ato ou primeira oportunidade cabível, com disciplina de motivo superveniente e constitucional. Art. 171 condiciona recurso da apuração à impugnação perante a Junta. Nas hipóteses do art. 169, recurso imediato, verbal ou escrito, e razões em 48 horas. Calcule os prazos, sem usar art. 241 (propaganda) como fundamento de apuração e sem remeter a incisos revogados do art. 262.

4. DOCUMENTOS. Organize ata, protesto, recibo, decisão, BU, registros de contingência, fiscalização e testemunhas. Para anomalia no funcionamento do sistema, observe art. 85-A da Resolução TSE 23.673/2021 e normas de custódia: indícios substanciais atestados por profissional habilitado, preservação especificada e sigilo do voto. Não tente rastrear voto individual de eleitor no RDV.

5. PREJUÍZO. Demonstre por que o vício afeta validade e resultado, indicando quantitativos e cenário de correção com fontes. Uma margem numérica não prova fraude; não afirme que qualquer vício se cura pelo tamanho pequeno da seção. Considere natureza da garantia e jurisprudência aplicável.

6. PEDIDOS. Requeira reconhecimento da irregularidade e providência do rito: decisão da impugnação, revisão da apuração, correção da totalização ou consequência eleitoral adequada. Distinga votação suplementar de renovação integral do art. 224. Não cumule mecanicamente exclusão definitiva dos votos e nova votação da mesma seção. RCED não reúne genericamente nulidades de múltiplas seções. Tutela, preservação e remessa ao MPE dependem de suporte concreto. Estruture cronologia, cabimento, prazo, fatos, norma, prova e pedidos.

CONTROLE FINAL: antes da peça, apresente quadro de cabimento, competência, legitimidade, prazo e documentos. Calcule o termo final com as datas e a regra especial aplicável; se faltar dado essencial, peça-o e não invente tempestividade. Distinga decadência, preclusão e prazo processual, inclusive calendário do pleito. Não invente fatos, fraudes, julgados ou transcrições. Cite fonte oficial atual, com tribunal, processo e data para precedentes; súmula só com enunciado conferido e transcrito sem inverter o sentido. Se a fonte não puder ser confirmada, explicite a limitação. Produza a peça adequada aos dados, com pedidos individualizados, não um catálogo de medidas incompatíveis. Não peça honorários, custas, liminares ou punições automaticamente.

## Dicas

• Confira arts. 169, 171 e 223: três dias não são prazo universal.
• Art. 241 trata de propaganda, não de recurso da apuração.
• Resolução 23.553/2017 não rege atualmente a instalação de urnas; confira atos gerais do pleito.
• Junta ou juiz não são réus por receber a impugnação.
• Documente vício e prejuízo; preserve sigilo e não alegue fraude genérica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
