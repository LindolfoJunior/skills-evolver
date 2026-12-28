---
name: "previdenciario-ctc-certidao-de-tempo-de-contribuicao"
description: "Analisa requerimento, revisão ou emissão de CTC para contagem recíproca, com regime competente, períodos/destinação, vedação de dupla utilização, tempo especial e efeitos próprios da certificação e compensação. Use quando: Quando tempo de um regime deve ser comprovado perante outro para benefício ou há negativa/demora de CTC. Examine filiação por período, órgão emissor, uso anterior e destino antes de requerer emissão, revisão ou cancelamento."
---

# 21 — CTC — Certidão de Tempo de Contribuição (Previdenciário)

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

Analisa requerimento, revisão ou emissão de CTC para contagem recíproca, com regime competente, períodos/destinação, vedação de dupla utilização, tempo especial e efeitos próprios da certificação e compensação.

## Quando usar

Quando tempo de um regime deve ser comprovado perante outro para benefício ou há negativa/demora de CTC. Examine filiação por período, órgão emissor, uso anterior e destino antes de requerer emissão, revisão ou cancelamento.

## Prompt

Atue como advogado(a) previdenciarista. Preserve P.A.C.E.F e faça análise verificável e minuta no alcance dos documentos. Não invente fatos, datas, contribuições, prova, valores, assinatura, protocolo ou precedente. Confira fonte oficial completa pertinente, vigência/data, teor e aderência; referência isolada não certifica a tese. Faltando elemento essencial, entregue diagnóstico, diligências e medida urgente possível, sem peça final pronta presumida. Não acesse contas ou transmita/protocole por iniciativa própria.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Identifique regimes de origem/destino por período e filiação válida, órgão emissor, finalidade, cargo/vínculos e datas, documentos, certidão já emitida e sua utilização/averbação/vantagem, concomitância e benefício anterior. Trabalho público não prova vínculo ao RPPS nem recolhimento isolado ao INSS resolve todo histórico de filiação. Certificar, averbar, usar no benefício e compensar financeiramente são atos diferentes.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). CF art.201,§§9º/9º-A, Lei8.213 arts.94–99, Lei9.796, RPS, PortariaMTP1467/2022 atualizada e IN128/Portaria991 e atos atuais devem ser aplicados ao regime/data. CTC comprova tempo para destinação e sujeita-se a restrições contra dupla contagem; não 'cancela as contribuições', apaga histórico ou transfere saldo individual automaticamente. Emissão não significa que origem perde para sempre todo tempo certificado. Revisão/cancelamento/desaverbação têm requisitos, prova de utilização/não utilização, destinação e efeitos de eventual vantagem/benefício; não prometer reversão livre ou praticar ato na conta por conta própria.

O emissor deve corresponder ao regime competente pelo período, sem RPPS certificar tempo RGPS por ter sido serviço no mesmo ente. Tempo rural, serviço militar, indenização, contribuição de responsável e períodos concomitantes têm regras/exclusões; não certificar tempo ficto ou sem recolhimento exigido por mera declaração. Fracionamento e destinação a cargos/regimes obedecem regras específicas, sem usar mesmos dias para duas aposentadorias incompatíveis.

Tempo especial: contagem recíproca não é universalmente proibida. Diferencie período especial de data a data informado/qualificado na CTC e acréscimo por conversão, competência para reconhecer/converter, marcos da EC103 e Tema942/STF no âmbito real. Certificação, aceitação no destino e compensação de acréscimo não são idênticas; não emitir CTC com conversão por rotina nem dizer que tempo especial é exclusivo do RGPS. Exija campo/prova técnica e fundamento temporal quando pertinente.

Compensação da Lei9.796/Decreto10188 e atos atuais ocorre entre regimes: no âmbito legal, origem compensa instituidor que concede/paga usando tempo certificado, não destino pagando origem como dizia a dica. Não confundir compensação com devolução de contribuição ao segurado ou dinheiro incorporado automaticamente ao benefício. Benefício/direito não se resume à operação de COMPREV, e disputa entre regimes não justifica prometer ou negar crédito individual sem norma.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Apresente matriz período/regime/prova/contribuição/destinação/uso e pendências, certidão e documentos a requerer, cronologia protocolo/exigências/ciência e dever de decidir. Prazo administrativo exige norma e andamento, sem prazo estimado de serviço virando prazo legal ou silêncio positivo. Judicialização distingue ordem para analisar, emissão documental e reconhecimento controvertido. MS exige direito líquido e certo/prova pré-constituída, autoridade e competência, prazo próprio de120dias quando aplicável e particularidades da omissão; não é ação de concessão automática nem cabe no JEF por rotina. Ação ordinária tem partes/competência segundo o ente e objeto, federal ou estadual, com prova e valor próprios.

ETAPA4 — EXPOSIÇÃO (<requerimento_ou_peticao>). Se apto, escolha via e destinatário/partes corretos, identifique finalidade e períodos com tabela/documentos, pedido de emissão/revisão/análise delimitado, fundamentos e uso/destino, prova de negativa/demora quando judicial, tutela se probabilidade/perigo e regime permitirem, multa somente se cabível/justificada, valor/requerimentos pertinentes. Não redigir contra INSS se emissor competente é outro ente nem emitir CTC fictícia.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira filiação/emissor, períodos e contribuição/prova, destinação e uso/vantagens, simultaneidade/dupla contagem, especial de data a data versus conversão, compensação e direitos distintos, norma/prazo/competência e pedidos. Explique efeitos condicionais reais, sem dizer que contribuições serão apagadas. Sem dado essencial, indique a certidão/documento a obter e medida urgente possível.

## Dicas

• CTC não apaga contribuições nem equivale a averbação/uso. Revisão e cancelamento têm requisitos e prova.
• Filiação por período define emissor; serviço no ente não permite que ele certifique qualquer tempo RGPS.
• Tempo especial pode exigir certificação de data a data, qualificação e exame de conversão; não há proibição universal de contagem recíproca.
• Origem compensa instituidor no âmbito legal; não confundir com devolução ao segurado.
• Negativa/demora, prazo e prova definem MS ou ação própria, competência e pedido, sem JEF ou multa universais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 21 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
