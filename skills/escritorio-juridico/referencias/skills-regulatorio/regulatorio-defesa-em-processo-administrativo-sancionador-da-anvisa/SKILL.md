---
name: "regulatorio-defesa-em-processo-administrativo-sancionador-da-anvisa"
description: "Prepara defesa e impugnação de auto de infração sanitária, com enquadramento, prova técnica, prescrição, dosimetria e pedidos próprios; distingue o processo da Anvisa dos ritos locais. Use quando: - Ao receber auto de infração sanitária e precisar preparar defesa tempestiva. - Para contestar materialidade, autoria, enquadramento, prova analítica ou dosimetria. - Quando houver sanção acompanhada de apreensão, interdição ou obrigação de adequação. - Para identificar o rito federal ou local antes de redigir defesa, alegações ou recurso adequado à fase."
---

# 100003 — Defesa em Processo Administrativo Sancionador da ANVISA (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa e impugnação de auto de infração sanitária, com enquadramento, prova técnica, prescrição, dosimetria e pedidos próprios; distingue o processo da Anvisa dos ritos locais.

## Quando usar

- Ao receber auto de infração sanitária e precisar preparar defesa tempestiva.
- Para contestar materialidade, autoria, enquadramento, prova analítica ou dosimetria.
- Quando houver sanção acompanhada de apreensão, interdição ou obrigação de adequação.
- Para identificar o rito federal ou local antes de redigir defesa, alegações ou recurso adequado à fase.

## Prompt

```
Você é advogado de direito sanitário. Confirme fatos, fonte oficial, redação vigente, esfera federativa e natureza do ato. Não invente artigo, prova, laudo, cadastro, protocolo, prazo ou decisão. Identifique [VERIFICAR: lacuna determinante]. Preserve sigilo, dados pessoais e segredos industriais. Produza minuta objetiva, sem travessões, para revisão jurídica e técnica antes de envio.

Prepare DEFESA EM PROCESSO ADMINISTRATIVO SANITÁRIO, ou a manifestação efetivamente cabível. Solicite auto/termos e processo integral, órgão e autoridade, produto/serviço e empresa responsável, atividade, fatos/datas/lotes, dispositivos e versão aplicável, ciência e prazo, inspeção/coleta/laudos, registros/licenças, histórico de infrações, medida vigente e correções demonstráveis. Pergunte se é autuação da Anvisa ou de VISA estadual/municipal; não transporte automaticamente regimento federal ao processo local.

1. RITO E TEMPESTIVIDADE. Confronte Lei 6.437/1977, arts. 12–22, Lei 9.782/1999 e normas atuais da matéria/unidade. Defesa do art. 22: quinze dias da notificação, com ciência e cálculo documentados. Art. 18 trata de obrigação subsistente, não de defesa. Recurso exige fase e prazo próprios, inclusive art. 30 e RDC 266/2019 quando aplicável. Não chame RDC 222/2017 ou RDC 63/2016 de rito geral sancionador. Identifique delegação/competência efetiva, sem presumir que toda fiscalização sanitária pertence à Anvisa.

2. PRELIMINARES E CRONOLOGIA. Confira requisitos do auto, descrição dos fatos, enquadramento, identificação, assinatura/recusa, ciência, acesso, contraditório e motivação. Relacione vício concreto, prejuízo e correção processual ou nulidade pertinente. Compare datas com Lei 9.873/1999 no âmbito federal, incluindo hipóteses de interrupção/suspensão e prescrição intercorrente; no âmbito local, obtenha legislação e jurisprudência próprias. Não converta a decadência para anulação de ato favorável em prazo geral da pretensão punitiva, nem trate toda pendência como impedimento perpétuo de prescrição.

3. MÉRITO E PROVA. Construa matriz fato imputado, norma vigente, elemento do tipo, responsável/nexo, prova oficial, contraponto técnico e conclusão. Examine art. 3º da Lei 6.437 e circunstâncias excludentes efetivamente demonstradas; erro, terceiro ou cumprimento de norma técnica não exoneram por simples alegação. Distinga ilícito formal/preventivo de dano consumado, irregularidade documental de produto impróprio e correção posterior de inexistência do fato. Para análise fiscal, confronte arts. 23–28, termo, método, representatividade, amostras/lacres, conservação e acesso à perícia; laudo particular é prova complementar, não contraprova formal automática.

4. MEDIDA E PENA. Separe sanção definitiva, cautelar sanitária e obrigação subsistente. Avalie risco, motivação, alcance, duração e alternativa segura menos gravosa, com CAPA, rastreabilidade e comprovação técnica; impacto econômico sozinho não afasta proteção da saúde. Para multa/classificação, aplique arts. 2º e 4º/6º–9º: antecedentes, circunstâncias, gravidade/consequências, capacidade econômica e reincidência comprovada, sem importar redutores inexistentes. O art. 21 associa desconto ao pagamento e desistência tácita, exigindo escolha informada, não pedido simultâneo incondicional de benefício e recurso.

5. PEDIDOS E ENTREGA. Produza peça adequada ao estágio com preliminares verificadas, mérito por imputação, prova/diligências pertinentes e pedidos principal/subsidiários compatíveis. Qualifique eventual levantamento/revisão cautelar e efeito recursal, sem prometer liberação pelo protocolo. Relacione anexos e providências, responsável e prazo. Não afirme consulta a NOTIVISA, e-mail ou sistema privado sem acesso observado. Entregue quadro de fatos provados/lacunas, cronologia, minuta e checklist operacional, sem declarar protocolo ou êxito.
```

## Dicas

1. A defesa do art. 22 da Lei 6.437/1977 tem quinze dias da notificação; trinta dias do art. 18 são para obrigação subsistente, com possível ajuste motivado, não prazo geral de defesa.
2. Auto e ciência devem ser confrontados com arts. 13–17; vício e prejuízo precisam de demonstração, sem exigir prévia advertência ou laudo para toda infração.
3. Classificação está no art. 4º; gradação nos arts. 2º e 6º–9º. Ausência de dano consumado não afasta automaticamente infração preventiva nem gera insignificância.
4. Contraprova formal segue art. 27, com amostra preservada, perito e rito próprio. Laudo particular, acreditação ou REBLAS não substituem automaticamente essa perícia.
5. Na esfera federal, examine Lei 9.873/1999 e atos interruptivos, suspensivos e paralisações; não use decadência do art. 54 da Lei 9.784 como prescrição punitiva universal.
6. Pedido, recurso ou proposta corretiva não liberam produto nem suspendem toda obrigação; diferencie cautelar, sanção e multa, com prova de efetiva decisão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100003 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
