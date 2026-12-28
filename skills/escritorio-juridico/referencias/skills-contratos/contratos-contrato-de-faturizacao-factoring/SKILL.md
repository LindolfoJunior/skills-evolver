---
name: "contratos-contrato-de-faturizacao-factoring"
description: "Elabora fomento mercantil com aquisição de créditos, remuneração e serviços reais, prova e publicidade da cessão, distinguindo risco de solvência de responsabilidade pela existência sem garantias executivas inválidas. Use quando: Quando faturizadora e empresa cedente negociam compra de recebíveis com fomento mercantil, para documentar créditos, preço/deságio, riscos, notificação e cobrança, examinando se a operação é factoring genuíno ou outro arranjo."
---

# 100027 — Contrato de Faturização (Factoring) (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora fomento mercantil com aquisição de créditos, remuneração e serviços reais, prova e publicidade da cessão, distinguindo risco de solvência de responsabilidade pela existência sem garantias executivas inválidas.

## Quando usar

Quando faturizadora e empresa cedente negociam compra de recebíveis com fomento mercantil, para documentar créditos, preço/deságio, riscos, notificação e cobrança, examinando se a operação é factoring genuíno ou outro arranjo.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

QUALIFICAÇÃO. Solicite partes/poderes e atividades efetivas, origem e titulares dos créditos, contratos/notas/documentos de entrega/aceite e objeções, títulos e circulação, vencimentos, preço/deságio/serviços, compra efetiva e pagamento, garantias pretendidas e cessões/ônus prévios. Não tratar toda antecipação de recebível como factoring, nem copiar seu regime para cessão pura, FIDC, securitização, desconto bancário ou ESC. CNPJ/objeto social e filiação associativa não certificam licitude. Factoring genuíno não se torna instituição financeira por seu nome; não há imunidade para captação/intermediação ou operação regulada disfarçada. Examinar substância, Lei 4.595 e normas específicas, sem ANFAC ou Banco Central como autor de regulamento geral obrigatório de todo contrato atípico.

RISCO E EXISTÊNCIA. Cessão civil, CC 286 a 298, e jurisprudência de factoring têm âmbitos próprios. Na operação genuína, mero inadimplemento/insolvência do sacado é risco da faturizadora; não recomprar automaticamente títulos vencidos, impor confissão/aval/fiança ou outra garantia para transferir essa álea. REsp 2.106.765/CE/Info 807 e AgInt AREsp 3.102.201/SP, de 30/6/2026: invalidade da garantia de solvência não é sanada por forma executiva, duas testemunhas ou autonomia cambial. Não afirmar que inserir regresso já valida empréstimo bancário em substituição.
Art. 295 responsabiliza pela existência do crédito no momento da cessão onerosa, com fatos e prova. Crédito sem causa, fraude, vício de origem e inadimplemento de obrigação própria da cedente diferem de sacado que só não pagou. Mera contestação do sacado não prova culpa/falsidade do título. No AgInt AREsp 3.102.201, a responsabilidade por duplicata sem causa pode ser buscada pela via adequada, não executando nota promissória e aval nulos que garantiam solvência. Delimitar declaração/indenização por vício comprovado sem recriar garantia inválida disfarçada. Não extrapolar nulidade do título garantidor a todo crédito válido contra sacado ou todo litígio de existência.

CESSÃO, PREÇO E COBRANÇA. Defina seleção/aprovação por operação, documentação e critérios sem compra presumida, preço e memória de deságio/remuneração de serviços efetivos/custos/tributos, datas e valor líquido. Não taxa legal fixa nem todo deságio juros bancários; pacto entre PJ e atual Lei 14.905, art. 3º, exigem enquadramento e boa-fé, sem dispensar toda limitação ou regime especial. Borderô deve identificar créditos/devedores/valores/vencimentos, origem, preço, anexos e assinaturas/representação; não força executiva universal ou cura de crédito inexistente. CC 288 e forma/terceiros, tipo do título, endosso/registro e regime eletrônico devem ser conferidos.
CC 290 a 294: ciência/notificação e prova definem eficácia perante devedor, pagamento liberatório e exceções, sem afirmar que falta de aviso extingue o crédito entre cedente e cessionário. Notificar por meio idôneo conforme caso; documento em que sacado se declare ciente pode cumprir a finalidade legal. Defina recebedor autorizado, comprovação/repasse, correções e vedação de cobrança duplicada. Não fabricar aceite, duplicata, protesto ou dívida exigível só pelo borderô; cobrança e executividade precisam do título, cadeia e requisitos próprios.

MINUTA E CONFORMIDADE. Redija sujeitos/poderes, serviços e critérios de compra, condições/limites, instrumento de cada cessão, preço/deságio/custos, riscos de solvência versus existência, ciência/cobrança/repasse, documentação e auditoria lícita, dados/sigilo, duração/saída e litígios/assinaturas. Lei 9.613, arts. 9º a 11, e Resolução Coaf 41/2022 vigente no segmento exigem verificar cadastro, políticas, registros e comunicações por hipótese, sem comunicação genérica de toda cessão ou aviso ao sujeito sobre relato sigiloso. LGPD exige papéis, base, finalidade/necessidade, segurança e retenção legal; NDA não legitima compartilhar toda base de sacados. Entregue contrato, borderô e modelo de ciência com campos abertos, mapa de riscos/provas e checklist, sem certificar crédito recebido/pago, regularidade PLD, notificação ou título executivo efetivo.

INPUT: partes e atividade, créditos/títulos e origem, valores e datas, fluxo de compra/pagamento/cobrança, preço/serviços, garantias e ciência dos sacados.

## Dicas

• Factoring genuíno não transfere de volta o risco de mero inadimplemento por recompra, confissão ou aval disfarçados.
• Existência do crédito e solvência são diferentes; contestação do sacado não prova automaticamente fraude da cedente.
• Responsabilidade por duplicata sem causa não permite executar garantia de solvência nula.
• Borderô, ciência do devedor e título executivo têm requisitos próprios; falta de aviso não apaga toda cessão.
• PLD/Coaf e LGPD exigem deveres e bases reais; filiação à ANFAC ou CNPJ não certifica conformidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
