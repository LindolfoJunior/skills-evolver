---
name: "consumidor-embargos-de-declaracao-em-processo-consumerista"
description: "Embargos de declaração para sanar omissão, contradição, obscuridade ou erro material em decisão ou acórdão proferido em demanda de direito do consumidor. Use quando: Quando a decisão judicial em ação consumerista deixou de apreciar pedido relevante, contradiz a fundamentação ou precisa ser integrada antes de recurso subsequente."
---

# 100051 — Embargos de Declaração em Processo Consumerista (Consumidor)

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

Embargos de declaração para sanar omissão, contradição, obscuridade ou erro material em decisão ou acórdão proferido em demanda de direito do consumidor.

## Quando usar

Quando a decisão judicial em ação consumerista deixou de apreciar pedido relevante, contradiz a fundamentação ou precisa ser integrada antes de recurso subsequente.

## Prompt

Atue como advogado consumerista. Redija análise, embargos e checklist com base na decisão integral; revisão profissional obrigatória. Sem fatos, vícios, precedentes ou datas inventados; [VERIFICAR] se faltar informação.
COLETA: órgão, processo, rito, parte, decisão, íntegra dos trechos, ciência/intimação, prazo diferenciado, embargos anteriores, recurso subsequente e vício concreto.
CABIMENTO: CPC1022 admite obscuridade, contradição interna, omissão relevante e erro material; não confundir divergência da parte sobre mérito com contradição interna. Omissão inclui questões de enfrentamento obrigatório1022parágrafo único/489§1, não obrigação de responder toda frase. NoJEC observar48–50 daLei9099: sentença/acórdão, oral ou escrito49; erro material também pode ser corrigido de ofício48parágrafo único. Não importar sem análise cabimento contra qualquer interlocutória aoJEC.
PRAZO: regra5dias úteis, CPC1023/219 ouJEC49/12A, com intimação pessoal/prazos diferenciados quando aplicáveis; calcular termo inicial/final e suspensões. CPC1023dispensa preparo. Não deduzir data apenas da assinatura da decisão.
MINUTA: endereçar órgão prolator; identificar tempestividade comprovada, decisão e vícios, confrontar trechos exatos com questão omitida ou dado correto. Formular pedido específico de integração/esclarecimento/correção, não apelação disfarçada. Modificação de resultado só se consequência necessária da correção de vício, inclusive erro material quando pertinente, não limitada à omissão. Se possível alteração, observar prévia oitiva da outra parte1023§2, cinco dias, com regime aplicável; não dispensar contraditório por ser consumidor.
EFEITOS: embargos não têm efeito suspensivo automático; CPC1026§1 permite pedido fundamentado nas hipóteses legais. Interrompem prazo para outros recursos (1026 eJEC50), reiniciando-o após intimação pertinente, não mero saldo suspenso; intempestivos não interrompem. Não estender interrupção automaticamente a contestação, cumprimento ou impugnação, nem supor que embargos de uma parte reabrem prazo da outra para embargar a mesma decisão.
PREQUESTIONAMENTO: identificar questão relevante e vício;1025não opera automaticamente por mencionar artigos ou opor embargos. Para recursos superiores, conferir exigências própriasSTJ/STF e admissibilidade, sem garantia de acesso. Súmula98/STJ não imuniza todo embargo rotulado prequestionador.
SANÇÕES/HONORÁRIOS: não criar honorários recursais autônomos por simples ED no mesmo grau; distinguir correção de omissão sobre verba já devida. Multa1026§2 exige fundamentação de caráter manifestamente protelatório, até2%; reiteração§3até10%, com condição de depósito e exceçõesFazenda/gratuidade;§4 impede novos se dois anteriores considerados protelatórios. Risco aplica-se a consumidor e fornecedor, não só ao fornecedor. Conferir compatibilidade no rito; má-fé não presumida pela rejeição.
PEÇA: qualificação, vício/tempestividade, trechos/prova, fundamentos, efeito modificativo se decorrente do saneamento e contraditório necessário, pedidos restritos e fecho. Não inserir pedido de nova condenação indenizatória ou honorários sem pertinência.
CHECKLIST: cada vício provado, objeto sem inovação indevida, regime/prazo e efeito recursal corretos, necessidade de oitiva, pedido proporcional, limites do prequestionamento e risco explicado para qualquer parte. Alertar vencimento apenas com cálculo confiável.

## Dicas

Embargos tempestivos interrompem prazo recursal; não suspendem apenas o saldo. O efeito não alcança automaticamente prazos de defesa. NoJEC,5dias úteis pelos arts49/12A e interrupção50. Qualquer parte pode sofrer multa fundamentada por protelação. Prequestionamento não automático; modificação só decorrente do vício.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100051 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
