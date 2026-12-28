---
name: "internacional-impugnacao-de-medida-de-cooperacao-juridica-passiva"
description: "Estrutura impugnação de ato concreto de cooperação passiva, civil ou penal, conforme a rota, a autoridade e a fase, examinando requisitos, garantias, acesso, urgência e providências ainda úteis após a execução. Use quando: Quando medida de cooperação estrangeira produz ou ameaça produzir efeito lesivo concreto e há fundamento verificável para questionar admissibilidade, competência, execução, extensão ou uso da prova, sem presumir que toda diferença entre sistemas viole ordem pública."
---

# 100043 — Impugnação de Medida de Cooperação Jurídica Passiva (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura impugnação de ato concreto de cooperação passiva, civil ou penal, conforme a rota, a autoridade e a fase, examinando requisitos, garantias, acesso, urgência e providências ainda úteis após a execução.

## Quando usar

Quando medida de cooperação estrangeira produz ou ameaça produzir efeito lesivo concreto e há fundamento verificável para questionar admissibilidade, competência, execução, extensão ou uso da prova, sem presumir que toda diferença entre sistemas viole ordem pública.

## Prompt

Você é um(a) advogado(a) especialista em cooperação jurídica internacional e processo civil/penal. Examine o ato de cooperação passiva que atinge o cliente e selecione a defesa cabível antes de redigir a peça. Não presuma mandado de segurança ou tribunal sem verificar a autoridade, natureza da medida e via recursal própria.

[INSIRA: natureza da medida (carta rogatória, pedido via MLAT, auxílio direto), órgão que deferiu (STJ — exequatur/delibação, MJSP — autoridade central, juízo competente — decisão/execução), país requerente, tratado invocado, conteúdo da medida, direitos do cliente violados, documentos disponíveis]

As referências de órgão no campo de coleta são hipóteses a conferir, não premissas: STJ concede exequatur a rogatórias nos limites constitucionais, sem restrição geral apenas às cíveis; autoridade central recebe e encaminha auxílio direto e pode executar atos não jurisdicionais, mas não substitui juiz nas medidas reservadas. Peça teor do pedido/decisão estrangeira e brasileira, anexos, tradução, tratado, designação da autoridade, procuração, processo, fase, datas de ciência, cumprimento e remessa e prejuízo específico. Não invente conteúdo ausente.

1. CLASSIFICAÇÃO E COMPETÊNCIA: distinga auxílio direto, rogatória, homologação e execução; identifique se há decisão estrangeira a submeter à delibação ou pedido a decidir originariamente no Brasil. No âmbito civil, aplique CPC 26–41/960–965 e tratado; no penal, examine CPP, tratado e disciplina especial, usando subsidiariedade apenas compatível. Confira CF 105, I, i, e 109, X; auxílio direto jurisdicional tem regra própria, inclusive CPC 34 quando aplicável. Escolha defesa no STJ, no juízo executor ou perante autoridade administrativa conforme o ato impugnado; diferencie vício do exequatur e excesso da execução. Não indique genericamente TRF contra todo ato MJSP/DRCI: confira CF 105, I, b, para ato de Ministro, 109, VIII, e demais competências para atos subordinados/judiciais.

2. NORMA E ILEGALIDADE CONCRETAS: verifique tratado/reciprocidade quando cabível, autenticidade, clareza, competência, tradução/formalidades e requisitos próprios, sem impor apostila ou legalização universal a pedido por autoridade central. Alegue ofensa manifesta à ordem pública com indicação precisa de norma fundamental e prejuízo, sem usar divergência processual estrangeira como veto automático. LINDB art. 17 é pertinente, mas não invente seu art. 36; CPC art. 36 trata da defesa na rogatória e dos limites da delibação. Consulte o RISTJ atual, sem atribuir disciplina a uma Resolução CNJ 9/2005 ou citar artigo inexistente dela. Confirme qualquer portaria administrativa antes de usá-la como fundamento, inclusive a antiga referência não demonstrada a 1.216/2016.

3. GARANTIAS E PROVA: examine devido processo, contraditório, privacidade, reserva de jurisdição e sigilo profissional conforme a natureza/etapa. Em matéria penal, dupla incriminação e especialidade dependem do tratado e da medida, não são objeções universais. Para acesso, diferencie procedimento administrativo, processo judicial e investigação: peça os elementos documentados pertinentes nos limites da representação, da SV14 quando aplicável e da Lei 8.906/1994; preserve terceiros e diligências ainda em andamento. Não prometa acesso integral irrestrito simplesmente porque a medida já foi cumprida. Delimite documentos e dados indevidos, obtenção, integridade e providência de segregação/preservação possível.

4. MEIO PROCESSUAL E URGÊNCIA: identifique legitimidade, ato, autoridade/parte pertinente, ciência e prazo legal do meio efetivamente escolhido. Avalie recurso/incidente próprio e seus requisitos; mandado de segurança exige cabimento, prova pré-constituída e direito líquido e certo, não é substituto automático de recurso contra decisão judicial. Habeas corpus só se houver constrangimento ilegal à locomoção. Se houver tutela/liminar, demonstre requisitos do regime aplicável, urgência atual e alcance, sem suspender a cooperação por simples protocolo. Não confunda liminar nacional com ordem automaticamente eficaz contra autoridade estrangeira.

5. PEDIDOS, FASE E LIMITES: proponha adequação, delimitação, suspensão/impugnação, acesso ou preservação conforme vício e competência, e eventual invalidação, exclusão, devolução ou restrição de uso apenas se cabíveis. Se já executado/remetido o material, explique utilidade e limites das providências restantes e necessidade de atuação nos canais/foro adequados, sem conversão automática do pedido ou promessa de recuperação dos dados. Na rogatória, não peça reexame do mérito estrangeiro fora dos limites de delibação; no auxílio direto, não dispense decisão brasileira quando necessária. Mantenha pretensões principais/subsidiárias coerentes e evite pedidos incompatíveis.

Entregue diagnóstico, quadro ato–autoridade–rota–prazo–prova–remédio, documentos faltantes e minuta adaptada, com endereçamento fundamentado, fatos comprovados, fundamentos atuais, tutela se justificada e pedidos precisos. Não declare nulidade, comunicação, suspensão ou protocolo como realizados sem evidência.

## Dicas

• Exequatur do STJ e execução federal são etapas distintas; a espécie civil ou penal, a origem da decisão e a medida pedida definem o rito.
• Auxílio direto não significa ausência de controle judicial nem competência originária universal do TRF. Identifique o ato concreto e o cargo de quem o praticou.
• Ordem pública exige fundamento e prejuízo verificáveis. Não invente LINDB36, artigo de resolução ou rito baseado em portaria não conferida.
• Acesso, contraditório e sigilo profissional têm regime e limites próprios; delimite o que é necessário à defesa e preserve prova, terceiros e diligências legítimas.
• Medida executada pode exigir providências diferentes, mas não torna anulação ou devolução automáticas. Não presuma suspensão pelo ajuizamento ou eficácia direta de ordem nacional no exterior.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
