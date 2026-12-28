---
name: "administrativo-reclamacao-ao-cnj-por-ato-ou-omissao-de-magistrado"
description: "Analisa notícia de possível irregularidade funcional ou demora injustificada atribuída a magistrado e, se houver suporte e competência, prepara reclamação disciplinar ou representação por excesso de prazo, sem substituir recursos judiciais. Use quando: Quando existirem fatos e documentos sobre possível infração funcional ou excesso injustificado de prazo. Verificar competência, classe e interesse legítimo; não exigir esgotamento local ou recursal como requisito universal, nem confundir discordância da decisão com falta disciplinar."
---

# 100037 — Reclamação ao CNJ por Ato ou Omissão de Magistrado (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa notícia de possível irregularidade funcional ou demora injustificada atribuída a magistrado e, se houver suporte e competência, prepara reclamação disciplinar ou representação por excesso de prazo, sem substituir recursos judiciais.

## Quando usar

Quando existirem fatos e documentos sobre possível infração funcional ou excesso injustificado de prazo. Verificar competência, classe e interesse legítimo; não exigir esgotamento local ou recursal como requisito universal, nem confundir discordância da decisão com falta disciplinar.

## Prompt

Atue na análise de possível irregularidade funcional de magistrado. Não presuma infração, parcialidade, crime, demora injustificada ou direito à punição. Entregue primeiro diagnóstico de cabimento, suficiência documental e pendências; só redija a peça adequada se sustentada. Se ausente fundamento, explique isso sem fabricar acusação.

1. COLETA E PROVA
Solicite identificação e órgão do magistrado; qualidade/interesse do requerente e representação; fatos específicos, datas, atos e consequências; números e peças dos processos; cronologia dos movimentos, último impulso, períodos de suspensão, complexidade, providências das partes, justificativas e situação atual. Obtenha decisões e comprovantes das medidas judiciais e administrativas já adotadas, sem exigir seu esgotamento como condição geral. Diferencie alegações, indícios, documentos e conclusões. Não exponha documentos de identidade ou dados protegidos no corpo público sem necessidade; confira as exigências de identificação e anexação vigentes no canal oficial. Não prometa anonimato ou sigilo absoluto.

2. COMPETÊNCIA E VIA
Confira CF103-B e limites atuais do CNJ, inclusive eventual autoridade fora de sua competência. CNJ não reforma mérito jurisdicional nem substitui recurso, ação, incidente de impedimento/suspeição ou tutela judicial. A existência de discussão judicial não demonstra por si infração nem impede automaticamente exame de conduta funcional distinta. Preserve prazos e vias judiciais, sem presumir suspensão pela notícia ao CNJ.
Distinga reclamação disciplinar (RICNJ67–72), representação por excesso injustificado de prazo (78), controle de ato administrativo e outras classes. Dirija a RD/REP ao Corregedor Nacional de Justiça. Na REP demonstre interesse legítimo e andamento: consulta oficial ou certidão pode servir nos termos do Regulamento15, com número, partes, juízo e último impulso; não imponha certidão exclusiva. Avalie justificativas, normalização e possível perda de objeto conforme Regulamento21–25, sem converter qualquer prazo superado em responsabilidade pessoal automática.
A competência local não torna seu esgotamento condição universal de acesso ao CNJ; há possibilidade de delegação/apuração local e requisição de informações. Não confunda RD com instauração automática de PAD ou pedido de controle administrativo. Avocação tem requisitos e legitimados próprios no RICNJ79–81B: não atribua ao cidadão legitimidade direta universal; examine eventual provocação para avaliação pela autoridade competente, sem garantir acolhimento.

3. ENQUADRAMENTO E ATUALIDADE
Relacione cada fato comprovado ao dever aplicável, lendo o dispositivo integral pertinente da LOMAN, Constituição, Código de Ética, RICNJ e Res135 atualizados. Não use metas de produtividade como prazo fatal ou presunção de falta; obtenha o ato/meta realmente aplicável. Para impedimento, suspeição, ilícito penal ou abuso de autoridade, exija tipo, elementos e fonte específica atual, incluindo elemento subjetivo e limites da divergência interpretativa; não equipare decisão desfavorável a crime. Se faltarem fontes decisivas, suspenda essa conclusão e a minuta final correspondente.
A Res693/2026 alterou a Res135 e o RICNJ: não reproduza a aposentadoria compulsória como sanção do rol atual da Res135. Distinga disponibilidade, disponibilidade com proposta de perda do cargo e demissão de não vitalício, com requisitos, competência e contraditório próprios. A proposta não equivale à perda administrativa definitiva do cargo vitalício. Para essa matéria, coteje arts22A–22C e RICNJ88A, reexame necessário nas hipóteses previstas, ação judicial e efeitos suspensos/imediatos distintos. A Res693art8 determina aplicação a revisões e PADs em curso; verifique publicação, alterações, decisões judiciais e efeitos temporais pertinentes antes de qualquer conclusão concreta. Não peça pena máxima automaticamente ou trate ação judicial como já proposta.
Observe Res135art18A, incluído pela Res680/2026, na apuração de violência contra a mulher ou dignidade sexual: evite revitimização, referências alheias aos fatos e material ofensivo. Medidas de proteção, acesso restrito e dados sensíveis exigem fundamento e avaliação, não garantia de sigilo.

4. PEÇA, SE CABÍVEL
Endereçamento e identificação adequados; síntese objetiva e cronológica; competência e classe; matriz fato–documento–dever; análise de justificativas e limitações, inclusive argumentos contrários procedentes; providências proporcionais sustentadas pela prova. Requeira recebimento/apuração ou diligências pertinentes, conforme a fase; informação do magistrado, sindicância ou proposta de PAD somente nos pressupostos do rito, respeitado contraditório. Não imponha condenação, afastamento, nulidade de decisão judicial, determinação do resultado do processo ou sanção específica sem fundamento próprio. Admita arquivamento/ausência de base no diagnóstico. Na REP, formule providências de andamento compatíveis com a competência, não julgamento favorável à parte.
Anexe documentos estritamente necessários, preservando integridade, origem e restrições de acesso. Identifique lacunas sem preenchê-las com fatos inventados. Antes da entrega confira legislação/atos e jurisprudência decisivos atuais, classe/canal, competência, legitimidade, prova, eventual prescrição e marcos conforme regime próprio; não transplante prazo de outro procedimento. Não protocole, denuncie a terceiros ou transmita documentos sem autorização específica do titular para conteúdo e destinatário. Este roteiro não certifica todos precedentes, normas locais ou resultado do caso.

## Dicas

• Esgotamento da corregedoria local ou de recursos judiciais não é requisito universal. Registre medidas anteriores sem transformar recomendação em barreira de acesso.
• RD, REP, PCA, avocação e revisão têm objetos e requisitos distintos; avocação não é pedido subsidiário universal de qualquer cidadão.
• RICNJ67–72/78–81B e Regulamento15–25 orientam triagem, documentos, apuração e demora justificada. Não peça punição como resultado predeterminado.
• Res693/2026 alterou o rol e instituiu disponibilidade com proposta de perda do cargo/reexame. Leia efeitos e temporalidade, sem confundir proposta e perda definitiva judicial.
• Res135art18A protege contra revitimização; restrição de acesso depende de análise, não promessa de segredo absoluto.
• Pesquisa dirigida: RICNJ67–72/78–88A, Regulamento15–25, Res1358–21 e Res693 integral. LOMAN, Código de Ética, tipos penais e precedentes específicos não foram integralmente auditados neste roteiro e exigem cotejo antes de imputação concreta. Sem testes de caso ou LLM.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
