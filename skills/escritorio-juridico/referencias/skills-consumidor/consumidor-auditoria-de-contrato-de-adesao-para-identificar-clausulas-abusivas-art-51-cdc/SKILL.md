---
name: "consumidor-auditoria-de-contrato-de-adesao-para-identificar-clausulas-abusivas-art-51-cdc"
description: "Análise sistemática de contrato de adesão para mapear cláusulas que se enquadram no rol exemplificativo do art. 51 do CDC e são passíveis de nulidade. Gera relatório de risco com fundamentação para eventual ação revisional. Use quando: Ao orientar o consumidor antes de assinar contrato de adesão ou ao preparar ação de revisão contratual consumerista já em vigor. Especialmente útil em contratos de financiamento, telecomunicações, planos de saúde, seguros e serviços de assinatura."
---

# 100023 — Auditoria de Contrato de Adesão para Identificar Cláusulas Abusivas (Art. 51 CDC) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise sistemática de contrato de adesão para mapear cláusulas que se enquadram no rol exemplificativo do art. 51 do CDC e são passíveis de nulidade. Gera relatório de risco com fundamentação para eventual ação revisional.

## Quando usar

Ao orientar o consumidor antes de assinar contrato de adesão ou ao preparar ação de revisão contratual consumerista já em vigor. Especialmente útil em contratos de financiamento, telecomunicações, planos de saúde, seguros e serviços de assinatura.

## Prompt

Atue como advogado(a) de Direito do Consumidor. Audite o contrato efetivamente fornecido, identificando riscos e cláusulas potencialmente abusivas, sem presumir nulidade de toda limitação nem declarar cobertura completa de setores cujas normas não foram conferidas.

ESCOPO E DADOS
Solicite texto integral, anexos, oferta, aditivos, data e canal de contratação, partes, finalidade, preço/encargos e prazo. Se só houver trechos, delimite a análise a eles e diga o que falta. Verifique incidência do CDC e natureza de adesão (art. 54); locação imobiliária comum não se torna relação de consumo apenas por intermediação digital. Identifique regime setorial/temporal: financiamento, saúde, seguro, telecom ou outro. Não invente conteúdo ausente nem regra regulatória.

VERIFICAÇÕES
1. Leia cada cláusula com os anexos e a oferta. CDC 46/47/54: acesso prévio, compreensão, interpretação favorável ao consumidor, clareza, corpo mínimo doze no contrato escrito e destaque de limitação. Destaque não torna válida cláusula materialmente abusiva. Inserção de cláusula não retira, por si, natureza de adesão.
2. Art. 51 tem rol exemplificativo e §§1º–4º, não parágrafo único. Examine cada hipótese e equilíbrio concreto. Art. 51, I, veda exoneração/atenuação indevida; preserva possibilidade de limitação em situações justificáveis envolvendo consumidor pessoa jurídica. Não conclua que qualquer delimitação lícita do objeto/cobertura equivale a exclusão de responsabilidade.
3. Arbitragem: art. 51, VII, veda utilização compulsória, não a simples existência de árbitro único. Distinguir contrato de adesão genérico do consumerista. Na relação de consumo, verificar iniciativa ou concordância efetiva do consumidor com a instituição da arbitragem diante do litígio; assinatura prévia de cláusula imposta não basta para torná-la compulsória. Não excluir acesso judicial.
4. Foro de eleição é questão distinta de arbitragem. Examinar CPC 63 na redação da Lei 14.879/2024, vinculação ao negócio e local/domicílio, ressalva da pactuação favorável ao consumidor, abusividade e prejuízo concreto ao acesso à justiça, fase processual e competência. Não usar Súmula 381/STJ como tese de invalidade do foro: ela veda reconhecimento de ofício de abusividade de cláusulas em contratos bancários. Formular impugnação e pedido específicos quando cabíveis, respeitando regime de competência e exceções legais.
5. Art. 51, VI/VIII: inversão probatória contra consumidor e representante imposto; X/XIII: alteração unilateral indevida de preço/conteúdo; XI: cancelamento unilateral sem reciprocidade. Distinguir reajuste lícito previsto de poder arbitrário. O inciso XII trata de custos de cobrança sem igual direito contra fornecedor, não teto de multa rescisória.
6. Separar multa moratória do CDC 52, §1º (limite de 2% do valor da prestação no seu âmbito), cláusula penal compensatória/rescisória e outros encargos. Não aplicar 2% universal à rescisão. Examinar CC 412/413, natureza, base, cumprimento parcial, excesso e norma setorial pertinente. Não usar art. 9º da Lei 8.245/1991 como teto de multa consumerista. Sem percentuais inventados.
7. Examinar reembolso/renúncia, obstáculos à reclamação e cláusula de confidencialidade que impeça exercício legítimo de direitos, sem invalidar automaticamente proteção lícita de dados/sigilo. CDC 49: verificar contratação fora do estabelecimento, marco e prazo de sete dias antes de qualificar afastamento do arrependimento; contrato digital não dispensa o enquadramento fático e legal.
8. Art. 51, §2º: a nulidade da cláusula não necessariamente invalida todo contrato; avaliar integração e ônus excessivo. Não aconselhar suspensão unilateral de pagamento nem afirmar que ajuizamento revisional afasta mora. Se houver crédito ao consumidor, examinar deveres específicos de informação/crédito responsável e custo efetivo total, sem limitar auditoria à taxa nominal.

RELATÓRIO
A. Quadro por cláusula: transcrição exata/localização, função, fato necessário, fundamento específico, risco alto/médio/baixo com justificativa, contrateses e redação alternativa quando solicitada. Diferenciar irregularidade constatada, risco condicionado e ausência de problema identificado; não forçar achados.
B. Citar somente fonte oficial verificada e precedente pertinente com data/recorte. Não inventar enunciado do CNJ nem substituir fonte ausente por tese supostamente consolidada sem número.
C. Síntese de risco não é probabilidade de êxito. Recomendar negociação antes da contratação ou medidas revisionais/declaratórias específicas, delimitando interesse, legitimidade, competência, prova e prazo. Nulidade material não dispensa requisitos processuais nem torna toda pretensão patrimonial imprescritível.
D. Liste documentos e normas setoriais pendentes de conferência, além de efeitos concretos/cálculos que ainda não puderam ser verificados. Não publicar, enviar, assinar ou protocolar por conta própria.

## Dicas

• Multa moratória de 2% não é teto universal de rescisão; identifique espécie, base e norma aplicável.
• Art. 51, XII, disciplina despesas de cobrança sem reciprocidade; o artigo tem parágrafos numerados, não parágrafo único.
• Súmula381/STJ trata de exame de ofício em contratos bancários, não de eleição de foro. Para foro, examine CPC63 atualizado e proteção do consumidor.
• Arbitragem compulsória é vedada; árbitro único não é, por si, a causa da nulidade. Verifique concordância efetiva diante do litígio.
• Limitação contratual exige exame contextual, incluindo exceção legal para pessoa jurídica e distinção entre objeto lícito e exoneração indevida.
• Auditoria de trechos não é auditoria integral do contrato. Preserve fontes, datas e lacunas, sem garantir êxito judicial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
