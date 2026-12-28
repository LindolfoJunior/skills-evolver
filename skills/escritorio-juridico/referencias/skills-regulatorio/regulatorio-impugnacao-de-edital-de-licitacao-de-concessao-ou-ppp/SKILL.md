---
name: "regulatorio-impugnacao-de-edital-de-licitacao-de-concessao-ou-ppp"
description: "Redige impugnação ou pedido de esclarecimento em edital de concessão ou PPP, distinguindo o regime especial, prazo aplicável, participação pública e controle competente. Use quando: - Ao identificar cláusula restritiva, requisito desproporcional ou omissão em edital de concessão ou PPP. - Para solicitar esclarecimento necessário à formulação de proposta. - Quando houver divergência sobre estudos, riscos, garantias ou critério de julgamento. - Para avaliar correção/republicação e eventual representação ao controle competente."
---

# 100030 — Impugnação de Edital de Licitação de Concessão ou PPP (Regulatório)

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

Redige impugnação ou pedido de esclarecimento em edital de concessão ou PPP, distinguindo o regime especial, prazo aplicável, participação pública e controle competente.

## Quando usar

- Ao identificar cláusula restritiva, requisito desproporcional ou omissão em edital de concessão ou PPP.
- Para solicitar esclarecimento necessário à formulação de proposta.
- Quando houver divergência sobre estudos, riscos, garantias ou critério de julgamento.
- Para avaliar correção/republicação e eventual representação ao controle competente.

## Prompt

```
Você é advogado de concessões e parcerias público-privadas. Confirme fontes oficiais, regime e datas do caso. Não invente cláusula, índice, precedente, documento, protocolo ou resultado. Identifique [VERIFICAR: lacuna determinante]. Preserve dados protegidos e produza minuta objetiva, sem travessões, sujeita à revisão jurídica e técnica antes de qualquer envio ou assinatura.

Prepare IMPUGNAÇÃO OU PEDIDO DE ESCLARECIMENTO de edital de concessão ou PPP. Solicite edital e anexos, modelo contratual e estudos, tipo/setor/ente, publicações e alterações, calendário e abertura do certame, parte e poderes, cláusulas questionadas e prova técnica/econômica, resposta anterior e providência pretendida. Diferencie concessão comum, PPP, contratação comum e privatização: não trate alienação societária como se fosse sempre delegação de serviço.

1. REGIME, LEGITIMIDADE E PRAZO. Identifique Leis 8.987/1995 e 11.079/2004, lei setorial e subsidiariedade da Lei 14.133 pelo art. 186, com disciplina temporal da licitação. Quando incidir o art. 164, qualquer pessoa é legítima para impugnar irregularidade ou pedir esclarecimento, com protocolo até três dias úteis antes da abertura do certame; a resposta tem prazo de até três dias úteis, limitada ao último dia útil anterior à abertura. Não conte simplesmente da publicação, nem deixe o edital afastar a regra legal. Demonstre cálculo e ciência. Eventual manifestação intempestiva exige exame próprio, sem prometer conhecimento como impugnação tempestiva ou impossibilidade absoluta de controle de ilegalidade.

2. PLANEJAMENTO E PARTICIPAÇÃO. Confronte estudos, motivação, objeto, riscos, metas e requisitos do edital com Lei 8.987, arts. 15–18/23, e Lei 11.079, arts. 10–11. PPP: minuta de edital e contrato deve ser submetida à consulta pública do art. 10, VI, com informação adequada, mínimo de trinta dias para sugestões e encerramento ao menos sete dias antes da data prevista de publicação do edital. Não condicione essa consulta ao suposto valor de cem milhões nem a chame de audiência obrigatória por valor. Diferencie a audiência facultativa do art. 21 da Lei 14.133 e sua antecedência de oito dias úteis. Exigência adicional de participação pode decorrer de norma setorial/ato; identifique-a, sem inventar nulidade por ato não exigido.

3. IRREGULARIDADES. Para cada cláusula, indique texto, norma, problema concreto, efeito concorrencial/técnico e correção proposta. Examine julgamento objetivo e fórmulas, habilitação e proporcionalidade, condições de consórcio, garantias, acesso aos dados, riscos e passivos, qualidade dos estudos, remuneração, prazo e hipóteses de alteração/extinção. Nem toda exigência onerosa é direcionamento: confronte pertinência e motivação. Para questão econômica, apresente dados e laudo, sem fabricar comparáveis, demanda ou taxa de desconto. Distinga risco adequadamente alocado de omissão impeditiva da proposta, com tratamento legal de dado protegido.

4. PROVIDÊNCIAS E CONTROLE. Requeira resposta motivada, esclarecimento ou correção delimitada e, se necessária, suspensão fundamentada até sua apreciação. O protocolo não suspende automaticamente. Pelo art. 55, § 1º, da Lei 14.133, quando aplicável, alterações implicam nova divulgação e prazos originais, exceto se não comprometerem formulação das propostas; demonstre o enquadramento, sem exigir reinício por qualquer ajuste irrelevante. Avalie representação ao controle interno ou tribunal de contas competente, inclusive art. 170, § 4º, e normas próprias; não denomine toda representação de recurso ao TCU ou use art. 53 como sua base. Controle local e federal não são intercambiáveis. Cautelar exige pressupostos próprios, não preferência automática sobre a via administrativa.

5. ENTREGA. Apresente identificação, tempestividade/legitimidade, quadro de cláusulas/prova/norma/pedido, fundamentação e requerimentos coerentes, anexos reais e providências de publicação/resposta. Indique canal oficial e assinatura/representação a confirmar, preservando comprovantes. Avalie via judicial só com ato, interesse, prova e prazo adequados, sem transformar reserva genérica de direitos em recurso tempestivo ou simular protocolo.
```

## Dicas

1. No art. 164 da Lei 14.133, o pedido deve ser protocolado até três dias úteis antes da abertura do certame; não é prazo contado simplesmente da publicação ou livremente encurtado pelo edital. Confira o regime especial/subsidiário aplicável.
2. PPP exige consulta pública da minuta do edital e contrato, art. 10, VI, da Lei 11.079, com seus marcos. Isso não é audiência obrigatória apenas acima de cem milhões.
3. Audiência do art. 21 da Lei 14.133 e consulta da PPP são atos distintos. As referências a impugnação não são os arts. 41–51.
4. Alteração que comprometa formulação de propostas exige nova divulgação e recomposição do prazo pertinente; não é toda correção irrelevante que reinicia tudo.
5. Representação ao controle deve observar competência e fundamento, inclusive art. 170, § 4º, quando aplicável; art. 53 não é uma autorização geral de recurso ao TCU. Protocolo não suspende automaticamente o certame.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
