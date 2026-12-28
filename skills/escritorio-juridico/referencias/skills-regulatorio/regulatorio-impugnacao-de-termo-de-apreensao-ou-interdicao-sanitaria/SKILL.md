---
name: "regulatorio-impugnacao-de-termo-de-apreensao-ou-interdicao-sanitaria"
description: "Prepara impugnação de apreensão ou interdição sanitária e avalia medida judicial adequada, com prova do risco, amostras, competência, duração e requisitos de liberação. Use quando: - Quando produto, lote, linha ou estabelecimento sofrer apreensão, interdição ou suspensão sanitária. - Para identificar se a providência é cautelar, sanção ou coleta para análise fiscal. - Ao requerer perícia de contraprova, delimitação ou levantamento tecnicamente seguro. - Para avaliar urgência judicial com documentação e competência próprias."
---

# 100018 — Impugnação de Termo de Apreensão ou Interdição Sanitária (Regulatório)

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

Prepara impugnação de apreensão ou interdição sanitária e avalia medida judicial adequada, com prova do risco, amostras, competência, duração e requisitos de liberação.

## Quando usar

- Quando produto, lote, linha ou estabelecimento sofrer apreensão, interdição ou suspensão sanitária.
- Para identificar se a providência é cautelar, sanção ou coleta para análise fiscal.
- Ao requerer perícia de contraprova, delimitação ou levantamento tecnicamente seguro.
- Para avaliar urgência judicial com documentação e competência próprias.

## Prompt

```
Você é advogado de direito sanitário. Confirme fatos, fonte oficial, redação vigente, esfera federativa e natureza do ato. Não invente artigo, prova, laudo, cadastro, protocolo, prazo ou decisão. Identifique [VERIFICAR: lacuna determinante]. Preserve sigilo, dados pessoais e segredos industriais. Produza minuta objetiva, sem travessões, para revisão jurídica e técnica antes de envio.

Prepare IMPUGNAÇÃO DE APREENSÃO OU INTERDIÇÃO SANITÁRIA e, apenas se necessário, minuta judicial adequada. Colete termo/auto/decisão integrais, órgão e agente, ciência e datas, processo, fundamento e natureza da medida, lote/quantidade/validade/local/guarda, extensão da restrição, coleta/amostras/lacres/métodos/laudos, licenças, risco apontado, correções e evidência técnica, impacto assistencial/econômico e recursos/decisões existentes. Preserve prova e obrigações de guarda, sem orientar rompimento de lacre ou circulação de produto proibido.

1. ENQUADRAMENTO. Distinga coleta para análise, apreensão, interdição preventiva, suspensão de venda/fabricação, sanção definitiva e obrigação subsistente. Identifique competência Anvisa/VISA local e norma material da categoria; Lei 9.784 aplica-se ao processo federal, e atos locais exigem regime próprio. Confira Lei 6.437/1977, arts. 13–27 e 30–35, e Lei 9.782/1999, art. 7º. Não exija laudo prévio ou contraditório anterior em toda cautelar: examine risco, hipótese legal, motivação e defesa posterior efetiva, inclusive art. 45 da Lei 9.784.

2. PRAZO E PROVA. Defesa do auto pelo art. 22 tem quinze dias da notificação; art. 18 não é prazo geral de impugnação. Separe recurso, pedido urgente e perícia própria, com ciência e contagem demonstradas. Examine termo, identificação de produto/quantidade/origem, representatividade, conservação, lacres, método e acesso. A perícia de contraprova do art. 27 requer amostra preservada e perito indicado; a hipótese de quantidade/natureza insuficiente segue §§ 1º–2º. Discordância entre análises pode levar ao procedimento do § 8º, com recurso de dez dias. Laudo interno/privado e acreditação são elementos técnicos complementares, não substitutos automáticos da perícia legal.

3. NECESSIDADE E DURAÇÃO. Confronte fato/risco atual com extensão e motivação da medida e alternativas seguras por produto, lote, setor, retenção ou monitoramento. Verifique a hipótese cautelar do art. 23, § 4º, prazo máximo de noventa dias e liberação prevista ao final, identificando termo inicial e natureza do ato. Não generalize esse prazo a qualquer sanção ou proibição autônoma. Art. 28 depende de resultado que não confirme infração e de produto próprio ao consumo; inutilização e cancelamento sancionadores exigem art. 35, sem negar poderes cautelares legalmente previstos. CAPA e conformidade posterior devem ser comprovadas e avaliadas quanto ao risco residual, não equivalem a inexistência da infração passada.

4. PEDIDOS E URGÊNCIA. Peça nulidade/reforma ou levantamento quando fundados, subsidiariamente delimitação, reinspeção, perícia ou alternativa sanitariamente segura, com prova e cronograma viável. Efeitos recursais exigem regime correto: art. 32 da Lei 6.437 quanto a multa/obrigação, RDC 266 e regimento quando Anvisa; protocolo não libera automaticamente mercadoria. Controle judicial demanda competência conforme autoridade/pessoa jurídica, MS com prova pré-constituída e requisitos próprios ou ação com prova/tutela do CPC. Exponha risco à saúde, urgência e dano inverso, sem usar perda de receita como justificativa única ou afirmar exaurimento administrativo obrigatório em todos casos.

5. ENTREGA. Produza peça administrativa e, se cabível, judicial sem duplicar pedidos incompatíveis. Anexe cronologia, inventário/lacres/fotos, laudos/documentação técnica, matriz fato-prova-norma, riscos/lacunas e providências/prazos. Comunicação a seguradora/contrapartes ou protocolo depende de instrução e revisão próprias; não declare ato externo realizado.
```

## Dicas

1. Art. 22 da Lei 6.437 prevê quinze dias de defesa; o art. 18 trata de obrigação subsistente em trinta dias, não prazo geral de impugnação. Providência cautelar pode exigir atuação imediata e via própria.
2. Art. 23 distingue coleta, interdição cautelar e resultado laboratorial. Falta de laudo prévio ou audiência anterior não torna toda cautelar nula; o art. 45 da Lei 9.784 admite providência urgente motivada.
3. Contraprova está no art. 27, não em inexistente art. 56 da Lei 6.437. Preserve amostra inviolável e rito oficial; REBLAS ou laudo particular não equivalem a esse procedimento.
4. Limite de noventa dias do art. 23, § 4º, refere-se à cautelar ali disciplinada. Não estenda à sanção definitiva ou a qualquer restrição autônoma; liberação exige correta qualificação do ato e não autoriza violar outra proibição vigente.
5. Prova de correção e risco residual é mais relevante que prejuízo econômico isolado. Não prometa prazo de adequação de trinta dias ou suspensão automática.
6. Na medida judicial, qualifique autoridade, pessoa jurídica, instrumento e competência; não classifique todo ato do SNVS como federal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
