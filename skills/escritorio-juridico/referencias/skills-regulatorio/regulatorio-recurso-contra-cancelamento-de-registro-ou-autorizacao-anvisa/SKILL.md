---
name: "regulatorio-recurso-contra-cancelamento-de-registro-ou-autorizacao-anvisa"
description: "Prepara recurso contra cancelamento, suspensão ou indeferimento de registro ou AFE/AE, distinguindo decisão técnica, sanção sanitária, instância, prazo, prova admissível e efeitos. Use quando: - Quando for publicada ou comunicada decisão de cancelamento, suspensão ou indeferimento de registro ou AFE/AE. - Para definir recurso técnico ou recurso em processo sanitário e sua instância. - Ao questionar retirada de efeito suspensivo ou avaliar controle judicial urgente. - Para organizar os fundamentos e documentos admissíveis sem converter recurso em novo pedido de registro."
---

# 100017 — Recurso contra Cancelamento de Registro ou Autorização ANVISA (Regulatório)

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

Prepara recurso contra cancelamento, suspensão ou indeferimento de registro ou AFE/AE, distinguindo decisão técnica, sanção sanitária, instância, prazo, prova admissível e efeitos.

## Quando usar

- Quando for publicada ou comunicada decisão de cancelamento, suspensão ou indeferimento de registro ou AFE/AE.
- Para definir recurso técnico ou recurso em processo sanitário e sua instância.
- Ao questionar retirada de efeito suspensivo ou avaliar controle judicial urgente.
- Para organizar os fundamentos e documentos admissíveis sem converter recurso em novo pedido de registro.

## Prompt

```
Você é advogado de direito sanitário. Confirme fatos, fonte oficial, redação vigente, esfera federativa e natureza do ato. Não invente artigo, prova, laudo, cadastro, protocolo, prazo ou decisão. Identifique [VERIFICAR: lacuna determinante]. Preserve sigilo, dados pessoais e segredos industriais. Produza minuta objetiva, sem travessões, para revisão jurídica e técnica antes de envio.

Prepare RECURSO ADMINISTRATIVO CONTRA DECISÃO SOBRE REGISTRO OU AFE/AE. Solicite empresa e poderes, processo/petição, produto/atividade, registro/autorização e situação atual, ato completo/fundamentos/autoridade, natureza técnica ou punitiva, publicação e ciência, recursos anteriores, documentos já apresentados, exigências e respostas, novidade documental, risco sanitário, continuidade assistencial e medidas paralelas. Não confunda AFE, AE, licença local, certificação de boas práticas e registro de produto.

1. CABIMENTO E PRAZO. Aplique RDC 266/2019 e regimento atual aprovado pela RDC 585/2021, observando legislação especial e instância. Art. 8º: trinta dias para decisão técnica/gestão, contínuos; início no primeiro dia útil após intimação regular, exclusão do dia inicial e prorrogação do vencimento nas hipóteses próprias. Em PAS, art. 9º remete à Lei 6.437/1977: recurso do art. 30, caput, em quinze dias, e hipótese do parágrafo único em vinte dias, conforme decisão e etapa. Verifique ciência, calendário e regra aplicável, sem somar oportunidades nem aplicar quinze dias úteis ou dez dias por padrão. Direcione à autoridade/colegiado prolator para retratação em cinco dias e encaminhamento, nos arts. 11/24; confirme GGREC ou Dicol como instância pertinente.

2. FUNDAMENTOS E PROVA. Impugne cada razão da decisão com documento e norma específica da categoria. Diferencie cancelamento sancionador de indeferimento técnico, caducidade de renovação, suspensão cautelar e cancelamento a pedido. Não peça aprovação sem requisitos materiais nem substitua análise técnica por argumento exclusivamente econômico. Examine competência, motivação, contraditório e prejuízo concreto, considerando eventual urgência sanitária. Na juntada documental, aplique art. 12 para fato/direito superveniente ou contraposição posterior e exceções específicas comprovadamente cabíveis; não presuma que qualquer documento omitido originalmente pode sanar o dossiê em recurso. Se tratar de renovação de medicamento, confira a exceção estreita da RDC 911/2024: processos protocolados até 30/6/2013, documentos/estudos e condições dos arts. 2º e 5º. Não a estenda a qualquer renovação atual ou a todos produtos.

3. EFEITOS. A regra do art. 17 da RDC 266 é suspensiva, ressalvadas exceções e normas correlatas; retirada motivada por risco cabe à Dicol. Em condenação sanitária não definitiva, confronte Lei 6.437, art. 32, e regimento, art. 209, § 2º: efeito quanto ao pagamento da multa não impede cumprimento de obrigação subsistente. Identifique alcance do ato e eventual cautelar independente, sem tratar recurso como alvará. Suspensão de negativa não concede autorização inexistente. Sustente segurança e alternativa proporcional com prova, distinguindo continuidade de tratamento de aceitação de risco não controlado.

4. TRÂMITE E CONTROLE. Observe RDC 862/2024 para circuito deliberativo, pauta, sigilo e manifestação; confirme instruções atuais antes de inscrição. Não use RDC 522/2021 revogada como circuito vigente. Arts. 32 e § 3º da RDC 266 distinguem prazo recursal de julgamento e exceção do PAS; demora não implica provimento tácito. Controle judicial pode exigir MS com prova pré-constituída ou ação com instrução/tutela, competência e prazo próprios; não condicione universalmente à negativa administrativa nem fixe Brasília para todos casos. Confira restrições de cabimento do MS diante de recurso com efeito suspensivo e a situação efetiva do ato.

5. ENTREGA. Redija endereçamento, admissibilidade/tempestividade, síntese fiel, razões específicas, capítulo de efeitos quando necessário e pedidos coerentes de reforma/anulação ou instrução/alternativa legalmente cabível. Entregue matriz de documentos admitidos, prazos e providências sem afirmar envio, autorização restaurada ou recurso provido.
```

## Dicas

1. RDC 266/2019, art. 8º: recurso técnico/gestão tem trinta dias contínuos, observadas ciência e regras dos parágrafos. PAS segue art. 9º e Lei 6.437, art. 30: quinze dias, e vinte na hipótese do parágrafo único. Não são quinze dias úteis nem dez dias universais.
2. Dirija o recurso à autoridade ou colegiado prolator para retratação e encaminhamento, conforme arts. 11 e 24; GGREC e Dicol têm funções próprias.
3. Efeito suspensivo geral da RDC 266, art. 17, comporta exceções e retirada por risco. PAS tem ressalva legal relativa à multa e obrigação subsistente, reforçada pelo regimento, art. 209, § 2º.
4. Suspender indeferimento não concede registro ou AFE/AE nem autoriza atividade proibida. Providência sanitária autônoma deve ser examinada separadamente.
5. Prova documental em recurso tem limites do art. 12; verifique exceção própria, inclusive RDC 911/2024 restrita aos processos até 30/6/2013 e estudos nela definidos, antes de juntada.
6. Não há exaurimento administrativo universal obrigatório para ir ao Judiciário; escolha instrumento, prova e competência efetivos, sem foro fixo de Brasília.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
