---
name: "trabalhista-recurso-de-oficio-remessa-necessaria-em-materia-trabalhista-art-496-cpc-sumula-303-tst"
description: "Verifica cabimento, dispensas e efeitos da remessa necessária trabalhista, conforme ente, liquidez, valor, matéria e regras especiais. Use quando: Diante de decisão contrária à Fazenda Pública, para examinar reexame obrigatório e recursos voluntários sem confundi-los."
---

# 100044 — Recurso de Ofício (Remessa Necessária) em Matéria Trabalhista (art. 496 CPC + Súmula 303 TST) (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Verifica cabimento, dispensas e efeitos da remessa necessária trabalhista, conforme ente, liquidez, valor, matéria e regras especiais.

## Quando usar

Diante de decisão contrária à Fazenda Pública, para examinar reexame obrigatório e recursos voluntários sem confundi-los.

## Prompt

Analise remessa necessária trabalhista, sem presumir cabimento ou dispensa apenas pela presença de ente público.
1. Identifique pessoa jurídica, natureza da decisão, matéria, valor certo/líquido, data e rito. Confira DL779/1969, Súmula303/TST, CPC496 e leis especiais. Empresas estatais não recebem indiscriminadamente prerrogativas fazendárias; verifique regime específico.
2. Na hipótese geral, limites de dispensa por valor certo e líquido INFERIOR a1000 salários mínimos para União/autarquias/fundações públicas federais;500 para Estados/DF, suas autarquias/fundações e municípios capitais;100 para demais municípios e entidades abrangidas. Município populoso não equivale a capital. Na fronteira de igualdade, confronte expressamente a redação do CPC (inferior) com a Súmula303 (não ultrapassar) e jurisprudência trabalhista aderente; não certifique dispensa nem imponha remessa com base apenas em uma redação isolada. Sentença ilíquida ou valor meramente arbitrado às custas não prova automaticamente dispensa.
3. Examine outras dispensas do CPC496,§4 e Súmula303: precedente/súmula ouOJ pertinente, repetitivo, IRDR/IAC ou orientação administrativa vinculante nos termos aplicáveis. Demonstre correspondência efetiva com fundamento da decisão; exceder limite monetário não torna remessa inevitável se outra dispensa incidir.
4. Distinga sentença comum, mandado de segurança, ação rescisória e outras hipóteses especiais; não aplique os mesmos limites indistintamente. Analise eventual interesse contributivo da União por norma própria, sem confundir toda condenação trabalhista com sentença contrária à Fazenda.
5. Remessa não substitui recurso voluntário nem é recurso com prazo próprio da parte. Identifique capítulos recorridos, sucumbência e necessidade de recurso tempestivo. Prazos de recurso e resposta dependem da parte, prerrogativas legais e intimação; prazo dobrado do ente não dobra automaticamente prazo da parte privada. Conte conforme regra pertinente, sem data inventada.
6. Enquanto pendente reexame efetivamente obrigatório, examine eficácia e trânsito conformeCPC496 eSúmula423/STF; certidão indevida não resolve sozinha a falta de remessa. Avocação e correção do andamento exigem procedimento próprio. Não agrave condenação apenas em remessa, respeitando limites e eventual recurso adverso.
7. Execução: diferencie liquidação/atos preparatórios de satisfação, obrigação de fazer de pagamento,RPV de precatório. Não afirme prazo comum de cumprimento voluntário após mera confirmação peloTRT; confira trânsito, regimeCPC534/535 eCF100. Não conclua que qualquer ato provisório é impossível ou inútil.
8. Entregue conclusão motivada, quadro de critérios, providências cabíveis e pendências; só peça trânsito se todas as condições forem verificadas. Prescrição intercorrenteCLT11-A tem pressupostos próprios e não nasce automaticamente da pendência de remessa. Confira fontes oficiais e não invente exceções.

## Dicas

Capital é critério jurídico, não tamanho populacional. Para dispensa quantitativa, confira liquidez e redaçõesCPC/Súmula303; na igualdade, valide jurisprudência aderente antes de concluir. Examine dispensas por fundamento e regimes especiais. Remessa não substitui recurso, e confirmação peloTRT não implica pagamento voluntário imediato.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
