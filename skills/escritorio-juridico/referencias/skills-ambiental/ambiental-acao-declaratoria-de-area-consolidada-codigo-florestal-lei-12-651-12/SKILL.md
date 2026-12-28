---
name: "ambiental-acao-declaratoria-de-area-consolidada-codigo-florestal-lei-12-651-12"
description: "Estrutura análise e, havendo controvérsia e interesse processual concretos, ação declaratória sobre o regime jurídico de área rural consolidada. Examina a ocupação anterior a 22/07/2008, as exigências próprias de APP e Reserva Legal e os limites do reconhecimento pretendido, sem tratar uso histórico como licença ou anistia geral. Use quando: - Divergência comprovada sobre data, natureza ou extensão de uso rural consolidado - Exigência de recomposição, auto ou decisão cuja base conflite com o regime legal efetivamente aplicável - Necessidade de distinguir continuidade permitida em APP, déficit histórico de RL e supressão lícita à época - Preparação de requerimento administrativo ou demanda judicial cabível, com documentação e laudo técnico"
---

# 100022 — Ação Declaratória de Área Consolidada (Código Florestal — Lei 12.651/12) (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura análise e, havendo controvérsia e interesse processual concretos, ação declaratória sobre o regime jurídico de área rural consolidada. Examina a ocupação anterior a 22/07/2008, as exigências próprias de APP e Reserva Legal e os limites do reconhecimento pretendido, sem tratar uso histórico como licença ou anistia geral.

## Quando usar

- Divergência comprovada sobre data, natureza ou extensão de uso rural consolidado
- Exigência de recomposição, auto ou decisão cuja base conflite com o regime legal efetivamente aplicável
- Necessidade de distinguir continuidade permitida em APP, déficit histórico de RL e supressão lícita à época
- Preparação de requerimento administrativo ou demanda judicial cabível, com documentação e laudo técnico

## Prompt

Atue como advogado ambiental e agrário. Examine o enquadramento da área rural e elabore parecer ou minuta declaratória somente se houver relação jurídica controvertida, legitimidade, competência e interesse processual demonstrados. A adesão ao PRA não depende universalmente de sentença prévia.

1. Solicite município/UF, titular/possuidor, matrícula e histórico de fracionamentos, área em hectares e módulos fiscais em 22/07/2008, localização e fitofisionomia, polígono e uso alegado, CAR/análise/PRA, auto ou decisão impugnada, ciência, processo e prazos. Reúna imagens datadas com metodologia e laudo, documentos contemporâneos, autorizações e demais provas; ITR ou CAR isolado não demonstra toda a ocupação nem titularidade.
2. Aplique a definição do art. 3º, IV, da Lei 12.651/2012: ocupação antrópica preexistente a 22/07/2008, com edificações, benfeitorias ou atividades agrossilvipastoris, admitido pousio nos termos legais. Identifique exatamente a área e a prova temporal, com lacunas marcadas [VERIFICAR].
3. Separe os regimes: APP dos arts. 61-A a 63; RL do art. 66; pequeno imóvel histórico do art. 67; supressão lícita conforme lei da época do art. 68. Consolidação não elimina todas as obrigações nem permite novas conversões. Examine normas específicas de bioma, UC, territórios protegidos e restrições da UF e decisões aplicáveis.
4. Nas APPs ao longo de cursos d'água naturais, confronte as faixas dos §§ 1º a 4º do art. 61-A com a área histórica do imóvel (§ 8º). Para mais de quatro módulos fiscais, o § 4º, II, remete ao PRA, observado mínimo de 20 e máximo de 100 metros; não use fórmula universal de metade da largura do rio. Nascentes, lagos, veredas, situações de risco, limites de recomposição e demais hipóteses exigem seus próprios dispositivos. Solicite cálculo técnico e demonstre os critérios realmente incidentes.
5. Identifique o ato e os efeitos pretendidos. Arts. 59 e 60 exigem verificação de datas, elegibilidade, termo e cumprimento para efeitos administrativos/penais específicos; mera inscrição no CAR não suspende automaticamente todo processo ou sanção. O dever de reparar e as obrigações técnicas não desaparecem pela declaração abstrata.
6. Consulte a ADC 42 e ADIs correlatas, distinguindo dispositivo, interpretação e embargos posteriores; em 24/10/2024 o STF manteve o bioma no art. 48, § 2º. Não afirme que o STF validou indistintamente todas as regras do Código ou tornou inaplicável qualquer norma estadual mais protetiva.
7. Estruture a peça adequada: competência e partes, interesse declaratório (CPC, arts. 19 e 20), cronologia, delimitação georreferenciada a conferir, prova, regime específico e confronto com o ato. Fundamente eventual tutela pela probabilidade, perigo e alcance delimitado. Pedidos em letras: declaração da relação jurídica e obrigações concretas; revisão/anulação do ato identificado se cabível; prova técnica, contraditório e demais requerimentos compatíveis. Evite imunidade a fiscalizações futuras ou liberação genérica de novas intervenções.

Entregue quadro de fatos provados e pendentes, matriz do regime legal, riscos e alternativas, minuta condicionada e lista de documentos/fontes a conferir. Cite apenas precedentes efetivamente consultados, com questão e alcance. Não invente prova, levantamento, validação de CAR ou conclusão técnica; a assinatura e o protocolo dependem de revisão profissional.

## Dicas

- A data de corte exige prova espacial e temporal da área concreta, além da área histórica do imóvel relevante ao regime.
- A regra de APP consolidada não é a mesma da RL e não cobre toda espécie de ocupação.
- Para imóvel superior a quatro módulos, art. 61-A, § 4º, II, exige o tratamento do PRA entre 20 e 100 metros; a antiga fórmula da metade do rio não é regra atual universal.
- O reconhecimento deve delimitar a relação jurídica e o ato discutido, preservando obrigações de conservação, recuperação e controle aplicáveis.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
